# retry_demo.py: retry only what can succeed, with backoff, jitter and a limit
import asyncio
import random

RETRYABLE = {429, 500, 502, 503, 504}
rng = random.Random(3)
script = [503, 429, 200]  # a FAKE provider: fails twice, then answers


async def call_api() -> str:
    status = script.pop(0)
    if status != 200:
        raise ConnectionError(status)
    return "answer"


async def with_retry(attempts: int = 4, base: float = 0.05, cap: float = 1.0) -> str:
    for attempt in range(attempts):
        try:
            return await asyncio.wait_for(call_api(), timeout=2.0)  # never wait forever
        except ConnectionError as err:
            status = err.args[0]
            if status not in RETRYABLE or attempt == attempts - 1:
                raise
            wait = rng.uniform(0, min(cap, base * 2 ** attempt))
            print(f"try {attempt + 1}: {status}, wait {wait:.3f} s")
            await asyncio.sleep(wait)
    raise AssertionError("unreachable")


print(asyncio.run(with_retry()))
script[:] = [400]
try:
    asyncio.run(with_retry())
except ConnectionError as err:
    print(f"{err.args[0]}: not retryable, 1 try")
