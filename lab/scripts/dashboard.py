#!/usr/bin/env python3
"""Serve a local dashboard for a traffic.py JSONL trace."""

import argparse
import json
import statistics
import threading
from collections import Counter, deque
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path


HTML = Path(__file__).resolve().parent.parent / "dashboard" / "index.html"


class TraceReader:
    def __init__(self, path):
        self.path = path
        self.lock = threading.Lock()
        self.offset = 0
        self.inode = None
        self.partial = ""
        self.reset()

    def reset(self):
        self.total = 0
        self.failures = 0
        self.instances = Counter()
        self.latencies = deque(maxlen=10000)
        self.recent = deque(maxlen=12)
        self.buckets = {}

    def snapshot(self):
        with self.lock:
            if self.path.exists():
                file_stat = self.path.stat()
                if self.inode != file_stat.st_ino or file_stat.st_size < self.offset:
                    self.inode, self.offset, self.partial = file_stat.st_ino, 0, ""
                    self.reset()
                with self.path.open("r", encoding="utf-8") as stream:
                    stream.seek(self.offset)
                    chunk = stream.read()
                    self.offset = stream.tell()
                lines = (self.partial + chunk).split("\n")
                self.partial = lines.pop()
                for line in lines:
                    try:
                        event = json.loads(line)
                        second = int(event["time"])
                        elapsed = float(event["elapsed_ms"])
                        failed = event["status"] == 0 or event["status"] >= 400
                    except (json.JSONDecodeError, KeyError, TypeError, ValueError):
                        continue
                    self.total += 1
                    self.failures += failed
                    self.instances[event.get("instance") or "unknown"] += 1
                    self.latencies.append(elapsed)
                    self.recent.append(event)
                    bucket = self.buckets.setdefault(second, {"requests": 0, "failures": 0, "latencies": []})
                    bucket["requests"] += 1
                    bucket["failures"] += failed
                    bucket["latencies"].append(elapsed)
                if len(self.buckets) > 120:
                    for second in sorted(self.buckets)[:-120]:
                        del self.buckets[second]

            latencies = sorted(self.latencies)
            series = []
            for second in sorted(self.buckets):
                bucket = self.buckets[second]
                times = sorted(bucket["latencies"])
                series.append({
                    "time": second,
                    "requests": bucket["requests"],
                    "failures": bucket["failures"],
                    "p95_ms": times[min(len(times) - 1, int(len(times) * 0.95))],
                })
            return {
                "file": str(self.path),
                "total": self.total,
                "failures": self.failures,
                "p95_ms": latencies[min(len(latencies) - 1, int(len(latencies) * 0.95))] if latencies else 0,
                "mean_ms": round(statistics.mean(latencies), 1) if latencies else 0,
                "instances": dict(self.instances.most_common()),
                "series": series,
                "recent": list(reversed(self.recent)),
            }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--results", type=Path, required=True)
    parser.add_argument("--port", type=int, default=8765)
    args = parser.parse_args()
    reader = TraceReader(args.results.resolve())

    class Handler(BaseHTTPRequestHandler):
        def do_GET(self):
            if self.path == "/":
                data, mime = HTML.read_bytes(), "text/html; charset=utf-8"
            elif self.path == "/api/metrics":
                data, mime = json.dumps(reader.snapshot()).encode(), "application/json; charset=utf-8"
            else:
                self.send_error(404)
                return
            self.send_response(200)
            self.send_header("Content-Type", mime)
            self.send_header("Content-Length", str(len(data)))
            self.send_header("Cache-Control", "no-store")
            self.end_headers()
            self.wfile.write(data)

    server = ThreadingHTTPServer(("127.0.0.1", args.port), Handler)
    print(f"Dashboard: http://127.0.0.1:{args.port}")
    print(f"Watching: {reader.path}")
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        server.server_close()


if __name__ == "__main__":
    main()
