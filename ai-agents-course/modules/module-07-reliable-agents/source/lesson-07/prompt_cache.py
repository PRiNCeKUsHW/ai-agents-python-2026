# prompt_cache.py: provider prompt caching (a SKETCH of the Anthropic API; needs a key to run)
import anthropic

client = anthropic.Anthropic()
# thousands of tokens that are the same in every request
LONG_RULES = open("support_handbook.md", encoding="utf-8").read()

response = client.messages.create(
    model="claude-haiku-5-5",
    max_tokens=500,
    system=[
        {"type": "text", "text": "You are a support agent."},
        {"type": "text", "text": LONG_RULES,
         "cache_control": {"type": "ephemeral"}},  # cache everything up to here
    ],
    messages=[{"role": "user", "content": "Can I return a laptop after 20 days?"}],
)
usage = response.usage
print(usage.cache_creation_input_tokens, usage.cache_read_input_tokens, usage.input_tokens)
