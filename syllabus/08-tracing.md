# 8. Tracing and Observability

A trace is the complete ordered log of a run. A span is one LLM call or tool call inside the trace.
Record inputs, outputs, errors, latency, tokens, and cost.

![Trace and span model](../diagrams/trace-span.svg)

```mermaid
gantt
    title Trace
    dateFormat X
    axisFormat %s
    LLM search    :0, 2
    Web search    :2, 4
    LLM select    :4, 6
    Web fetch     :6, 8
```

Error analysis should inspect the failing span, find the root cause, and fix the earliest broken
component rather than editing the final symptom.
