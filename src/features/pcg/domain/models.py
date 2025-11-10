from __future__ import annotations

from dataclasses import dataclass
from typing import ClassVar, Dict, List, Sequence


@dataclass(frozen=True, slots=True)
class BiasTemplate:
    """Immutable definition of a survey bias question template."""

    template_id: str
    bias_type: str
    template_string: str
    required_components: List[str]


class Lexicon:
    """Static container for component substitution values."""

    components: ClassVar[Dict[str, List[str]]] = {}

    @classmethod
    def get_component_values(cls, component_key: str) -> List[str]:
        """Retrieve the substitution list for the given component key."""
        try:
            return cls.components[component_key]
        except KeyError as exc:
            raise KeyError(f"Component '{component_key}' not found in lexicon.") from exc

