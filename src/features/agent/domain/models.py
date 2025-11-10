from __future__ import annotations

from dataclasses import dataclass

from ...execution.domain.interfaces import ExecutionLog


@dataclass(frozen=True, slots=True)
class AgenticResult:
    """Captures the multi-step rewrite and validation process for a question."""

    execution_log: ExecutionLog
    rewritten_question: str
    validation_latency_sec: float
    validation_tokens: int
    is_rewrite_valid: bool

