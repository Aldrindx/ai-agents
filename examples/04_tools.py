from ai_agents import Tool, ToolRegistry


def get_current_time() -> str:
    from datetime import datetime
    return datetime.now().strftime("%H:%M:%S")


tools = ToolRegistry()
tools.register(Tool(
    name="get_current_time",
    description="Return the local current time",
    function=get_current_time,
    parameters={"type": "object", "properties": {}},
))

print(tools.get("get_current_time").run())
