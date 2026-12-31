from __future__ import annotations

import json
from pathlib import Path
from typing import Any
from report_parser.junit_parser import JUnitSummary

def ensure_report_dir() -> Path:
    reports_dir = Path("reports")
    reports_dir.mkdir(exist_ok=True)
    return reports_dir

def summary_to_dict(summary: JUnitSummary, top_slowest: int = 5) -> dict[str, Any]:
    success_rate = (summary.passed / summary.total * 100.0) if summary.total else 0.0

    slowest = sorted(summary.tests, key=lambda t: t.duration, reverse=True)[:top_slowest]

    return {
        "summary": {
            "total": summary.total,
            "passed": summary.passed,
            "failed": summary.failed,
            "skipped": summary.skipped,
            "successRate": round(success_rate, 2),
        },
        "slowestTests": [
            {
                "name": t.name,
                "duration": t.duration,
                "status": t.status,
                "classname": t.classname,
            }
            for t in slowest
        ],
        "tests": [
            {
                "name": t.name,
                "duration": t.duration,
                "status": t.status,
                "classname": t.classname,
            }
            for t in summary.tests
        ],
    }

def write_json(summary: JUnitSummary, file_path: Path | None = None) -> Path:
    reports_dir = ensure_report_dir()
    out_path = file_path or reports_dir / "summary.json"

    payload = summary_to_dict(summary)

    with out_path.open("w", encoding="utf-8") as f:
        json.dump(payload, f, ensure_ascii=False, indent=2)

    return out_path
