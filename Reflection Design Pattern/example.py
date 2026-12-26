"""A checklist-based version of the email reflection example."""


def review_and_revise(draft: str) -> tuple[str, list[str]]:
    issues: list[str] = []
    revised = draft

    if "next month" in revised:
        issues.append("Replace the ambiguous date with dates confirmed by the sender.")
        revised = revised.replace("next month", "[specific dates]")
    if "fre for dinner" in revised:
        issues.append("Correct the typo 'fre'.")
        revised = revised.replace("fre for dinner", "free for dinner")
    if not revised.rstrip().endswith("Aldrin"):
        issues.append("Add the sender's name.")
        revised = revised.rstrip() + "\n\nAldrin"

    return revised, issues


if __name__ == "__main__":
    first_draft = (
        "Hey Tommy,\n\n"
        "I'll be in New York next month. Let me know if you'll be fre for dinner one night."
    )
    print("Draft 1:\n" + first_draft)

    improved, feedback = review_and_revise(first_draft)
    print("\nReview feedback:")
    for item in feedback:
        print(f"- {item}")
    print("\nRevised draft:\n" + improved)
