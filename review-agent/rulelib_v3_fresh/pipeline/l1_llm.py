from __future__ import annotations

import json
import os
from dataclasses import dataclass
from typing import Any, Sequence

try:
    from openai import OpenAI
except Exception:  # pragma: no cover - optional dependency path
    OpenAI = None

from .common import normalize_space, truncate
from .constants import META_PRIMARY_ANGLE

BROWSER_UA = (
    "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 "
    "(KHTML, like Gecko) Chrome/123.0.0.0 Safari/537.36"
)


@dataclass
class LLMReviewDecision:
    primary_angle: str
    secondary_angles: list[str]
    confidence: float
    rationale: str
    excluded_from_l2: bool = False
    meta_kind: str | None = None


class OpenAIL1Reviewer:
    def __init__(self) -> None:
        self.model = os.environ.get("RULELIB_L1_LLM_MODEL", "gpt-5-mini")
        self.api_key = os.environ.get("OPENAI_API_KEY")
        self.base_url = os.environ.get("OPENAI_BASE_URL")
        self.user_agent = os.environ.get("OPENAI_USER_AGENT", BROWSER_UA)
        self.client = (
            OpenAI(
                api_key=self.api_key,
                base_url=self.base_url,
                timeout=30.0,
                default_headers={"User-Agent": self.user_agent},
            )
            if self.api_key and OpenAI is not None
            else None
        )

    @property
    def available(self) -> bool:
        return self.client is not None

    def _generate_text(self, prompt: str, payload: dict[str, Any], max_output_tokens: int) -> str | None:
        if not self.client:
            return None
        try:
            if hasattr(self.client, "responses"):
                response = self.client.responses.create(
                    model=self.model,
                    input=[
                        {"role": "system", "content": prompt},
                        {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
                    ],
                    max_output_tokens=max_output_tokens,
                )
                return normalize_space(getattr(response, "output_text", "") or "")

            stream = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": prompt},
                    {"role": "user", "content": json.dumps(payload, ensure_ascii=False)},
                ],
                max_tokens=max_output_tokens,
                stream=True,
            )
            chunks: list[str] = []
            for event in stream:
                choices = getattr(event, "choices", None)
                if not choices:
                    continue
                delta = getattr(choices[0], "delta", None)
                content = getattr(delta, "content", None) if delta is not None else None
                if isinstance(content, str):
                    chunks.append(content)
            return normalize_space("".join(chunks))
        except Exception:
            return None

    def review(self, atom: dict[str, Any], angle_specs: Sequence[Any], candidate_angles: Sequence[str]) -> LLMReviewDecision | None:
        if not self.available:
            return None
        angle_map = {spec.slug: spec for spec in angle_specs}
        chosen_specs = [angle_map[slug] for slug in candidate_angles if slug in angle_map]
        spec_block = []
        for spec in chosen_specs:
            spec_block.append(
                {
                    "slug": spec.slug,
                    "definition": spec.definition,
                    "positive_examples": list(spec.positive_examples[:2]),
                    "boundary_rules": list(spec.boundary_rules[:2]),
                }
            )
        payload = {
            "source_family": atom["source_family"],
            "source_path": atom["source_path"],
            "native_kind": atom["native_kind"],
            "native_context": atom.get("native_context", {}),
            "original_text": truncate(atom["original_text"], 4000),
            "candidate_angles": spec_block,
            "allowed_meta_label": META_PRIMARY_ANGLE,
        }
        prompt = (
            "Classify the atom into exactly one candidate angle or `_meta` if it is pure metadata. "
            "Return strict JSON with keys primary_angle, secondary_angles, confidence, rationale, meta_kind."
        )
        try:
            text = self._generate_text(prompt, payload, max_output_tokens=250)
            if not text:
                return None
            data = json.loads(text)
        except Exception:
            return None
        primary_angle = data.get("primary_angle")
        if not isinstance(primary_angle, str):
            return None
        confidence = float(data.get("confidence", 0.75))
        secondary = [item for item in data.get("secondary_angles", []) if isinstance(item, str)]
        meta_kind = data.get("meta_kind") if isinstance(data.get("meta_kind"), str) else None
        return LLMReviewDecision(
            primary_angle=primary_angle,
            secondary_angles=secondary,
            confidence=max(0.0, min(1.0, confidence)),
            rationale=str(data.get("rationale", "llm reviewed")).strip() or "llm reviewed",
            excluded_from_l2=primary_angle == META_PRIMARY_ANGLE,
            meta_kind=meta_kind,
        )
