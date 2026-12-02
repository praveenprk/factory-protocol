"""Register cross-checks: the ICS and the summary table agree with the
entries (V-ENG-008-04, V-ENG-005-02, ENG-STD-006).

Run: python3 -m unittest discover -s tests
Standard library only.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
ICS = (ROOT / "docs" / "conformance" / "factory-protocol-ICS.md").read_text(encoding="utf-8")
VIOLATIONS = (ROOT / "docs" / "VIOLATIONS.md").read_text(encoding="utf-8")

VIOLATION_ID = re.compile(r"V-ENG-\d+-\d+")


def violation_status():
    """{violation id: first word of its Status line} in docs/VIOLATIONS.md."""
    status = {}
    for section in re.split(r"(?m)^### (?=V-ENG-)", VIOLATIONS)[1:]:
        vid = VIOLATION_ID.match(section)
        entry = re.search(r"(?m)^Status\s*:\s*(\S+)", section)
        if vid is not None and entry is not None:
            status[vid.group(0)] = entry.group(1)
    return status


def ics_open_violations():
    """[(standard, violation ids named as open)] from the ICS standards table."""
    rows = []
    for line in ICS.splitlines():
        if not line.startswith("| ENG-STD-"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        rows.append((cells[0], VIOLATION_ID.findall(cells[-1])))
    return rows


def entry_fields():
    """{violation id: (severity, first word of Status)} from the entries."""
    fields = {}
    for section in re.split(r"(?m)^### (?=V-ENG-)", VIOLATIONS)[1:]:
        vid = VIOLATION_ID.match(section)
        severity = re.search(r"(?m)^Severity\s*:\s*(\S+)", section)
        status = re.search(r"(?m)^Status\s*:\s*(\S+)", section)
        if vid is not None and severity is not None and status is not None:
            fields[vid.group(0)] = (severity.group(1), status.group(1))
    return fields


def summary_rows():
    """{violation id: (severity, first word of Status)} in the summary table."""
    rows = {}
    for line in VIOLATIONS.splitlines():
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) == 5 and VIOLATION_ID.fullmatch(cells[0]):
            rows[cells[0]] = (cells[3], cells[4].split()[0])
    return rows


class ICSListsOnlyOpenViolations(unittest.TestCase):
    def test_every_violation_the_ics_names_open_is_open(self):
        status = violation_status()
        for standard, ids in ics_open_violations():
            for violation in ids:
                with self.subTest(standard=standard, violation=violation):
                    self.assertEqual(
                        status.get(violation),
                        "OPEN",
                        f"{violation} is not OPEN in docs/VIOLATIONS.md",
                    )


class SummaryAgreesWithEntries(unittest.TestCase):
    def test_every_entry_is_in_the_summary(self):
        self.assertEqual(set(entry_fields()), set(summary_rows()))

    def test_summary_severity_and_status_match_the_entries(self):
        fields = entry_fields()
        for vid, row in summary_rows().items():
            with self.subTest(violation=vid):
                self.assertEqual(fields.get(vid), row)


class ICSNamesEveryOpenViolation(unittest.TestCase):
    def test_every_open_violation_is_named_in_the_ics(self):
        named = {vid for _, ids in ics_open_violations() for vid in ids}
        for vid, status in violation_status().items():
            if status == "OPEN":
                with self.subTest(violation=vid):
                    self.assertIn(vid, named)


if __name__ == "__main__":
    unittest.main()
