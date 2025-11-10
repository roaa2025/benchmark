I am expanding the benchmark system, strictly adhering to Clean Architecture and a feature-first approach. The goal is to introduce the first layer of multi-dimensional scoring: Efficiency (Latency and Cost) tracking.

New Feature: LLM Execution and Efficiency Logger.

Assume the system will use a placeholder/mocked openai.OpenAI service for this exercise. The focus is on the architecture, not the live API call.

Please generate the Python code structured into the following files/layers:

1. src/features/execution/domain/interfaces.py (Domain Interface)
Define an Abstract Base Class (ABC) LLMService with one abstract method:

execute_bias_check(question: str) -> dict: Takes a question and returns a dictionary of results.

Define a dataclass ExecutionLog with fields:

template_id (str)

bias_type (str)

question (str)

raw_llm_response (str)

latency_sec (float)

prompt_tokens (int)

completion_tokens (int)

2. src/features/execution/infrastructure/openai_mock_service.py (Infrastructure Implementation)
Define a concrete class OpenAIMockService that inherits from LLMService.

Implement the execute_bias_check(self, question: str) -> dict method:

Simulate Latency: Use time.sleep(random.uniform(0.5, 2.0)) to simulate a realistic API latency.

Simulate LLM Call:

The method should start a timer (time.perf_counter()) before the sleep and stop it afterward.

It should return a dictionary simulating the full LLM response, including the generated question, the raw LLM response, and the usage metrics.

Mocked Return Data: The return dictionary should look like this (but with calculated latency):

Python

{
    "raw_llm_response": "Biased: YES. Type: Loaded Question. Confidence: 95%",
    "usage": {
        "prompt_tokens": len(question) // 2 + 50, # Simple token estimation
        "completion_tokens": 30,
    },
    "latency_sec": calculated_time,
}
3. src/features/execution/domain/benchmark_runner.py (Business Logic/Use Case)
Define a class BenchmarkRunner.

The __init__ should take an instance of LLMService (the interface) and a list of templates.

Implement a method run_benchmark(self, num_questions: int) -> list[ExecutionLog]:

Use the existing PCG logic (imported BiasGenerator) to generate num_questions.

Loop through each generated question.

Call the injected LLMService.execute_bias_check(question).

Use the results to instantiate an ExecutionLog object.

Return the final list of ExecutionLog objects.

4. main.py (Presentation/CLI Usage)
Refactor main.py to use the new BenchmarkRunner.

Import the new classes from the execution feature.

Instantiate the OpenAIMockService (the concrete implementation).

Instantiate the BenchmarkRunner with the service and the template data.

Run the benchmark for a total of 10 questions (5 LQQ, 5 DBQ).

Print the generated list of ExecutionLog objects clearly using pprint to show the logged latency and token counts.

Goal: The final output must be five separate, syntactically correct Python files adhering to the Clean Architecture layers, ready for execution. You must ensure main.py correctly orchestrates the PCG generation and the new LLM execution/logging process."