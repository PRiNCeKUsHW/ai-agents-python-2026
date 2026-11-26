# naive_vs_backoff.py: how long each strategy waits before retries 1..6 (seeded, so repeatable)
import random

rng = random.Random(7)
BASE, CAP = 0.5, 8.0


def exponential(attempt: int) -> float:
    return min(CAP, BASE * 2 ** attempt)


def full_jitter(attempt: int) -> float:
    return rng.uniform(0, exponential(attempt))


print("retry  immediate  fixed 1s  exponential  exp + jitter")
for attempt in range(6):
    print(f"{attempt + 1:>5}  {0:>9.2f}  {1:>8.2f}  {exponential(attempt):>11.2f}"
          f"  {full_jitter(attempt):>12.2f}")
