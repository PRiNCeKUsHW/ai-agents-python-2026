# adapters.py: one ModelClient interface, real providers behind it (a SKETCH: needs SDKs and keys)
from typing import Protocol


class ModelClient(Protocol):
    name: str
    def complete(self, prompt: str) -> str: ...


class AnthropicClient:
    name = "anthropic"
    def __init__(self, model: str) -> None:
        import anthropic
        self.sdk, self.model = anthropic.Anthropic(), model  # reads ANTHROPIC_API_KEY
    def complete(self, prompt: str) -> str:
        msg = self.sdk.messages.create(model=self.model, max_tokens=500,
                                       messages=[{"role": "user", "content": prompt}])
        return msg.content[0].text


class OpenAIClient:
    name = "openai"
    def __init__(self, model: str) -> None:
        import openai
        self.sdk, self.model = openai.OpenAI(), model  # reads OPENAI_API_KEY
    def complete(self, prompt: str) -> str:
        r = self.sdk.chat.completions.create(model=self.model,
                                             messages=[{"role": "user", "content": prompt}])
        return r.choices[0].message.content or ""


class GeminiClient:
    name = "gemini"
    def __init__(self, model: str) -> None:
        from google import genai
        self.sdk, self.model = genai.Client(), model  # reads GEMINI_API_KEY
    def complete(self, prompt: str) -> str:
        return self.sdk.models.generate_content(model=self.model, contents=prompt).text or ""


class OllamaClient:
    name = "ollama"  # a local model: no key, no per-token cost, runs on your machine
    def __init__(self, model: str) -> None:
        import ollama
        self.sdk, self.model = ollama, model
    def complete(self, prompt: str) -> str:
        r = self.sdk.chat(model=self.model, messages=[{"role": "user", "content": prompt}])
        return r["message"]["content"]


def status_of(err: Exception) -> int | None:
    """Every SDK raises its own exception classes; most carry the HTTP status somewhere."""
    for attr in ("status_code", "code", "status"):
        value = getattr(err, attr, None)
        if isinstance(value, int):
            return value
    return None  # a network error or a timeout: no HTTP status at all
