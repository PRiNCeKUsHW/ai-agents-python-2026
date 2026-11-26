# compare_models.py: decide with YOUR test cases, not with a leaderboard (fake results, fixed)
cases = ["refund policy", "summarize ticket", "extract dates", "SQL question", "tone rewrite",
         "math word problem", "JSON output", "long contract"]
passed = {  # which cases each model got right in our (fake) test run
    "small": {"refund policy", "summarize ticket", "extract dates", "tone rewrite", "JSON output"},
    "large": set(cases) - {"long contract"},
}
cost_per_call = {"small": 0.0002, "large": 0.0030}  # example prices

print(f"{'model':<6} {'quality':>8} {'cost/1k calls':>14}")
for model in ("small", "large"):
    quality = len(passed[model]) / len(cases)
    print(f"{model:<6} {quality:>8.0%} {'$' + format(cost_per_call[model] * 1000, '.2f'):>14}")
print("small fails on:", ", ".join(c for c in cases if c not in passed["small"]))
