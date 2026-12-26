# 12. Model Context Protocol

The Model Context Protocol (MCP) standardizes how applications expose tools and resources to AI
clients. MCP separates the application, the MCP server, and the shared tool protocol.

![MCP architecture](../diagrams/mcp.svg)

| Concept | Function |
|---|---|
| MCP host | Runs the AI application or agent |
| MCP client | Sends protocol requests |
| MCP server | Exposes tools and resources |
| Tool | A typed operation the model can request |
| Resource | Readable application context or data |

## MCP versus a direct tool

One tool can be implemented once in Python and called directly. MCP is useful when many applications
need a standardized connection to many tools.

With direct tools:

- Each application integrates each tool separately.
- Discovery and schemas are application-specific.
- Integration cost grows approximately as applications × tools.

With MCP:

- Servers describe tools in a standard form.
- Compatible clients discover and call tools at runtime.
- Applications and tools share a protocol instead of custom glue.

## Minimal local example

```python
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
```

Run `python examples/12_mcp.py`.
