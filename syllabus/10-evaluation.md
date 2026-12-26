# 10. Evaluation

Evaluation answers the question: "Did the agent improve on a representative set of tasks?"
Create the dataset before tuning, keep an unchanged holdout set, and compare systems under the
same rubric.

![Evaluation methods](../diagrams/evaluation.svg)

## Objective evaluation

Use code-based checks when the correct output is exact or machine-checkable:

- exact SQL query results
- unit test pass/fail
- valid JSON
- exact answer matching
- response time and word count

Objective evaluations should use a ground-truth answer and run automatically.

## Subjective evaluation

Use a judge model or human reviewer for open-ended outputs. Give the judge an explicit rubric:

| Criterion | 0 points | 1 point |
|---|---|---|
| Correctness | Contains a major error | Correct for the requested task |
| Completeness | Misses required elements | Covers required elements |
| Labels | Missing or incorrect | Clear and accurate |
| Readability | Hard to understand | Clear and usable |

Rubrics make judging consistent. A "good" label is ambiguous unless it is translated into
observable criteria.

## Return on investment

Prompt engineering provides quick gains, but reflection with external feedback and stronger tools
can improve later performance. Select improvements using measured gains from a fixed dataset,
not anecdotes.

Run `python examples/09_evaluation.py`.
