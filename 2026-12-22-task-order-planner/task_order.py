import sys

# each task lists the tasks that have to be done before it
TASKS = {
    "eat dinner": ["cook pasta", "set table"],
    "cook pasta": ["boil water", "buy groceries"],
    "boil water": [],
    "set table": ["wash dishes"],
    "wash dishes": [],
    "buy groceries": ["write list"],
    "write list": [],
}


def load_tasks(path):
    tasks = {}
    with open(path) as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            name, _, needs = line.partition(":")
            needs = [n.strip() for n in needs.split(",") if n.strip()]
            tasks.setdefault(name.strip(), []).extend(needs)
            # a task that is only mentioned as a requirement still counts
            for n in needs:
                tasks.setdefault(n, [])
    return tasks


def plan(tasks):
    """Return (order, stuck). stuck is not empty if tasks wait on each other."""
    order = []
    done = set()
    left = list(tasks)
    while left:
        ready = [t for t in left if all(n in done for n in tasks[t])]
        if not ready:
            break
        order.extend(ready)
        done.update(ready)
        left = [t for t in left if t not in done]
    return order, left


def main():
    if len(sys.argv) > 1:
        try:
            tasks = load_tasks(sys.argv[1])
        except OSError as e:
            sys.exit(f"Could not read file: {e}")
    else:
        tasks = TASKS

    order, stuck = plan(tasks)
    for i, task in enumerate(order, 1):
        needs = tasks[task]
        note = f"  (after {', '.join(needs)})" if needs else ""
        print(f"{i}. {task}{note}")

    if stuck:
        print("\nThese can't be finished because of a loop:")
        for task in stuck:
            print(f"- {task}")
        sys.exit(1)


if __name__ == "__main__":
    main()
