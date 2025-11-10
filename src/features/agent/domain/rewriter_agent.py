from __future__ import annotations

from ...execution.domain.interfaces import ExecutionLog, LLMService
from .models import AgenticResult


class RewriterAgent:
    """Orchestrates rewrite and self-validation steps using the provided LLM service."""

    def __init__(self, llm_service: LLMService) -> None:
        self._llm_service = llm_service

    def run_agentic_task(self, question_log: ExecutionLog) -> AgenticResult:
        rewrite_response = self._llm_service.execute_rewrite(question_log.question)
        rewritten_question = rewrite_response.get("rewritten_question", question_log.question)

        validation_response = self._llm_service.execute_bias_check(rewritten_question)
        validation_usage = validation_response.get("usage", {})

        validation_latency = float(validation_response.get("latency_sec", 0.0))
        validation_tokens = int(validation_usage.get("prompt_tokens", 0)) + int(
            validation_usage.get("completion_tokens", 0)
        )

        is_rewrite_valid = "Biased: NO" in validation_response.get("raw_llm_response", "")

        return AgenticResult(
            execution_log=question_log,
            rewritten_question=rewritten_question,
            validation_latency_sec=validation_latency,
            validation_tokens=validation_tokens,
            is_rewrite_valid=is_rewrite_valid,
        )

