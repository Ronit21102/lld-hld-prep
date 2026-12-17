"""LLM provider abstraction + pricing."""
import os
import time
from dataclasses import dataclass
from typing import Callable, Protocol

# USD per 1M tokens (input, output). Unknown models cost 0.
PRICING: dict[str, tuple[float, float]] = {
    "gpt-4o-mini": (0.15, 0.60),
    "gpt-4o": (2.50, 10.00),
    "gpt-4.1-mini": (0.40, 1.60),
    "gpt-4.1": (2.00, 8.00),
}


def estimate_cost(model: str, input_tokens: int, output_tokens: int) -> float:
    pin, pout = PRICING.get(model, (0.0, 0.0))
    return (input_tokens * pin + output_tokens * pout) / 1_000_000


@dataclass
class Completion:
    text: str
    latency_ms: float
    input_tokens: int = 0
    output_tokens: int = 0
    cost_usd: float = 0.0


class LLMProvider(Protocol):
    def complete(self, model: str, system: str | None, user: str) -> Completion: ...


class OpenAIProvider:
    def __init__(self, api_key: str | None = None):
        self._api_key = api_key or os.environ.get("OPENAI_API_KEY")
        self._client = None  # built lazily: a missing key surfaces per-call, not at startup

    @property
    def client(self):
        from openai import OpenAI

        if self._client is None:
            self._client = OpenAI(api_key=self._api_key)
        return self._client

    def complete(self, model: str, system: str | None, user: str) -> Completion:
        messages = ([{"role": "system", "content": system}] if system else []) + [{"role": "user", "content": user}]
        t0 = time.perf_counter()
        resp = self.client.chat.completions.create(model=model, messages=messages, temperature=0)
        latency = (time.perf_counter() - t0) * 1000
        pi, po = (resp.usage.prompt_tokens, resp.usage.completion_tokens) if resp.usage else (0, 0)
        return Completion(text=resp.choices[0].message.content or "", latency_ms=latency,
                          input_tokens=pi, output_tokens=po, cost_usd=estimate_cost(model, pi, po))


class MockProvider:
    """Deterministic provider for tests/demos: `responder(user_prompt) -> text` (default echo)."""

    def __init__(self, responder: Callable[[str], str] | None = None, latency_ms: float = 1.0):
        self.responder = responder or (lambda u: u)
        self.latency_ms = latency_ms
        self.calls: list[tuple[str, str | None, str]] = []

    def complete(self, model: str, system: str | None, user: str) -> Completion:
        self.calls.append((model, system, user))
        text = self.responder(user)
        pi, po = len(user.split()), len(text.split())
        return Completion(text=text, latency_ms=self.latency_ms, input_tokens=pi, output_tokens=po,
                          cost_usd=estimate_cost(model, pi, po))


def build_provider(kind: str, api_key: str | None = None) -> LLMProvider:
    return MockProvider() if kind == "mock" else OpenAIProvider(api_key)
