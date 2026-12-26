# 4. Tool Use

A tool is code the model can request. The model receives a name, description, parameter schema,
and decides when to call it.

![Tool use sequence](../diagrams/tool-use.svg)

```python
Tool(
    name="get_current_time",
    description="Return the local current time",
    function=get_current_time,
    parameters={"type": "object", "properties": {}},
)
```

Run `python examples/04_tools.py`. Production implementations should validate arguments,
authorize access, handle failures, and log every call.
