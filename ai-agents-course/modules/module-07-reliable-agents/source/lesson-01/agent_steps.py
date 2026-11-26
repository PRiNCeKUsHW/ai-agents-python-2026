# agent_steps.py: one agent task = many calls, so small failure rates add up
for per_call_success in (0.99, 0.95, 0.90):
    for steps in (1, 5, 10, 20):
        task_success = per_call_success ** steps
        print(f"{per_call_success:.0%} per call x {steps:>2} steps = {task_success:6.1%}")
    print()
