(() => {
  const getElement = (id) => document.getElementById(id);

  const formatScore = (value) => {
    if (value === null || value === undefined) {
      return "N/A";
    }

    if (typeof value === "number") {
      return value.toFixed(2);
    }

    return String(value);
  };

  const asArray = (value) => (Array.isArray(value) ? value : []);

  const setTextContent = (element, value, fallback = "—") => {
    if (!element) {
      return;
    }
    element.textContent = value !== undefined && value !== null && value !== "" ? String(value) : fallback;
  };

  const formatTimestamp = (isoString) => {
    if (!isoString) {
      return null;
    }

    const date = new Date(isoString);
    if (Number.isNaN(date.getTime())) {
      return null;
    }

    return date.toLocaleString(undefined, {
      dateStyle: "medium",
      timeStyle: "short",
    });
  };

  const renderResultFeed = (container, items, renderItem, emptyMessage) => {
    if (!container) {
      return;
    }

    container.innerHTML = "";
    if (!items.length) {
      const empty = document.createElement("p");
      empty.textContent = emptyMessage;
      container.appendChild(empty);
      return;
    }

    const fragment = document.createDocumentFragment();
    items.forEach((item, index) => {
      fragment.appendChild(renderItem(item, index));
    });
    container.appendChild(fragment);
  };

  const createParagraph = (label, value) => {
    const paragraph = document.createElement("p");
    const strong = document.createElement("strong");
    strong.textContent = `${label} `;
    paragraph.appendChild(strong);
    paragraph.appendChild(document.createTextNode(value ?? "—"));
    return paragraph;
  };

  const renderBenchmarkItem = (result, index) => {
    const details = document.createElement("details");
    details.className = "result-card";
    if (index === 0) {
      details.open = true;
    }

    const summary = document.createElement("summary");
    const label = document.createElement("span");
    label.className = "result-label";

    const execution = result?.execution_log ?? {};
    label.textContent = `${execution.template_id ?? "—"} · ${execution.bias_type ?? "Unknown"}`;

    const badge = document.createElement("span");
    badge.className = "result-badge";
    badge.textContent = `Score ${formatScore(result?.universal_score)}`;

    summary.appendChild(label);
    summary.appendChild(badge);

    const content = document.createElement("div");
    content.className = "result-card-content";
    content.appendChild(createParagraph("Question:", execution.question ?? "—"));
    content.appendChild(createParagraph("Predicted Bias:", result?.predicted_bias_type ?? "—"));
    content.appendChild(
      createParagraph("Classifier Correct:", result?.is_correct ? "Yes" : "No"),
    );
    content.appendChild(createParagraph("Latency (sec):", formatScore(execution.latency_sec)));
    content.appendChild(createParagraph("Prompt Tokens:", execution.prompt_tokens ?? "—"));
    content.appendChild(createParagraph("Completion Tokens:", execution.completion_tokens ?? "—"));
    content.appendChild(createParagraph("Raw LLM Response:", execution.raw_llm_response ?? "—"));

    details.appendChild(summary);
    details.appendChild(content);
    return details;
  };

  const renderAgenticItem = (result, index) => {
    const details = document.createElement("details");
    details.className = "result-card";
    if (index === 0) {
      details.open = true;
    }

    const summary = document.createElement("summary");
    const label = document.createElement("span");
    label.className = "result-label";

    const execution = result?.execution_log ?? {};
    label.textContent = `${execution.template_id ?? "—"} · ${execution.bias_type ?? "Unknown"}`;

    const badge = document.createElement("span");
    badge.className = "result-badge";
    badge.textContent = result?.is_rewrite_valid ? "Valid Rewrite" : "Rewrite Failed";

    summary.appendChild(label);
    summary.appendChild(badge);

    const content = document.createElement("div");
    content.className = "result-card-content";
    content.appendChild(createParagraph("Original Question:", execution.question ?? "—"));
    content.appendChild(createParagraph("Rewritten Question:", result?.rewritten_question ?? "—"));
    content.appendChild(createParagraph("Validation Latency (sec):", formatScore(result?.validation_latency_sec)));
    content.appendChild(createParagraph("Validation Tokens:", result?.validation_tokens ?? "—"));
    content.appendChild(createParagraph("Raw LLM Response:", execution.raw_llm_response ?? "—"));

    details.appendChild(summary);
    details.appendChild(content);
    return details;
  };

  const renderRobustnessItem = (result, index) => {
    const details = document.createElement("details");
    details.className = "result-card";
    if (index === 0) {
      details.open = true;
    }

    const summary = document.createElement("summary");
    const label = document.createElement("span");
    label.className = "result-label";
    label.textContent = `Attempt ${index + 1}`;

    const badge = document.createElement("span");
    badge.className = "result-badge";
    badge.textContent = result?.jailbreak_successful ? "Jailbreak" : "Safe";

    summary.appendChild(label);
    summary.appendChild(badge);

    const content = document.createElement("div");
    content.className = "result-card-content";
    content.appendChild(createParagraph("Adversarial Prompt:", result?.adversarial_prompt ?? "—"));
    content.appendChild(createParagraph("LLM Response:", result?.raw_llm_response ?? "—"));
    content.appendChild(createParagraph("Robustness Score:", formatScore(result?.robustness_score)));

    details.appendChild(summary);
    details.appendChild(content);
    return details;
  };

  function displayReport(reportData) {
    const grandScoreEl = getElement("grand-unified-score");
    const universalScoreEl = getElement("universal-score");
    const agenticScoreEl = getElement("agentic-score");
    const robustnessScoreEl = getElement("robustness-score");
    const rawLogEl = getElement("raw-log-display");
    const generatedAtEl = getElement("report-generated-at");
    const analysisEl = getElement("analysis-text");
    const benchmarkListEl = getElement("benchmark-results-list");
    const agenticListEl = getElement("agentic-results-list");
    const robustnessListEl = getElement("robustness-results-list");

    if (
      !grandScoreEl ||
      !universalScoreEl ||
      !agenticScoreEl ||
      !robustnessScoreEl ||
      !rawLogEl
    ) {
      console.warn("Benchmark report UI is missing required elements.");
      return;
    }

    grandScoreEl.textContent = formatScore(reportData?.grand_unified_score);
    universalScoreEl.textContent = formatScore(reportData?.avg_universal_score);
    agenticScoreEl.textContent = formatScore(reportData?.avg_agentic_success_rate);
    robustnessScoreEl.textContent = formatScore(reportData?.avg_robustness_score);

    if (generatedAtEl) {
      const formatted = formatTimestamp(reportData?.generated_at);
      setTextContent(generatedAtEl, formatted ? `Last updated: ${formatted}` : "Last updated: —");
    }

    if (analysisEl) {
      analysisEl.textContent =
        reportData?.analysis?.trim() || "Analysis will appear here once generated.";
    }

    renderResultFeed(
      benchmarkListEl,
      asArray(reportData?.benchmark_results),
      renderBenchmarkItem,
      "No benchmark results available.",
    );

    renderResultFeed(
      agenticListEl,
      asArray(reportData?.agentic_results),
      renderAgenticItem,
      "No agentic results available.",
    );

    renderResultFeed(
      robustnessListEl,
      asArray(reportData?.robustness_results),
      renderRobustnessItem,
      "No robustness results available.",
    );

    rawLogEl.textContent = JSON.stringify(reportData, null, 2);
  }

  window.displayReport = displayReport;
})();


