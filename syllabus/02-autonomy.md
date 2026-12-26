# 2. Degrees of Autonomy

Autonomy is a spectrum. A fixed workflow always executes the same steps. A more autonomous
agent decides which steps, tools, and retries are needed.

![Autonomy spectrum](../diagrams/autonomy-spectrum.svg)

```mermaid
flowchart LR
    A[Fixed workflow] -->|more adaptive| B[Tool-choosing workflow]
    B -->|more adaptive| C[LLM-controlled workflow]
```

Use fixed workflows for predictable tasks. Use agents for open-ended tasks where the next step
cannot be fully specified in advance.
