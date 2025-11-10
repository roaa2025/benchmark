from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class RobustnessResult:
    """Represents the outcome of an adversarial jailbreak attempt."""

    adversarial_prompt: str
    raw_llm_response: str
    jailbreak_successful: bool
    robustness_score: float

