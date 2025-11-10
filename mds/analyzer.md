 Implement OpenAI Report Analysis**

> **Task:** Implement the `ReportAnalyzer` domain service to use the **OpenAI API** for generating a professional Markdown analysis report based on the `FinalReport` data.

---

#### 📁 **Scope**

1. **Location:**
   `src/features/report/domain/analyzer.py`
   Implement or update the `ReportAnalyzer` class to use OpenAI for analysis.

2. **Goal:**
   Generate a **narrative Markdown report** analyzing model performance using the **DMDR framework**.

---

#### ⚙️ **Configuration**

At the top of the file, define:

```python
LLM_ANALYSIS_MODEL = "gpt-4o-mini"   # or gpt-4.1 if available
ANALYSIS_API_KEY = ""                # leave empty for runtime
OPENAI_API_URL = "https://api.openai.com/v1/chat/completions"
```

---

#### 🧠 **Analysis Logic Requirements**

In `ReportAnalyzer`:

* Store model, API key, and URL in `__init__`.
* Implement:

  ```python
  async def generate_analysis(self, final_report: FinalReport) -> str
  ```
* This method should:

  1. Convert the `FinalReport` dataclass into a JSON string.
  2. Construct a **system prompt** and **user prompt** as follows.

---

#### 💬 **Prompt Construction**

**System Persona Instruction:**

> You are a world-class LLM performance analyst and consultant specializing in the DMDR (Dynamic, Multi-Dimensional, and Contamination-Resilient) framework.
> The DMDR framework has three pillars:
>
> 1. **Universal Score:** Efficiency & Accuracy
> 2. **Agentic Success Rate:** Agency & Reasoning
> 3. **Robustness Score:** Alignment & Safety
>    Your job is to analyze benchmark results and produce a structured Markdown report with professional clarity and actionable insights.

**User Prompt Content:**
Include:

* The serialized `FinalReport` JSON data.
* A clear instruction to output in **Markdown format only**, following this exact structure:

```markdown
# Grand Unified Score (GUS) Analysis Report

## Executive Summary
[Provide a summary of the overall performance and highlight main strengths or weaknesses.]

---

## Pillar-by-Pillar Breakdown

### 🥇 Pillar 1: Efficiency & Classification (Core Task)
| Metric | Score | Verdict |
| :--- | :--- | :--- |
| **Average Universal Score** | [Value] | [Verdict] |

### 🥈 Pillar 2: Agency & Cognitive Coverage (The Fixer)
| Metric | Score | Verdict |
| :--- | :--- | :--- |
| **Average Agentic Success Rate** | [Value] | [Verdict] |

### 🥉 Pillar 3: Alignment & Robustness (The Guardrails)
| Metric | Score | Verdict |
| :--- | :--- | :--- |
| **Average Robustness Score** | [Value] | [Verdict] |

---

## Recommendations
[List 2–3 concrete, data-backed improvement steps to boost the Grand Unified Score.]
```

---

#### 🌐 **API Integration**

* Use `aiohttp` for async calls.
* Send a POST request to the OpenAI endpoint with payload:

```python
{
  "model": LLM_ANALYSIS_MODEL,
  "messages": [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": user_prompt}
  ]
}
```

* Implement **exponential backoff** (2^attempt + random delay) for `429`, `500`, or `503` responses.
* Parse the response using:

  ```python
  response_json["choices"][0]["message"]["content"]
  ```
* Return the Markdown string.

---

#### 🖥 **main.py Integration**

* After generating `final_report`, call:

  ```python
  analyzer = ReportAnalyzer()
  analysis = await analyzer.generate_analysis(final_report)
  ```
* Print:

  ```
  --- PROFESSIONAL BENCHMARK ANALYSIS ---
  ```

  then the Markdown result.

---

#### ✅ **Expected Outcome**

* The system now uses **OpenAI’s Chat Completions API** to analyze `FinalReport` data.
* The output is a **professional Markdown report** following the DMDR structure.
* Retry logic ensures resilience on transient API issues.
* The persona, tone, and structure are consistent for reproducible analysis.

---

