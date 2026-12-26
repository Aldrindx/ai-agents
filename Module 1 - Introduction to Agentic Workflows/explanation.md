# Module 1: Introduction to Agentic Workflows

## What is an agentic workflow?

An agentic workflow uses a language model to carry out multiple steps toward a goal. It can choose
tools, inspect their results, and decide what to do next. A simple chatbot mainly returns an answer;
an agent can act, observe what happened, and adapt.

## Four building blocks

- **Goal**: the outcome the system should achieve.
- **Brain**: the language model that reasons about the task.
- **Memory**: useful context from the current or previous steps.
- **Tools**: functions, APIs, search, or code that let the system act.

## Autonomy is a spectrum

A fixed workflow has developer-defined steps and predictable behavior. In a more autonomous
workflow, the model chooses which tool to call, whether the result is sufficient, and whether to
retry or change approach. More autonomy adds flexibility, but can reduce predictability.

![A fixed sequence compared with an adaptive agent loop](diagram.svg)

## Example from this topic

The Python example models an essay-outline task. It uses local mock search results to demonstrate
the workflow sequence: formulate queries, search, choose sources, fetch content, and write a
draft. The mock results are explicitly labeled; no network request or real research is performed.

Run:

```bash
python "Module 1 - Introduction to Agentic Workflows/example.py"
```
