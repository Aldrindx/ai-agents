from ai_agents.planner import create_plan


def test_inventory_plan_has_search_and_answer_steps():
    plan = create_plan(
        "round sunglasses under 100",
        ["get_item_descriptions", "check_inventory"],
    )
    assert [step.action for step in plan] == [
        "get_item_descriptions",
        "check_inventory",
        "summarize_answer",
    ]
