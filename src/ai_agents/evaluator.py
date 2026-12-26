def evaluate_answer(answer: str, expected_terms: tuple[str, ...]) -> dict:
    normalized = answer.lower()
    matched = [term for term in expected_terms if term.lower() in normalized]
    missing = [term for term in expected_terms if term.lower() not in normalized]
    return {
        "passed": len(matched) == len(expected_terms),
        "matched": matched,
        "missing": missing,
        "score": len(matched) / len(expected_terms) if expected_terms else 1.0,
    }
