"""Local examples of a planning agent and a multi-agent pipeline."""


def flight_search(origin: str, destination: str) -> list[dict]:
    """Return mock flight options for illustrating a tool-driven plan."""
    if origin != "DEL" or destination != "TYO":
        raise ValueError("the local example supports only DEL to TYO")
    return [
        {"flight": "AI-101", "price": 42000},
        {"flight": "JL-220", "price": 38500},
        {"flight": "NH-310", "price": 51000},
    ]


def plan_trip() -> dict:
    print("Goal: find the cheapest flight from Delhi to Tokyo")
    print("Plan: 1) search flights  2) compare prices  3) report the minimum")
    flights = flight_search("DEL", "TYO")
    if not flights:
        raise RuntimeError("flight search returned no options")
    print(f"Observation: {len(flights)} mock flight options returned")
    cheapest = min(flights, key=lambda item: item["price"])
    return cheapest


def build_software_pipeline() -> list[str]:
    """Illustrate the planner/design/code/test/docs role sequence."""
    task = "Develop a small Gomoku game"
    roles = [
        ("Planner", f"Break down: {task}"),
        ("Designer", "Specify the board and user interaction"),
        ("Coder", "Implement the game rules and interface"),
        ("Tester", "Check win conditions and invalid moves"),
        ("Writer", "Document setup and how to play"),
    ]

    print("\nMulti-agent pipeline:")
    handoff = task
    for role, action in roles:
        print(f"- {role} receives [{handoff}]")
        handoff = action
        print(f"  {role}: {action}")
    return [role for role, _ in roles]


if __name__ == "__main__":
    result = plan_trip()
    print(f"Selected option: {result['flight']} at Rs {result['price']:,}")
    build_software_pipeline()
