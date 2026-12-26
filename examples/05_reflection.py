from ai_agents.reflector import reflect
from ai_agents.evaluator import evaluate_answer


draft = "81445"
reflected, issues = reflect(draft, ["non_empty", "no_bare_number"])
evaluation = evaluate_answer(reflected, ("81445",))

print("Draft:", draft)
print("Issues:", issues)
print("Reflected:", reflected)
print("Evaluation:", evaluation)
