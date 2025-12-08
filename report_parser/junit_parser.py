from __future__ import annotations

import xml.etree.ElementTree as ET
from dataclasses import dataclass
from typing import List, Literal

Status = Literal["passed", "failed", "skipped"]

@dataclass
class TestCaseResult:
  name: str
  classname: str | None
  duration: float
  status: Status

@dataclass
class JUnitSummary:
  total: int
  passed: int
  failed: int
  skipped: int
  tests: List[TestCaseResult]

def parse_junit_report(file_path: str) -> JUnitSummary:
  """Parse a JUnit XML file and return a summary of test results."""
  tree = ET.parse(file_path)
  root = tree.getroot()

  tests: List[TestCaseResult] = []

  # Playwright can wrap testcases in <testsuite> or <testsuites>
  # We don't care about the hierarchy, just iterate over all <testcase> elements
  for testcase in root.iter("testcase"):
      name = testcase.attrib.get("name", "<unknown>")
      classname = testcase.attrib.get("classname")
      duration = float(testcase.attrib.get("time", "0") or 0)

      status: Status = "passed"
      if testcase.find("failure") is not None:
          status = "failed"
      elif testcase.find("skipped") is not None:
          status = "skipped"

      tests.append(
         TestCaseResult(
            name=name,
            classname=classname,
            duration=duration,
            status=status
      ))

  total = len(tests)
  passed = sum(1 for test in tests if test.status == "passed")
  failed = sum(1 for test in tests if test.status == "failed")
  skipped = sum(1 for test in tests if test.status == "skipped")

  return JUnitSummary(
    total=total,
    passed=passed,
    failed=failed,
    skipped=skipped,
    tests=tests
  )