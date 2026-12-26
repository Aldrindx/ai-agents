from ai_agents.evaluator import evaluate_answer


def test_evaluator_matches_expected_terms():
    result = evaluate_answer("The Airflow sneaker costs $120", ("Airflow", "$120"))
    assert result["passed"]
    assert result["score"] == 1.0
