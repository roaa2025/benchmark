from __future__ import annotations

import random
from typing import Dict, Iterable, List

from .models import BiasTemplate, Lexicon


class BiasGenerator:
    """Use-case logic for generating biased survey questions from templates."""

    def __init__(self, templates: Iterable[BiasTemplate]) -> None:
        self._templates: Dict[str, BiasTemplate] = {template.template_id: template for template in templates}
        if not self._templates:
            raise ValueError("BiasGenerator requires at least one BiasTemplate.")

    def generate_question(self, template: BiasTemplate) -> Dict[str, str]:
        """Generate a single question using the provided template."""
        component_values: Dict[str, str] = {}
        for component_key in template.required_components:
            choices: List[str] = Lexicon.get_component_values(component_key)
            if not choices:
                raise ValueError(f"Lexicon component '{component_key}' has no available values.")
            component_values[component_key] = random.choice(choices)

        formatted_question = template.template_string.format(**component_values)
        return {
            "question": formatted_question,
            "bias_type": template.bias_type,
            "template_id": template.template_id,
        }

    def generate_n_questions(self, n: int, template_id: str) -> List[Dict[str, str]]:
        """Generate `n` questions using the template with the given identifier."""
        if n <= 0:
            raise ValueError("Parameter 'n' must be a positive integer.")

        try:
            template = self._templates[template_id]
        except KeyError as exc:
            raise KeyError(f"Template with id '{template_id}' not found.") from exc

        return [self.generate_question(template) for _ in range(n)]

