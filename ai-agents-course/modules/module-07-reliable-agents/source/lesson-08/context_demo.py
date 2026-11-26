# context_demo.py: measure the context BEFORE the call, trim it, and keep within a budget
PRICE_IN, PRICE_OUT = 3.00, 15.00  # example USD per million tokens (not a real price list)


def tokens(text: str) -> int:
    return max(1, len(text) // 4)  # rough: ~4 characters per English token


def cost(input_tokens: int, max_output: int) -> float:
    return (input_tokens * PRICE_IN + max_output * PRICE_OUT) / 1_000_000


def trim(result: str, max_tokens: int) -> str:
    if tokens(result) <= max_tokens:
        return result
    keep = max_tokens * 2  # characters at each end
    return result[:keep] + f"\n...[{len(result) - 2 * keep} chars trimmed]...\n" + result[-keep:]


system = "You are a support agent. Be brief."
tool_result = "order 1842: shipped\n" + "log line: ok\n" * 4000 + "ERROR: payment declined"
question = "Why was order 1842 not delivered?"

before = tokens(system + tool_result + question)
print(f"before: {before:,} tokens, worst case ${cost(before, 500):.4f} per call")
small = trim(tool_result, max_tokens=200)
after = tokens(system + small + question)
print(f"after:  {after:,} tokens, worst case ${cost(after, 500):.4f} per call")
print("kept the start and the end:", small.splitlines()[0], "|", small.splitlines()[-1])

BUDGET = 0.01  # USD per request
for name, n in [("trimmed", after), ("untrimmed", before)]:
    verdict = "send" if cost(n, 500) <= BUDGET else "refuse: over budget"
    print(f"{name:<9} -> {verdict}")
