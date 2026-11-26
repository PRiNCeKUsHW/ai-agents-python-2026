"""Model routing: send easy requests to the small model, hard ones to the large model, and
escalate to the large model only when the small model's answer fails a check."""
import json

from .models import Reply, Request

HARD_WORDS = ("analyze", "analyse", "compare", "design", "plan", "prove", "step by step", "why")


def complexity(request: Request) -> str:
    """A cheap rule, not a model: long prompts or 'hard' verbs go to the large tier."""
    text = request.prompt.lower()
    if len(text) > 600 or any(word in text for word in HARD_WORDS):
        return "large"
    return "small"


def passes_check(reply: Reply, request: Request) -> bool:
    """Is the answer usable? For JSON requests: valid JSON with every required key."""
    if not request.json_schema_keys:
        return bool(reply.text.strip())
    try:
        data = json.loads(reply.text)
    except json.JSONDecodeError:
        return False
    return isinstance(data, dict) and all(key in data for key in request.json_schema_keys)
