# 9. Error Analysis and Evaluation

Use objective evaluation for answers with a known correct result. Use a rubric with a judge LLM
for subjective outputs such as charts or summaries.

```mermaid
flowchart LR
    Dataset --> Agent
    Agent --> Outputs
    Outputs --> Objective[Exact or code-based check]
    Outputs --> Subjective[Rubric-based judge]
```

Improvements should target the smallest broken component:

- Tune or replace a web search, retrieval, or ML component.
- Improve prompts, add examples, or split the step.
- Try another model and compare on the same dataset.
- Fine-tune only when enough quality internal data exists.

Run `python examples/09_evaluation.py`.
