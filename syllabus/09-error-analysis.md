# 9. Error Analysis

An agent run can fail in the model, the search or retrieval component, a tool, a database, or a
downstream writer. Inspect the full trace first; do not begin by changing the final prompt.

## Workflow

1. **Collect traces**: record every model call and tool call in order.
2. **Detect failures**: flag wrong answers, bad tool calls, high cost, and timeouts.
3. **Zoom into spans**: compare the inputs and outputs of each failing unit.
4. **Fix the root cause**: change the earliest broken component.
5. **Regression test**: rerun the same dataset after every change.

![Trace and span model](../diagrams/trace-span.svg)

## Example: invoice due-date extraction

| Area | Evidence | Root cause |
|---|---|---|
| PDF extraction | Raw text is wrong or incomplete | PDF parser |
| Model extraction | Text is correct but date is wrong | Prompt or model |
| Tool | Database update receives the wrong field | Tool contract |
| Business rule | Valid extraction produces wrong result | Application logic |

Improve non-LLM components by tuning parameters or replacing the component. Improve LLM
components with better instructions, examples, model selection, step decomposition, or fine-tuning.
