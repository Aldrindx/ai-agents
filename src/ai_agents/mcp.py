from dataclasses import dataclass
from typing import Callable, Any


@dataclass(frozen=True)
class MCPTool:
    name: str
    description: str
    function: Callable[..., Any]


class MCPServer:
    """Small protocol demonstration. It is not a network MCP server."""

    def __init__(self) -> None:
        self._tools: dict[str, MCPTool] = {}

    def register_tool(
        self,
        name: str,
        description: str,
        function: Callable[..., Any],
    ) -> None:
        self._tools[name] = MCPTool(name, description, function)

    def request(self, method: str, params: dict[str, Any]) -> dict[str, Any]:
        if method == "tools/list":
            return {
                "tools": [
                    {"name": tool.name, "description": tool.description}
                    for tool in self._tools.values()
                ]
            }

        if method == "tools/call":
            name = params.get("name")
            tool = self._tools.get(name)
            if tool is None:
                return {"error": f"Unknown tool: {name}"}
            try:
                result = tool.function(**params.get("arguments", {}))
                return {"content": [{"type": "text", "text": str(result)}]}
            except Exception as exc:
                return {"error": str(exc)}

        return {"error": f"Unknown method: {method}"}
