from ai_agents.planner import create_plan


plan = create_plan(
    "Find round sunglasses under $100",
    ["get_item_descriptions", "check_inventory"],
)

for index, step in enumerate(plan, 1):
    print(f"{index}. {step.action}: {step.inputs}")
