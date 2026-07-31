from __future__ import annotations

import json
import os
import urllib.error
import urllib.request
from dataclasses import dataclass

from .common import normalize_space, truncate

BROWSER_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"
)


@dataclass
class L2MergeDecision:
    action: str
    reason: str
    merged_statement: str | None = None


class OpenAIL2MergeReviewer:
    def __init__(self) -> None:
        self.model = os.environ.get("RULELIB_L2_LLM_MODEL", "gpt-5.4")
        self.api_key = os.environ.get("OPENAI_API_KEY")
        self.base_url = os.environ.get("OPENAI_BASE_URL", "https://api.openai.com/v1").rstrip("/")
        self.user_agent = os.environ.get("OPENAI_USER_AGENT", BROWSER_UA)

    @property
    def available(self) -> bool:
        return bool(self.api_key)

    def _consume_sse(self, response) -> str:
        chunks: list[str] = []
        for raw_line in response:
            line = raw_line.decode("utf-8", "replace").strip()
            if not line.startswith("data:"):
                continue
            payload = line[5:].strip()
            if not payload or payload == "[DONE]":
                continue
            try:
                event = json.loads(payload)
            except Exception:
                continue
            choices = event.get("choices") or []
            if not choices:
                continue
            delta = choices[0].get("delta") or {}
            content = delta.get("content")
            if isinstance(content, str):
                chunks.append(content)
        return normalize_space("".join(chunks))

    def _generate_text(self, prompt: str, payload: dict[str, str], max_output_tokens: int) -> str | None:
        if not self.available:
            return None
        request_body = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": prompt},
                {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
            ],
            "max_tokens": max_output_tokens,
            "stream": True,
        }
        request = urllib.request.Request(
            f"{self.base_url}/chat/completions",
            data=json.dumps(request_body).encode("utf-8"),
            headers={
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json",
                "Accept": "text/event-stream",
                "User-Agent": self.user_agent,
            },
            method="POST",
        )
        try:
            with urllib.request.urlopen(request, timeout=120) as response:
                return self._consume_sse(response)
        except (urllib.error.URLError, urllib.error.HTTPError, TimeoutError):
            return None

    def review(self, angle: str, statement_a: str, statement_b: str) -> L2MergeDecision | None:
        if not self.available:
            return None
        prompt = (
            "Given two rules from the same angle, decide whether they should merge, conflict, or stay separate. "
            "Return strict JSON with keys action, reason, merged_statement. "
            "action must be one of merge, conflict, no_merge."
        )
        payload = {
            "angle": angle,
            "rule_a": truncate(statement_a, 1200),
            "rule_b": truncate(statement_b, 1200),
        }
        try:
            text = self._generate_text(prompt, payload, max_output_tokens=220)
            if not text:
                return None
            data = json.loads(text)
        except Exception:
            return None
        action = str(data.get("action", "")).strip()
        if action not in {"merge", "conflict", "no_merge"}:
            return None
        reason = str(data.get("reason", "")).strip() or "llm reviewed"
        merged_statement = data.get("merged_statement")
        if not isinstance(merged_statement, str):
            merged_statement = None
        return L2MergeDecision(action=action, reason=reason, merged_statement=merged_statement)
