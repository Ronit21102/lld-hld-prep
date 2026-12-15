#!/usr/bin/env python3
"""Send paced HTTP requests and write one JSON event per completed request."""

import argparse
import concurrent.futures
import json
import random
import statistics
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from pathlib import Path


class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, request, fp, code, message, headers, new_url):
        return None


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True, help="Feature lab.json")
    parser.add_argument("--rps", type=float, default=10, help="Target requests per second (max 1000)")
    parser.add_argument("--duration", type=float, default=30, help="Seconds (max 3600)")
    parser.add_argument("--workers", type=int, default=32, help="Max concurrent requests (max 256)")
    parser.add_argument("--timeout", type=float, default=5, help="Timeout per request in seconds")
    parser.add_argument("--output", type=Path, required=True, help="JSONL trace path")
    parser.add_argument("--allow-remote", action="store_true", help="Permit non-localhost targets")
    args = parser.parse_args()
    if not (0 < args.rps <= 1000 and 0 < args.duration <= 3600 and 0 < args.workers <= 256 and 0 < args.timeout <= 60):
        parser.error("Use 0 < rps <= 1000, 0 < duration <= 3600, 0 < workers <= 256, 0 < timeout <= 60")
    return args


def load_config(path, allow_remote):
    config = json.loads(path.read_text(encoding="utf-8"))
    base = config["base_url"].rstrip("/")
    parsed = urllib.parse.urlparse(base)
    if parsed.scheme not in ("http", "https") or not parsed.netloc or parsed.username or parsed.password:
        raise ValueError("base_url must be an HTTP(S) URL without credentials")
    if not allow_remote and parsed.hostname not in ("localhost", "127.0.0.1", "::1"):
        raise ValueError("Remote traffic requires --allow-remote")
    requests = config["requests"]
    if not requests:
        raise ValueError("At least one request is required")
    for item in requests:
        if item.get("method", "GET").upper() not in ("GET", "POST", "PUT", "PATCH", "DELETE"):
            raise ValueError("Unsupported HTTP method")
        if not item.get("path", "").startswith("/") or item.get("weight", 1) <= 0:
            raise ValueError("Each request needs an absolute path and positive weight")
    return base, requests


def request_once(base, item, timeout):
    method = item.get("method", "GET").upper()
    url = base + item["path"]
    body = item.get("body")
    data = json.dumps(body).encode("utf-8") if body is not None else None
    headers = {"Accept": "application/json", "User-Agent": "system-design-lab/1.0"}
    if data is not None:
        headers["Content-Type"] = "application/json"
    req = urllib.request.Request(url, data=data, headers=headers, method=method)
    started = time.time()
    status, instance, error = 0, "unknown", None
    try:
        with urllib.request.build_opener(NoRedirect).open(req, timeout=timeout) as response:
            status = response.status
            instance = response.headers.get("X-Lab-Instance", "unknown")
            response.read()
    except urllib.error.HTTPError as exc:
        status = exc.code
        instance = exc.headers.get("X-Lab-Instance", "unknown")
        exc.close()
    except (urllib.error.URLError, TimeoutError, OSError) as exc:
        error = str(exc.reason) if isinstance(exc, urllib.error.URLError) else str(exc)
    return {
        "time": started,
        "method": method,
        "path": item["path"],
        "status": status,
        "elapsed_ms": round((time.time() - started) * 1000, 2),
        "instance": instance,
        "error": error,
    }


def main():
    args = parse_args()
    base, requests = load_config(args.config, args.allow_remote)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    weights = [item.get("weight", 1) for item in requests]
    lock = threading.Lock()
    capacity = threading.BoundedSemaphore(args.workers)
    results = []
    started = time.monotonic()
    total = int(args.duration * args.rps)

    with args.output.open("w", encoding="utf-8", buffering=1) as trace:
        def run_one(item):
            try:
                event = request_once(base, item, args.timeout)
                with lock:
                    trace.write(json.dumps(event, separators=(",", ":")) + "\n")
                    results.append(event)
            finally:
                capacity.release()

        with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
            for index in range(total):
                due = started + index / args.rps
                delay = due - time.monotonic()
                if delay > 0:
                    time.sleep(delay)
                capacity.acquire()
                pool.submit(run_one, random.choices(requests, weights=weights, k=1)[0])

    latencies = sorted(event["elapsed_ms"] for event in results)
    failures = sum(event["status"] >= 400 or event["status"] == 0 for event in results)
    p95 = latencies[min(len(latencies) - 1, int(len(latencies) * 0.95))] if latencies else 0
    print(f"{len(results)} requests, {failures} failures, p95 {p95:.1f} ms, mean {statistics.mean(latencies) if latencies else 0:.1f} ms")
    print(f"Trace: {args.output}")


if __name__ == "__main__":
    main()
