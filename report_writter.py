from __future__ import annotations

import csv
from pathlib import Path
from typing import Iterable

from report_parser.junit_parser import JUnitSummary, TestCaseResult


def ensure_reports_dir() -> Path:
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)
    return reports_dir


def write_csv(summary: JUnitSummary, file_path: Path | None = None) -> Path:
    reports_dir = ensure_reports_dir()
    out_path = file_path or reports_dir / "report.csv"

    with out_path.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerow(["name", "status", "duration", "classname"])
        for t in summary.tests:
            writer.writerow([t.name, t.status, t.duration, t.classname or ""])

    return out_path
