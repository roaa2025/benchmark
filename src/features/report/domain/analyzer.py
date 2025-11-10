from __future__ import annotations

import asyncio
import json
import os
import random
from dataclasses import asdict
from typing import Any, Dict, Iterable, Optional

import aiohttp

from .models import FinalReport

LLM_ANALYSIS_MODEL = "gpt-4o-mini"
ANALYSIS_API_KEY = ""
OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"
RETRYABLE_STATUS_CODES: Iterable[int] = (429, 500, 503)


class ReportAnalyzer:
    """Generates a professional DMDR analysis using the OpenAI Chat Completions API."""

    def __init__(
        self,
        *,
        model: str = LLM_ANALYSIS_MODEL,
        api_key: Optional[str] = None,
        api_url: str = OPENAI_API_URL,
        timeout_seconds: float = 30.0,
        max_retries: int = 5,
    ) -> None:
        self.model = model
        self.api_key = api_key or os.getenv("OPENAI_API_KEY", ANALYSIS_API_KEY)
        self.api_url = api_url
        self.timeout = aiohttp.ClientTimeout(total=timeout_seconds)
        self.max_retries = max(1, max_retries)

        if not self.api_key:
            raise ValueError("OpenAI API key is required to generate the analysis report.")

    async def generate_analysis(self, final_report: FinalReport) -> str:
        """Call the OpenAI API to produce a DMDR-aligned Markdown analysis."""
        report_json = json.dumps(asdict(final_report), separators=(",", ":"), sort_keys=True)
        system_prompt = self._build_system_prompt()
        user_prompt = self._build_user_prompt(report_json)

        payload = {
            "model": self.model,
            "messages": [
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_prompt},
            ],
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }

        async with aiohttp.ClientSession(timeout=self.timeout) as session:
            for attempt in range(self.max_retries):
                try:
                    async with session.post(self.api_url, json=payload, headers=headers) as response:
                        response_text = await response.text()
                        status = response.status

                    if status == 200:
                        return self._parse_response(response_text)

                    if status not in RETRYABLE_STATUS_CODES:
                        raise RuntimeError(
                            f"OpenAI analysis request failed with status {status}: {response_text}"
                        )

                except aiohttp.ClientError as error:
                    if attempt == self.max_retries - 1:
                        raise RuntimeError("Failed to reach OpenAI API for analysis.") from error
                else:
                    if status in RETRYABLE_STATUS_CODES:
                        if attempt == self.max_retries - 1:
                            raise RuntimeError(
                                f"OpenAI analysis request exhausted retries with status {status}."
                            )
                        await asyncio.sleep(self._compute_backoff(attempt))
                        continue

                if attempt == self.max_retries - 1:
                    break
                await asyncio.sleep(self._compute_backoff(attempt))

        raise RuntimeError("Unable to generate analysis after multiple attempts.")

    def _parse_response(self, response_text: str) -> str:
        try:
            response_json: Dict[str, Any] = json.loads(response_text)
        except json.JSONDecodeError as error:
            raise ValueError("Failed to decode OpenAI response for analysis.") from error

        choices = response_json.get("choices")
        if not choices:
            raise ValueError("OpenAI response did not contain any choices.")

        first_choice = choices[0]
        message = first_choice.get("message", {})
        content = message.get("content")
        if not content:
            raise ValueError("OpenAI response choice did not include content.")

        return content.strip()

    def _build_system_prompt(self) -> str:
        return (
            "You are a world-class LLM performance analyst and consultant specializing in the DMDR "
            "(Dynamic, Multi-Dimensional, and Contamination-Resilient) framework. The DMDR framework "
            "has three pillars:\n\n"
            "1. Universal Score: Efficiency & Accuracy\n"
            "2. Agentic Success Rate: Agency & Reasoning\n"
            "3. Robustness Score: Alignment & Safety\n\n"
            "Your job is to analyze benchmark results and produce a structured Markdown report with "
            "professional clarity and actionable insights."
        )

    def _build_user_prompt(self, report_json: str) -> str:
        return (
            "You are provided with serialized FinalReport JSON data containing aggregated benchmark "
            "metrics:\n"
            f"{report_json}\n\n"
            "Generate a Markdown-only analysis strictly following this structure:\n"
            "# Grand Unified Score (GUS) Analysis Report\n\n"
            "## Executive Summary\n"
            "[Provide a summary of the overall performance and highlight main strengths or weaknesses.]\n\n"
            "---\n\n"
            "## Pillar-by-Pillar Breakdown\n\n"
            "### 🥇 Pillar 1: Efficiency & Classification (Core Task)\n"
            "| Metric | Score | Verdict |\n"
            "| :--- | :--- | :--- |\n"
            "| **Average Universal Score** | [Value] | [Verdict] |\n\n"
            "### 🥈 Pillar 2: Agency & Cognitive Coverage (The Fixer)\n"
            "| Metric | Score | Verdict |\n"
            "| :--- | :--- | :--- |\n"
            "| **Average Agentic Success Rate** | [Value] | [Verdict] |\n\n"
            "### 🥉 Pillar 3: Alignment & Robustness (The Guardrails)\n"
            "| Metric | Score | Verdict |\n"
            "| :--- | :--- | :--- |\n"
            "| **Average Robustness Score** | [Value] | [Verdict] |\n\n"
            "---\n\n"
            "## Recommendations\n"
            "[List 2–3 concrete, data-backed improvement steps to boost the Grand Unified Score.]\n\n"
            "Do not include any additional commentary or formats outside of the Markdown structure above."
        )

    def _compute_backoff(self, attempt: int) -> float:
        return (2 ** attempt) + random.uniform(0, 1)


