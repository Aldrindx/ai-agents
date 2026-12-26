from ai_agents.evaluator import evaluate_answer


cases = [
    ("The Airflow sneaker costs $120", ("airflow", "$120")),
    ("No matching product", ("airflow", "$120")),
]

for answer, expected in cases:
    print(evaluate_answer(answer, expected))
