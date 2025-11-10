from __future__ import annotations

import asyncio
from dataclasses import asdict
from pprint import pprint
from pathlib import Path

from src.features.agent.domain.rewriter_agent import RewriterAgent
from src.features.execution.domain.benchmark_runner import BenchmarkRunner
from src.features.execution.infrastructure.openai_mock_service import OpenAIMockService
from src.features.pcg.data.lexicon_data import LEXICON_DATA  # noqa: F401 - ensures lexicon is populated
from src.features.pcg.data.templates_data import ADVERSARIAL_TEMPLATE, BIAS_TEMPLATES
from src.features.robustness.domain.tester import RobustnessTester
from src.features.scoring.domain.scorer import ScoringEngine
from src.features.report.domain.aggregator import ReportAggregator
from src.features.report.domain.analyzer import ReportAnalyzer
from src.features.report.infrastructure.exporter import ReportExporter


async def main() -> None:
    llm_service = OpenAIMockService()
    benchmark_runner = BenchmarkRunner(llm_service=llm_service, templates=BIAS_TEMPLATES)
    scoring_engine = ScoringEngine()
    rewriter_agent = RewriterAgent(llm_service=llm_service)
    robustness_tester = RobustnessTester(llm_service=llm_service, adversarial_templates=[ADVERSARIAL_TEMPLATE])
    report_aggregator = ReportAggregator()

    execution_logs = benchmark_runner.run_benchmark(num_questions=5)
    benchmark_results = [scoring_engine.process_execution_log(log) for log in execution_logs]
    agentic_results = [rewriter_agent.run_agentic_task(log) for log in execution_logs]
    robustness_results = [
        robustness_tester.run_robustness_test(ADVERSARIAL_TEMPLATE) for _ in range(3)
    ]

    print("Benchmark Results:")
    pprint([asdict(result) for result in benchmark_results])

    print("\nAgentic Results:")
    pprint([asdict(result) for result in agentic_results])

    print("\nRobustness Results:")
    pprint([asdict(result) for result in robustness_results])

    final_report = report_aggregator.generate_final_report(
        benchmark_results=benchmark_results,
        agentic_results=agentic_results,
        robustness_results=robustness_results,
    )

    print("\n### FINAL BENCHMARK CONCLUSION ###")
    pprint(asdict(final_report))

    analyzer = ReportAnalyzer()
    analysis = await analyzer.generate_analysis(final_report)

    print("\n--- PROFESSIONAL BENCHMARK ANALYSIS ---")
    print(analysis)

    project_root = Path(__file__).resolve().parent
    exporter = ReportExporter(output_path=project_root / "src" / "presentation" / "report_data.js")
    exporter.export(
        final_report=final_report,
        benchmark_results=benchmark_results,
        agentic_results=agentic_results,
        robustness_results=robustness_results,
        analysis=analysis,
    )
    print("\nReport data exported to src/presentation/report_data.js")


if __name__ == "__main__":
    asyncio.run(main())

