# Module 5: Patterns for Highly Autonomous Agents

Highly autonomous agents make more decisions at run time. Two patterns make that behavior easier
to understand and control: **planning** and **multi-agent collaboration**.

## Planning

A planning agent receives a goal, breaks it into steps, chooses tools, observes results, and replans
when necessary. The action format can be structured data or code; code supports loops and conditions
but must execute in a safe sandbox.

## Multi-agent collaboration

- **Hierarchy**: a manager delegates to specialists and collects their results.
- **All-to-all**: peers communicate directly; collaboration can be fast but harder to coordinate.
- **Pipeline**: each specialist hands its output to the next role.

![Planning loop and communication patterns](diagram.svg)

## Example from this topic

The program uses a local flight-search fixture to plan a Delhi-to-Tokyo trip and select the
lowest-priced option. It then demonstrates a pipeline for a small software task: a planner
delegates design, coding, testing, and documentation to specialist roles. No flight is booked and
no software is generated dynamically.

Run:

```bash
python "Module 5 - Patterns for Highly Autonomous Agents/example.py"
```
