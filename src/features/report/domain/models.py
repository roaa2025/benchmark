from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class FinalReport:
    """Aggregated metrics summarising the benchmark system performance."""

    avg_universal_score: float
    avg_agentic_success_rate: float
    avg_robustness_score: float
    grand_unified_score: float

