from ai_agents import Tool, ToolRegistry


def test_tool_registry_runs_registered_function():
    registry = ToolRegistry()
    registry.register(Tool(
        "add",
        "Add two numbers",
        lambda a, b: a + b,
        {"type": "object"},
    ))
    assert registry.get("add").run(a=2, b=3) == 5


def test_unknown_tool_raises_key_error():
    registry = ToolRegistry()
    try:
        registry.get("missing")
        assert False, "Expected KeyError"
    except KeyError:
        pass
