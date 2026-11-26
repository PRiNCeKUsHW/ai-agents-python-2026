# semaphore_demo.py: 10 model calls, but never more than 3 running at the same time
import asyncio
import time

running = peak = 0


async def call_model(i: int, limit: asyncio.Semaphore) -> str:
    global running, peak
    async with limit:  # wait here until one of the 3 slots is free
        running += 1
        peak = max(peak, running)
        await asyncio.sleep(0.2)  # the (fake) network call
        running -= 1
        return f"reply {i}"


async def main() -> None:
    limit = asyncio.Semaphore(3)
    start = time.perf_counter()
    replies = await asyncio.gather(*(call_model(i, limit) for i in range(1, 11)))
    print(len(replies), "replies, first:", replies[0], "last:", replies[-1])
    print(f"at most {peak} calls at once, took {time.perf_counter() - start:.1f} s")


asyncio.run(main())
