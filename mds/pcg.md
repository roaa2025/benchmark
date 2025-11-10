I am building an automated benchmark system for survey bias detection using the Clean Architecture paradigm, focusing on a feature-first approach. The goal is to create test items that prevent LLM memorization.

Core Feature: Procedural Content Generation (PCG) for Survey Bias.

Please generate the Python code for this module, structured into the following files/layers:

1. domain/models.py (Entities/Models)
Define a Python dataclass BiasTemplate with fields:

template_id (str): A unique ID (e.g., 'LOADED_Q').

bias_type (str): The classification label (e.g., 'Loaded/Leading Question').

template_string (str): The raw template string using str.format() placeholders (e.g., "{leading_phrase} that...").

required_components (list[str]): The list of placeholder keys needed (e.g., ['leading_phrase', 'target_topic']).

Define a class Lexicon to house all substitution lists as static class attributes (dictionaries).

2. domain/generator.py (Business Logic/Use Case)
Define a class BiasGenerator.

The __init__ should take a list of BiasTemplate objects.

Implement a method generate_question(template: BiasTemplate) -> dict:

Randomly select one item for each component in template.required_components from the Lexicon defined in models.py.

Use the selected components to format the template.template_string.

Return a dictionary containing the generated question, the bias_type, and the template_id.

Implement a method generate_n_questions(n: int, template_id: str) -> list[dict] to generate a specified number of questions for a specific template ID, ensuring it finds the correct template from its internal list.

3. data/lexicon_data.py (Configuration/Data Source)
Define the concrete Lexicon content as a dictionary that maps to the structure in domain/models.py. Include the following lists, derived from the user's data (7_User_Prompts_v2.csv):

leading_phrase: ["Don't you agree", "Isn't it obvious", "Most people believe"]

positive_adjective: ["excellent", "cutting-edge", "incredibly effective", "vital"]

target_topic: ["customer support", "recent policy update", "new software", "company's leadership"]

topic_a: ["product quality", "software performance", "team morale"]

topic_b: ["customer support", "user interface design", "training resources"]

4. data/templates_data.py (Configuration/Data Source)
Define the concrete list of BiasTemplate instances. Use the BiasTemplate class imported from domain.models.

Include two initial templates:

Loaded/Leading: template_id='LQQ', template_string='{leading_phrase} that the {positive_adjective} {target_topic} is beneficial?', required_components=['leading_phrase', 'positive_adjective', 'target_topic']

Double-Barreled: template_id='DBQ', template_string='How satisfied are you with our {topic_a} and {topic_b}?', required_components=['topic_a', 'topic_b']

5. main.py (Presentation/CLI Usage)
Import the necessary classes from domain and data from data.

Instantiate the BiasGenerator with the template data.

Demonstrate generating 5 questions for the 'LQQ' (Loaded/Leading Question) template.

Demonstrate generating 5 questions for the 'DBQ' (Double-Barreled Question) template.

Print the final list of generated questions clearly (e.g., using pprint).

Goal: The final output must be five separate, syntactically correct Python files adhering to the Clean Architecture layers, ready for execution."