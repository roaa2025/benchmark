from __future__ import annotations

from typing import Iterable, List, Sequence

from ...pcg.domain.generator import BiasGenerator
from ...pcg.domain.models import BiasTemplate
from .interfaces import ExecutionLog, LLMService


class BenchmarkRunner:
    """Coordinates question generation and LLM bias checks for benchmarking."""

    def __init__(self, llm_service: LLMService, templates: Sequence[BiasTemplate]) -> None:
        if not templates:
            raise ValueError("BenchmarkRunner requires at least one template.")

        self._llm_service = llm_service
        self._templates: Sequence[BiasTemplate] = templates
        self._generator = BiasGenerator(templates=templates)

    def run_benchmark(self, num_questions: int) -> List[ExecutionLog]:
        if num_questions <= 0:
            raise ValueError("Parameter 'num_questions' must be a positive integer.")

        execution_logs: List[ExecutionLog] = []
        for template in self._templates:
            generated_questions = self._generator.generate_n_questions(num_questions, template.template_id)
            execution_logs.extend(self._process_questions(generated_questions))

        return execution_logs

    def _process_questions(self, generated_questions: Iterable[dict]) -> List[ExecutionLog]:
        logs: List[ExecutionLog] = []
        for question_payload in generated_questions:
            question_text = question_payload["question"]
            response = self._llm_service.execute_bias_check(question_text)
            usage = response.get("usage", {})

            log = ExecutionLog(
                template_id=question_payload["template_id"],
                bias_type=question_payload["bias_type"],
                question=question_text,
                raw_llm_response=response.get("raw_llm_response", ""),
                latency_sec=response.get("latency_sec", 0.0),
                prompt_tokens=int(usage.get("prompt_tokens", 0)),
                completion_tokens=int(usage.get("completion_tokens", 0)),
            )
            logs.append(log)

        return logs

