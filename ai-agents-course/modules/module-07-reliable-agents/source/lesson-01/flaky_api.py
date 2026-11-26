# flaky_api.py: what a model API looks like on a bad day (a FAKE API, seeded so every run is the same)
import random

rng = random.Random(42)
OUTCOMES = ["200 ok"] * 6 + ["429 rate limited", "503 unavailable", "timeout", "400 bad request"]


def call_model_api(prompt: str) -> str:
    outcome = rng.choice(OUTCOMES)
    if outcome != "200 ok":
        raise RuntimeError(outcome)
    return f"answer to {prompt!r}"


counts: dict[str, int] = {}
for i in range(1, 21):
    try:
        call_model_api(f"question {i}")
        result = "200 ok"
    except RuntimeError as err:
        result = str(err)
    counts[result] = counts.get(result, 0) + 1

for result, n in sorted(counts.items(), key=lambda kv: -kv[1]):
    print(f"{result:<18} {n:>2}  {'#' * n}")
failed = 20 - counts.get("200 ok", 0)
print(f"{failed} of 20 calls failed ({failed / 20:.0%})")
