from ai_agents.mcp import MCPServer


def test_mcp_lists_and_calls_registered_tool():
    server = MCPServer()
    server.register_tool("add", "Add numbers", lambda a, b: a + b)

    listed = server.request("tools/list", {})
    assert listed["tools"][0]["name"] == "add"

    called = server.request("tools/call", {
        "name": "add",
        "arguments": {"a": 2, "b": 3},
    })
    assert called["content"][0]["text"] == "5"


def test_mcp_returns_unknown_tool_error():
    server = MCPServer()
    result = server.request("tools/call", {"name": "missing", "arguments": {}})
    assert "Unknown tool" in result["error"]
