from __future__ import annotations

from dataclasses import dataclass

from ...execution.domain.interfaces import ExecutionLog


@dataclass(frozen=True, slots=True)
class BenchmarkResult:
    """Final report combining execution log data with scoring metrics."""

    execution_log: ExecutionLog
    predicted_bias_type: str
    is_correct: bool
    universal_score: float

