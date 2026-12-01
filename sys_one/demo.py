"""Orchestrates the demo: analyze every report and print the results."""

import time

from .client import analyze
from .printer import print_analysis, print_summary, print_table
from .reports import REPORTS


def run() -> None:
    start = time.perf_counter()
    analyses = {}
    for name, report in REPORTS.items():
        analyses[name] = analyze(report)
        print_analysis(name, analyses[name])
    print_summary(list(analyses.values()), total_seconds=time.perf_counter() - start)
    print_table(analyses)
