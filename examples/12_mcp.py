from ai_agents.mcp import MCPServer


server = MCPServer()
server.register_tool(
    "get_current_time",
    "Return the local current time",
    lambda: "14:49:10",
)

print(server.request("tools/list", {}))
print(server.request("tools/call", {
    "name": "get_current_time",
    "arguments": {},
}))
