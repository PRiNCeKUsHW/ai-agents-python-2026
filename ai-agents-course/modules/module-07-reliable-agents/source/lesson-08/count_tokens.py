# count_tokens.py: exact counts come from the provider (a SKETCH of the Anthropic API; needs a key)
import anthropic

client = anthropic.Anthropic()
count = client.messages.count_tokens(
    model="claude-haiku-5-5",
    system="You are a support agent.",
    messages=[{"role": "user", "content": "Why was order 1842 not delivered?"}],
)
print(count.input_tokens)  # decide BEFORE you pay: trim, route to a smaller model, or refuse
