# Reflection Design Pattern

Reflection lets a model review an initial output and revise it. A basic loop is **draft → critique
→ revise**. The critique may be self-review, but external feedback—such as a test result, validator,
or tool output—is usually more concrete.

Reflection is most useful when the task has checkable quality criteria. It does not guarantee
correctness: a model can miss its own mistake, so use objective checks where possible.

## Example

The example follows the email revision scenario: the first draft has an imprecise date, a typo, and
no signature. A review checklist identifies those problems and marks the date for clarification
instead of inventing travel dates. The program demonstrates a deterministic checklist, not an LLM
writing or judging text.

Run:

```bash
python "Reflection Design Pattern/example.py"
```
