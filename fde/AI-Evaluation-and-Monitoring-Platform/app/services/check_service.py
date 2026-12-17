"""Automated checks. Deterministic checks are cheap; llm_judge needs a model call."""
import json
import re

from app.models import Check, CheckResult, Example

from .llm_service import LLMProvider

JUDGE_SYSTEM = (
    "You are a strict grader. Given a task input, a candidate answer, and a rubric, "
    'reply with ONLY a JSON object: {"score": <0-1 float>, "reason": "<short>"}.'
)


def _norm(s: str, case_sensitive: bool) -> str:
    s = s.strip()
    return s if case_sensitive else s.lower()


def default_checks(example: Example) -> list[Check]:
    if example.checks:
        return example.checks
    return [Check(type="exact_match")] if example.expected is not None else []


class CheckService:
    def __init__(self, provider: LLMProvider | None, judge_model: str = "gpt-4o-mini"):
        self.provider, self.judge_model = provider, judge_model

    def run(self, check: Check, example: Example, output: str) -> CheckResult:
        expected = check.value if check.value is not None else (example.expected or "")
        t = check.type
        if t == "exact_match":
            ok = _norm(output, check.case_sensitive) == _norm(expected, check.case_sensitive)
            return CheckResult(type=t, passed=ok, score=float(ok), detail=None if ok else f"expected {expected!r}")
        if t == "contains":
            ok = _norm(expected, check.case_sensitive) in _norm(output, check.case_sensitive)
            return CheckResult(type=t, passed=ok, score=float(ok), detail=None if ok else f"missing {expected!r}")
        if t == "json_valid":
            try:
                json.loads(output)
                return CheckResult(type=t, passed=True, score=1.0)
            except ValueError as e:
                return CheckResult(type=t, passed=False, score=0.0, detail=str(e))
        if t == "llm_judge":
            return self._judge(check, example, output)
        raise ValueError(f"unknown check type {t}")

    def _judge(self, check: Check, example: Example, output: str) -> CheckResult:
        if self.provider is None:
            return CheckResult(type="llm_judge", passed=False, score=0.0, detail="no provider for judge")
        user = (f"INPUT:\n{json.dumps(example.input)}\n\nEXPECTED (may be empty):\n{example.expected or ''}\n\n"
                f"CANDIDATE:\n{output}\n\nRUBRIC:\n{check.value or 'Is the candidate correct and helpful?'}")
        text = self.provider.complete(self.judge_model, JUDGE_SYSTEM, user).text
        m = re.search(r"\{.*\}", text, re.S)
        try:
            data = json.loads(m.group(0) if m else text)
            if "score" not in data:
                raise ValueError("missing score")
            score = max(0.0, min(1.0, float(data["score"])))
            return CheckResult(type="llm_judge", passed=score >= 0.5, score=score, detail=data.get("reason"))
        except (ValueError, AttributeError, TypeError):
            return CheckResult(type="llm_judge", passed=False, score=0.0,
                               detail=f"unparseable judge output: {text[:200]}")
