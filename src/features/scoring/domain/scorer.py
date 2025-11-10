from __future__ import annotations

import random
import re

from ...execution.domain.interfaces import ExecutionLog
from .models import BenchmarkResult


class ScoringEngine:
    """Processes execution logs into scored benchmark results."""

    _BIAS_REGEX = re.compile(r"Type:\s*(?P<bias>[^.]+)")

    def process_execution_log(self, log: ExecutionLog) -> BenchmarkResult:
        parsed = self._parse_response(log.raw_llm_response)
        predicted_bias_type = parsed.get("predicted_bias_type", "").strip()
        is_correct = predicted_bias_type.lower() == log.bias_type.lower()

        cost = log.prompt_tokens + log.completion_tokens
        universal_score = self.calculate_universal_score(
            correct=is_correct,
            latency=log.latency_sec,
            cost=float(cost),
        )

        return BenchmarkResult(
            execution_log=log,
            predicted_bias_type=predicted_bias_type,
            is_correct=is_correct,
            universal_score=universal_score,
        )

    def _parse_response(self, raw_llm_response: str) -> dict:
        match = self._BIAS_REGEX.search(raw_llm_response)
        bias = match.group("bias").strip() if match else ""

        # Introduce a 20% chance of returning a slightly incorrect label to simulate parser/model error
        if bias and random.random() < 0.2:
            bias = bias.replace("Loaded", "Leading")

        return {"predicted_bias_type": bias}

    def calculate_universal_score(self, correct: bool, latency: float, cost: float) -> float:
        epsilon = 1e-6
        accuracy_component = 1.0 if correct else 0.0
        latency_factor = 1.0 / (latency + epsilon)
        cost_factor = 1.0 / (cost + epsilon)

        return accuracy_component * latency_factor * cost_factor

