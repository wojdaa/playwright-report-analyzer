from __future__ import annotations

from collections import defaultdict
from typing import Dict, List

from report_parser.junit_parser import JUnitSummary, TestCaseResult


def detect_flaky_tests(summary: JUnitSummary) -> List[Dict]:
    """Return tests that appear multiple times with different statuses."""
    by_name: Dict[str, List[TestCaseResult]] = defaultdict(list)

    for t in summary.tests:
        by_name[t.name].append(t)

    flaky = []

    for name, results in by_name.items():
        if len(results) <= 1:
            continue

        statuses = {r.status for r in results}
        if len(statuses) > 1:
            flaky.append({
                "name": name,
                "statuses": list(statuses),
                "runs": [
                    {
                        "status": r.status,
                        "duration": r.duration,
                        "classname": r.classname,
                    }
                    for r in results
                ],
            })

    return flaky
