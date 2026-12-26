from ai_agents.reflector import reflect


def test_reflection_rewrites_bare_number():
    answer, issues = reflect("81445", ["no_bare_number"])
    assert "Needs revision" in answer
    assert issues == ["Answer lacks units or context"]
