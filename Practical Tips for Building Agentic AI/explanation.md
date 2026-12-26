# Practical Tips for Building Agentic AI

Build the simplest workflow that can meet the goal, then improve it using evidence from evaluation.
Do not assume the model is the cause of every failure: search, retrieval, parsing, tools, and
application code can fail independently.

## Practical loop

1. Save representative input/output cases in an evaluation set.
2. Capture each model call and tool call as a span in an end-to-end trace.
3. Find failures with objective checks or a clearly defined rubric.
4. Inspect the earliest incorrect span and identify the component responsible.
5. Tune or replace that component, then rerun the full evaluation set.

## Traces and spans

A **trace** is the complete ordered record of an agent run. A **span** is one unit of work, such as
a model request or a tool call. Inputs, outputs, errors, duration, token usage, and cost make traces
useful for diagnosing failures.

## Objective and subjective checks

Use code-based evaluation when there is a known answer: exact values, SQL results, unit tests, or
valid structured output. For open-ended work, use a rubric with specific criteria and scores rather
than asking a judge whether the result is simply "good."

## Safe execution

Never run untrusted generated code directly on a developer machine. Use a restricted sandbox with
limited files and network access, resource limits, and a timeout. Do not pass secrets into it.

## Model Context Protocol

The Model Context Protocol (MCP) provides a standard way for an application to connect a model to
tools and data sources. A consistent interface makes it easier to reuse integrations across
applications. Treat connected tools as capabilities with explicit permissions; do not grant more
access than the task needs.

## Example

The runnable example records a mock research trace and checks whether selected sources meet a
minimum quality threshold. It finds a weak result, diagnoses retrieval as the problem, improves
the selection step, and reruns the evaluation before changing the final answer.

Run:

```bash
python "Practical Tips for Building Agentic AI/example.py"
```
