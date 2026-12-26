# AI Agents

A practical, runnable syllabus based on the concepts in **Agentic AI** by Andrew Ng.
The repository separates the core ideas from the implementation and includes no paid API
dependency: all examples run locally, and an optional OpenAI adapter can be added later.

## Study path

1. [Foundations and the four components](syllabus/01-foundations.md)
2. [Degrees of autonomy](syllabus/02-autonomy.md)
3. [Agent building blocks](syllabus/03-building-blocks.md)
4. [Tool use](syllabus/04-tool-use.md)
5. [Reflection](syllabus/05-reflection.md)
6. [Planning](syllabus/06-planning.md)
7. [Multi-agent workflows and communication](syllabus/07-multi-agent.md)
8. [Tracing and observability](syllabus/08-tracing.md)
9. [Error analysis](syllabus/09-error-analysis.md)
10. [Evaluation](syllabus/10-evaluation.md)
11. [Safe code execution](syllabus/11-safety.md)
12. [Model Context Protocol](syllabus/12-mcp.md)
13. [End-to-end workflow design](syllabus/13-workflow-design.md)

## Quick start

```bash
python -m pip install -e .
python examples/01_foundations.py
python examples/04_tools.py
python examples/05_reflection.py
python examples/06_planning.py
python examples/07_multi_agent.py
python examples/08_tracing.py
python -m pytest -q
```

## Architecture

```mermaid
flowchart LR
    Goal([Goal]) --> Brain[Brain / LLM]
    Brain --> Plan[Plan]
    Plan --> Action[Tool or code action]
    Action --> Observation[Observation]
    Memory[(Memory)] --> Brain
    Observation --> Brain
    Brain -->|goal complete| Result([Result])
```

## Repository layout

- `src/ai_agents/` — small reusable agent framework
- `examples/` — runnable demonstrations for each major concept
- `syllabus/` — concept explanations with diagrams and code links
- `tests/` — focused behavior and evaluation tests
- `diagrams/` — reusable SVG explanations
