"""Inspect a research trace, detect a weak retrieval result, and evaluate output."""

from dataclasses import dataclass
from time import perf_counter


@dataclass
class Span:
    name: str
    input_summary: str
    output_summary: str
    duration_ms: float


@dataclass(frozen=True)
class Source:
    title: str
    quality: int


def main() -> None:
    trace: list[Span] = []

    started = perf_counter()
    query = "recent black hole observations"
    trace.append(Span("model: make query", "essay request", query, (perf_counter() - started) * 1000))

    started = perf_counter()
    candidates = [
        Source("Telescope observations of a black hole", 5),
        Source("Unverified viral space story", 1),
        Source("Astronomy journal overview", 4),
    ]
    trace.append(Span("tool: search", query, f"{len(candidates)} candidate results", (perf_counter() - started) * 1000))

    started = perf_counter()
    selected = candidates[:2]
    trace.append(Span(
        "model: select sources",
        "candidate titles and quality labels",
        ", ".join(result.title for result in selected),
        (perf_counter() - started) * 1000,
    ))

    print("Trace spans:")
    for span in trace:
        print(f"- {span.name} ({span.duration_ms:.3f} ms)")
        print(f"  input:  {span.input_summary}")
        print(f"  output: {span.output_summary}")

    def evaluate(results: list[Source]) -> bool:
        low_quality = [result for result in results if result.quality < 3]
        passed = len(results) == 2 and not low_quality
        print(f"- selected source count: {len(results)} (expected: 2)")
        print(f"- low-quality selected sources: {len(low_quality)} (expected: 0)")
        print(f"- result: {'PASS' if passed else 'FAIL'}")
        return passed

    print("\nInitial objective evaluation:")
    passed = evaluate(selected)
    if not passed:
        print("\nRoot cause: search ranking let a weak source reach selection.")
        print("Fix: rank candidates by source quality before selecting.")
        selected = sorted(candidates, key=lambda result: result.quality, reverse=True)[:2]
        started = perf_counter()
        trace.append(Span(
            "model: select sources after fix",
            "candidate titles and quality labels",
            ", ".join(result.title for result in selected),
            (perf_counter() - started) * 1000,
        ))
        print("\nAfter retrieval fix:")
        evaluate(selected)

        print("\nUpdated trace:")
        for span in trace:
            print(f"- {span.name}: {span.output_summary}")


if __name__ == "__main__":
    main()
