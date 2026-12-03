"""Public-facing text names no private factory paths (DECISION-008, Q-004 A).

Run: python3 -m unittest discover -s tests
Standard library only.
"""

import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent

# Q-004 A: public-facing text says "the factory source" instead of naming
# private paths. The registers under docs/ record history and keep their
# mentions (Q-004 A), so they are not checked here. AGENTS.md keeps the
# contextos source list for agents with access (Q-004 A) and is not checked here.
FILES = [
    "README.md",
    "CONTRIBUTING.md",
    "SECURITY.md",
    ".github/ISSUE_TEMPLATE/correction.yml",
    ".github/ISSUE_TEMPLATE/page_problem.yml",
    ".github/pull_request_template.md",
]

# "factory/" as a path (README's old `factory/supervisor.sh`). Word-start so
# "factory-protocol" never matches.
PATH_MENTION = re.compile(r"\b(?:contextos|factory)/[a-z]", re.IGNORECASE)


class PublicTextHasNoPrivatePaths(unittest.TestCase):
    def test_public_text_names_no_private_path(self):
        for name in FILES:
            text = (ROOT / name).read_text(encoding="utf-8")
            with self.subTest(file=name):
                self.assertIsNone(PATH_MENTION.search(text), name)


if __name__ == "__main__":
    unittest.main()
