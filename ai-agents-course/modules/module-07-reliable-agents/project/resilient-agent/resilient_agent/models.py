"""The data that flows through the agent: a request, a reply, and what it cost."""
from dataclasses import dataclass, field


@dataclass(frozen=True)
class Request:
    prompt: str
    system: str = "You are a helpful assistant."
    max_tokens: int = 300
    json_schema_keys: tuple[str, ...] = ()  # if set, the reply must be a JSON object with these keys


@dataclass(frozen=True)
class Reply:
    text: str
    provider: str
    model: str
    input_tokens: int
    output_tokens: int
    cached: bool = False


@dataclass
class Prices:
    """Example prices in USD per million tokens (fictional models, not real provider prices)."""

    per_million: dict[str, tuple[float, float]] = field(default_factory=lambda: {
        "small": (0.25, 1.25),
        "large": (3.00, 15.00),
        "local": (0.0, 0.0),
    })

    def cost(self, model: str, input_tokens: int, output_tokens: int) -> float:
        price_in, price_out = self.per_million[model]
        return (input_tokens * price_in + output_tokens * price_out) / 1_000_000
