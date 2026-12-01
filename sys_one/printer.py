"""Console output for analyses and performance numbers."""

import json

from .analysis import Analysis


def print_analysis(name: str, analysis: Analysis) -> None:
    print(f"\n--- {name} ---")
    print(json.dumps(analysis.result, indent=2))
    print(
        f"[performance] {analysis.elapsed_seconds:.2f}s, "
        f"{analysis.input_tokens} input tokens, "
        f"{analysis.tokens_per_second:.0f} tokens/s"
    )


def print_summary(analyses: list[Analysis], total_seconds: float) -> None:
    total_tokens = sum(a.input_tokens for a in analyses)
    average_seconds = total_seconds / len(analyses)
    print(
        f"\n[performance] total: {len(analyses)} reports in {total_seconds:.2f}s "
        f"(avg {average_seconds:.2f}s each), {total_tokens} input tokens"
    )


def print_table(analyses: dict[str, Analysis]) -> None:
    rows = [
        (
            name,
            f"{answers['owner']['choice']} ({answers['owner']['confidence']:.4f})",
            f"{answers['notify_now']['noul']:.6f}",
            f"{answers['severity']['score']:.2f}",
        )
        for name, analysis in analyses.items()
        for answers in [analysis.result["answers"]]
    ]
    headers = ("Report", "Owner (confidence)", "Notify now", "Severity (0-3)")
    widths = [max(len(row[i]) for row in [headers, *rows]) for i in range(len(headers))]

    def format_row(cells: tuple) -> str:
        return "| " + " | ".join(cell.ljust(w) for cell, w in zip(cells, widths)) + " |"

    print("\nSummary")
    print(format_row(headers))
    print("|-" + "-|-".join("-" * w for w in widths) + "-|")
    for row in rows:
        print(format_row(row))
