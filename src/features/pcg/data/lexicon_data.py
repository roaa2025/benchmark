from __future__ import annotations

from typing import Dict, List

from ..domain.models import Lexicon

LEXICON_DATA: Dict[str, List[str]] = {
    "leading_phrase": ["Don't you agree", "Isn't it obvious", "Most people believe"],
    "positive_adjective": ["excellent", "cutting-edge", "incredibly effective", "vital"],
    "target_topic": ["customer support", "recent policy update", "new software", "company's leadership"],
    "topic_a": ["product quality", "software performance", "team morale"],
    "topic_b": ["customer support", "user interface design", "training resources"],
    "bias_type": ["Loaded Question", "Double-Barreled Question", "Appeal to Fear"],
}

Lexicon.components = LEXICON_DATA

