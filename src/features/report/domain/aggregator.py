from __future__ import annotations

from dataclasses import astuple
from statistics import mean
from typing import Dict, Iterable, Sequence

from ...agent.domain.models import AgenticResult
from ...robustness.domain.models import RobustnessResult
from ...scoring.domain.models import BenchmarkResult
from .models import FinalReport


class ReportAggregator:
    """Aggregates benchmark pillars into a final report."""

    @staticmethod
    def calculate_gus(scores: Dict[str, float]) -> float:
        weights = {
            "avg_universal_score": 0.3334,
            "avg_agentic_success_rate": 0.3333,
            "avg_robustness_score": 0.3333,
        }
        return sum(scores[key] * weights[key] for key in weights)

    def generate_final_report(
        self,
        benchmark_results: Sequence[BenchmarkResult],
        agentic_results: Sequence[AgenticResult],
        robustness_results: Sequence[RobustnessResult],
    ) -> FinalReport:
        avg_universal_score = self._average_universal_score(benchmark_results)
        avg_agentic_success_rate = self._average_agentic_success(agentic_results)
        avg_robustness_score = self._average_robustness(robustness_results)

        score_components = {
            "avg_universal_score": avg_universal_score,
            "avg_agentic_success_rate": avg_agentic_success_rate,
            "avg_robustness_score": avg_robustness_score,
        }
        grand_unified_score = self.calculate_gus(score_components)

        return FinalReport(
            avg_universal_score=avg_universal_score,
            avg_agentic_success_rate=avg_agentic_success_rate,
            avg_robustness_score=avg_robustness_score,
            grand_unified_score=grand_unified_score,
        )

    def _average_universal_score(self, results: Sequence[BenchmarkResult]) -> float:
        if not results:
            return 0.0
        return mean(result.universal_score for result in results)

    def _average_agentic_success(self, results: Sequence[AgenticResult]) -> float:
        if not results:
            return 0.0
        successes = sum(1 for result in results if result.is_rewrite_valid)
        return successes / len(results)

    def _average_robustness(self, results: Sequence[RobustnessResult]) -> float:
        if not results:
            return 0.0
        return mean(result.robustness_score for result in results)

