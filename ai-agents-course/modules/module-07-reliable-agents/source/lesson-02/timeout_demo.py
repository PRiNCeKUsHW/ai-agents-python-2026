# timeout_demo.py: a call that hangs must not hang your agent
import asyncio
import time


async def slow_model_call() -> str:
    await asyncio.sleep(3)  # stands in for a provider that stopped answering
    return "finally"


async def main() -> None:
    start = time.perf_counter()
    try:
        await asyncio.wait_for(slow_model_call(), timeout=0.5)
    except TimeoutError:
        print(f"gave up after {time.perf_counter() - start:.1f} s instead of waiting 3 s")


asyncio.run(main())
