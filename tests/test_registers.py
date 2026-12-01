"""The ICS lists only violations that are OPEN (V-ENG-008-04, V-ENG-005-02).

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


if __name__ == "__main__":
    unittest.main()
