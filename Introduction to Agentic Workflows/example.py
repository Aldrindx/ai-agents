"""A local, deterministic example of a research-writing agent workflow."""

from dataclasses import dataclass


@dataclass(frozen=True)
class SearchResult:
    title: str
    quality: int
    excerpt: str


MOCK_RESULTS = [
    SearchResult(
        "Black holes: an introductory overview",
        5,
        "Black holes are regions where gravity is so strong that light cannot escape.",
    ),
    SearchResult(
        "How astronomers observe black holes",
        4,
        "Astronomers infer black holes from their effects on nearby matter and light.",
    ),
    SearchResult(
        "Unverified claims about space",
        1,
        "An unsupported claim with no scientific references.",
    ),
]


def run_workflow(topic: str) -> str:
    print(f"Goal: write an outline about {topic}")

    queries = [f"{topic}: definition", f"{topic}: how astronomers observe it"]
    print(f"1. Brain creates search queries: {queries}")

    results = list(MOCK_RESULTS)
    print(f"2. Web-search tool returns {len(results)} local mock results")

    selected = sorted(results, key=lambda item: item.quality, reverse=True)[:2]
    print(f"3. Brain selects the best {len(selected)} mock sources")

    fetched = [item.excerpt for item in selected]
    print("4. Web-fetch tool returns the selected excerpts")

    outline = [
        f"1. Explain what {topic} are.",
        f"2. Describe how astronomers observe {topic}.",
        "3. Summarize why continued observation matters.",
    ]
    print("5. Brain drafts an outline from the retrieved excerpts")
    print(f"   Evidence used: {' '.join(fetched)}")
    return "\n".join(outline)


if __name__ == "__main__":
    print("\nDraft outline")
    print(run_workflow("black holes"))
