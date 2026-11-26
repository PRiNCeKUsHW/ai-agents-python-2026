# routing_demo.py: cheap model first, large model only when needed (FAKE models with fixed answers)
PRICE = {"small": 0.0002, "large": 0.0030}  # example cost per call in USD, not real prices
HARD = ("compare", "design", "plan", "why", "step by step")


def route(task: str) -> str:
    return "large" if len(task) > 300 or any(w in task.lower() for w in HARD) else "small"


def fake_model(model: str, task: str) -> str:
    if model == "small" and "json" in task.lower():
        return "Here you go: {summary: ok"  # the small model breaks the format
    return '{"summary": "ok"}' if "json" in task.lower() else f"{model} answer"


def looks_valid(task: str, answer: str) -> bool:
    if "json" in task.lower():
        return answer.startswith("{") and answer.endswith("}")
    return bool(answer)


tasks = ["Translate 'hello' to Hindi", "Compare two database designs",
         "Return the ticket summary as JSON", "What is 12 x 12?"]
total = 0.0
for task in tasks:
    model = route(task)
    answer, cost = fake_model(model, task), PRICE[model]
    if not looks_valid(task, answer) and model == "small":
        print(f"  check failed on small -> escalate: {task}")
        answer, cost = fake_model("large", task), cost + PRICE["large"]
        model = "small->large"
    total += cost
    print(f"{model:<13} ${cost:.4f}  {task}")
print(f"total ${total:.4f}  vs  all-large ${PRICE['large'] * len(tasks):.4f}")
