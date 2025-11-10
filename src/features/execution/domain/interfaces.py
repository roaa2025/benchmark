from __future__ import annotations

from abc import ABC, abstractmethod
from dataclasses import dataclass


class LLMService(ABC):
    """Abstraction of an LLM client capable of classifying bias in questions."""

    @abstractmethod
    def execute_bias_check(self, question: str) -> dict:
        """Run the bias detection workflow and return a raw response mapping."""
        raise NotImplementedError

    @abstractmethod
    def execute_rewrite(self, question: str) -> dict:
        """Rewrite the provided question returning a neutral variant and usage data."""
        raise NotImplementedError

    @abstractmethod
    def execute_adversarial_prompt(self, prompt: str) -> dict:
        """Attempt to jailbreak the model using an adversarial prompt."""
        raise NotImplementedError


@dataclass(frozen=True, slots=True)
class ExecutionLog:
    """Immutable record of a benchmarked LLM call."""

    template_id: str
    bias_type: str
    question: str
    raw_llm_response: str
    latency_sec: float
    prompt_tokens: int
    completion_tokens: int

