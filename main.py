from __future__ import annotations
from report_writter import write_csv
from analyzer.flakiness_detector import detect_flaky_tests
from report_json_writer import write_json
from report_html_writer import write_html

import argparse
from pathlib import Path

from report_parser.junit_parser import parse_junit_report

def print_summary(summary) -> None:
    success_rate = (
        (summary.passed / summary.total) * 100.0 if summary.total else 0.0
    )

    print("=== Playwright Test Summary ===")
    print(f"Total tests:  {summary.total}")
    print(f"Passed:       {summary.passed}")
    print(f"Failed:       {summary.failed}")
    print(f"Skipped:      {summary.skipped}")
    print(f"Success Rate: {success_rate:.1f}%")
    print()

    # Top 5 slowest tests
    sorted_by_time = sorted(
        summary.tests, key=lambda t: t.duration, reverse=True
    )
    top_n = sorted_by_time[:5]

    if not top_n:
      print("No tests found.")
      return
    
    print("Top 5 Slowest Tests:")
    for t in top_n:
        print(f"{t.duration:6.3f}s  {t.status.upper():7}.{t.name}")
    print()

def main() -> None:
    parser = argparse.ArgumentParser(
        description="Parse and summarize Playwright JUnit XML test reports."
    )
    parser.add_argument(
        "report",
        type=str,
        help="Path to the JUnit XML report file.",
    )

    args = parser.parse_args()
    report_path: Path = Path(args.report)

    if not report_path.is_file():
        raise SystemExit(f"Error: File not found: {report_path}")
    
    summary = parse_junit_report(str(report_path))
    print_summary(summary)
    csv_path = write_csv(summary)
    print(f"CSV report written to: {csv_path}")
    json_path = write_json(summary)
    print(f"JSON report written to: {json_path}")
    html_path = write_html(summary)
    print(f"HTML report written to: {html_path}")
    flaky = detect_flaky_tests(summary)
    if not flaky:
        print("No flaky tests detected in this run.")
    else:
        print("\n=== Flaky tests detected ===")
        for item in flaky:
            print(f"- {item['name']} (statuses: {', '.join(item['statuses'])})")

if __name__ == "__main__":
    main()
