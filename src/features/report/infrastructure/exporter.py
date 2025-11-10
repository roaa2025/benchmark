from __future__ import annotations

import json
from dataclasses import asdict
from datetime import datetime, timezone
from pathlib import Path
from typing import Sequence

from ...agent.domain.models import AgenticResult
from ...robustness.domain.models import RobustnessResult
from ...scoring.domain.models import BenchmarkResult
from ..domain.models import FinalReport


class ReportExporter:
    """Persist benchmark artefacts into the presentation layer."""

    def __init__(self, *, output_path: Path) -> None:
        self.output_path = output_path

    def export(
        self,
        *,
        final_report: FinalReport,
        benchmark_results: Sequence[BenchmarkResult],
        agentic_results: Sequence[AgenticResult],
        robustness_results: Sequence[RobustnessResult],
        analysis: str,
    ) -> None:
        """Write the combined report payload as a JavaScript module."""
        payload = {
            "generated_at": datetime.now(timezone.utc).isoformat(),
            "grand_unified_score": final_report.grand_unified_score,
            "avg_universal_score": final_report.avg_universal_score,
            "avg_agentic_success_rate": final_report.avg_agentic_success_rate,
            "avg_robustness_score": final_report.avg_robustness_score,
            "final_report": asdict(final_report),
            "analysis": analysis,
            "benchmark_results": [asdict(result) for result in benchmark_results],
            "agentic_results": [asdict(result) for result in agentic_results],
            "robustness_results": [asdict(result) for result in robustness_results],
            "execution_logs": [asdict(result.execution_log) for result in benchmark_results],
        }

        serialized = json.dumps(payload, indent=2, sort_keys=True)
        content = f"const REPORT_DATA = {serialized};\n"
        self.output_path.write_text(content, encoding="utf-8")


