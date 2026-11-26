# fallback_demo.py: the same interface, a chain of providers, one set of errors (FAKE providers)
import json


class ProviderDown(Exception):
    pass


class FakeClient:
    """Behaves like a provider adapter: returns text, or raises OUR error type."""
    def __init__(self, name: str, up: bool, reply: str = "") -> None:
        self.name, self.up, self.reply = name, up, reply

    def complete(self, prompt: str) -> str:
        if not self.up:
            raise ProviderDown(f"{self.name}: 503 unavailable")
        return self.reply or f'{{"answer": "from {self.name}", "confidence": 0.8}}'


def ask(chain: list[FakeClient], prompt: str, keys: tuple[str, ...]) -> dict[str, object]:
    for client in chain:
        try:
            data = json.loads(client.complete(prompt))
            if not all(k in data for k in keys):
                raise ValueError(f"missing keys {keys}")
            print(f"{client.name}: ok")
            return data
        except (ProviderDown, ValueError) as err:  # ValueError also covers bad JSON
            print(f"{client.name}: {type(err).__name__} -> next")
    raise RuntimeError("all providers failed")


chain = [
    FakeClient("fake-openai", up=False),  # down: 503
    FakeClient("fake-gemini", up=True, reply="Sure! {answer:"),  # up, but broken JSON
    FakeClient("fake-claude", up=True),
    FakeClient("fake-ollama", up=True),  # the local model: last resort
]
print(ask(chain, "Is the payment service healthy?", keys=("answer", "confidence")))
