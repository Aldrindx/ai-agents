def reflect(answer: str, checks: list[str]) -> tuple[str, list[str]]:
    issues: list[str] = []
    improved = answer.strip()

    for check in checks:
        if check == "non_empty" and not improved:
            issues.append("Answer is empty")
        elif check == "no_bare_number" and improved.isdigit():
            issues.append("Answer lacks units or context")

    if issues:
        improved = f"{improved}\n[Needs revision: {', '.join(issues)}]"
    return improved, issues
