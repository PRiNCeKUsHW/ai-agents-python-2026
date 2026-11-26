# cache_demo.py: the same question twice should cost once (the "model" is a FAKE with a delay)
import hashlib
import json
import time

calls = 0


def fake_model(model: str, prompt: str, temperature: float) -> str:
    global calls
    calls += 1
    time.sleep(0.3)  # the slow, paid part
    return f"answer to {prompt!r}"


cache: dict[str, tuple[float, str]] = {}
TTL = 600  # seconds an answer stays fresh


def cached_call(model: str, prompt: str, temperature: float = 0.0) -> str:
    key = hashlib.sha256(json.dumps([model, prompt, temperature]).encode()).hexdigest()[:12]
    hit = cache.get(key)
    if hit and time.time() - hit[0] < TTL:
        return "(cache) " + hit[1]
    answer = fake_model(model, prompt, temperature)
    cache[key] = (time.time(), answer)
    return answer


for prompt in ["What is a 429?", "What is a 429?", "what is a 429?", "What is a 429?"]:
    start = time.perf_counter()
    answer = cached_call("small", prompt)
    print(f"{time.perf_counter() - start:4.2f}s  {answer}")
print(f"{calls} paid calls for 4 questions")
