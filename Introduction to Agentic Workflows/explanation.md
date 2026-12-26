# Introduction to Agentic Workflows

## Agentic workflows

An agentic workflow uses a language model to carry out multiple steps toward a goal. Instead of
only returning an answer, an agent can choose an action, inspect the result, and decide whether to
continue, change course, or stop.

## Core components

- **Goal**: the outcome the system should achieve.
- **Model**: interprets the request and selects the next step.
- **Tools**: functions or services that let the workflow act on the outside world.
- **Memory and context**: information retained or supplied to guide later steps.

## Workflow and autonomy

A fixed workflow uses developer-defined steps. An agentic workflow gives the model more control
over which action to take and what to do with its result. Autonomy is a design choice: use only as
much model-directed decision-making as the task needs, since additional flexibility also makes
behavior less predictable.

## Example

The example follows a research-writing workflow: form search queries, retrieve candidate results,
select sources, fetch their content, and draft an outline. The search results are local fixtures so
the example runs without network access; they are not real research.

Run:

```bash
python "Introduction to Agentic Workflows/example.py"
```
