"""Consistency and lint tests for PRATIPAKSHA agent specs, docs, and fixtures."""

import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
AGENT_PATH = ROOT / "agents" / "pratipaksha.md"
README_PATH = ROOT / "README.md"
FIXTURES_DIR = Path(__file__).resolve().parent / "fixtures"


class PratipakshaConsistencyTests(unittest.TestCase):
    """Verify internal consistency, safety guards, legal accuracy, and fixtures."""

    @classmethod
    def setUpClass(cls) -> None:
        cls.agent_text = AGENT_PATH.read_text(encoding="utf-8")
        cls.readme_text = README_PATH.read_text(encoding="utf-8")

    def test_frontmatter_present(self) -> None:
        self.assertTrue(self.agent_text.startswith("---\n"))
        parts = self.agent_text.split("---\n", 2)
        self.assertGreaterEqual(len(parts), 3)
        frontmatter = parts[1]
        self.assertIn("name: pratipaksha", frontmatter)
        self.assertIn("allowed-tools:", frontmatter)

    def test_all_fourteen_batteries_consistent(self) -> None:
        letters = [chr(code) for code in range(ord("A"), ord("N") + 1)]
        step1_match = re.search(
            r"## Step 1 — ingest the document.*?(?=## Step 2)",
            self.agent_text,
            re.DOTALL,
        )
        self.assertIsNotNone(step1_match)
        step1_text = step1_match.group(0)
        for letter in letters:
            self.assertIn(f"**({letter})**", step1_text)
            self.assertRegex(
                self.agent_text,
                rf"(?m)^### \({letter}\)\s+",
                msg=f"Missing Step 3 heading for battery ({letter})",
            )

        self.assertIn("### (0) Threshold gates", self.agent_text)
        self.assertIn("Type: <A–N>", self.agent_text)
        self.assertNotIn("Type: <A–F>", self.agent_text)

    def test_report_path_and_timestamp_consistency(self) -> None:
        self.assertIn("date '+%Y-%m-%d (%A) %H:%M %Z'", self.agent_text)
        self.assertIn("<resolved YYYY-MM-DD (Weekday) HH:MM TZ>", self.agent_text)
        self.assertIn("~/pratipaksha-reports/", self.agent_text)
        self.assertNotIn("./pratipaksha-reports/", self.agent_text)
        self.assertIn("<YYYYMMDD-HHMMSS>", self.agent_text)
        self.assertIn("pasted-draft", self.agent_text)

    def test_extraction_quoting_ocr_and_injection_guards(self) -> None:
        self.assertIn('pandoc -- "<file>" -t markdown', self.agent_text)
        self.assertIn('pdftotext -layout -- "<file>" -', self.agent_text)
        self.assertIn("pdftoppm", self.agent_text)
        self.assertIn("tesseract stdin stdout", self.agent_text)
        self.assertIn("untrusted data", self.agent_text.lower())
        self.assertIn("prompt-injection", self.agent_text.lower())
        self.assertIn("sci.gov.in", self.agent_text)
        self.assertIn("indiacode.nic.in", self.agent_text)

    def test_legal_accuracy_rules(self) -> None:
        self.assertIn("1 July 2024", self.agent_text)
        self.assertIn("s.531 BNSS", self.agent_text)

        authority_line = next(
            (line for line in self.agent_text.splitlines() if "**Authority to sue**" in line),
            "",
        )
        self.assertTrue(authority_line)
        self.assertNotIn("s.34 sanction where the statute demands it", authority_line)
        self.assertIn("s.92 CPC", authority_line)

        exec_section = re.search(
            r"### \(I\) Execution and objections.*?(?=### \(J\))",
            self.agent_text,
            re.DOTALL,
        )
        self.assertIsNotNone(exec_section)
        exec_text = exec_section.group(0)
        self.assertIn("Art. 135", exec_text)
        self.assertIn("3 years", exec_text)
        self.assertIn("Art. 136", exec_text)
        self.assertIn("12 years", exec_text)

        family_section = re.search(
            r"### \(M\) Family.*?(?=### \(N\))",
            self.agent_text,
            re.DOTALL,
        )
        self.assertIsNotNone(family_section)
        family_text = family_section.group(0)
        self.assertIn("solemnized", family_text)
        self.assertIn("wife-petitioner resides", family_text)
        self.assertIn("s.19 Hindu Marriage Act 1955", family_text)

    def test_privacy_notice_and_prerequisites(self) -> None:
        readme_lower = self.readme_text.lower()
        self.assertIn("cloud ai model", readme_lower)
        self.assertIn("pseudonymisation-gateway", self.readme_text)
        self.assertIn("not** a privacy control", readme_lower)
        for tool in ("pandoc", "pdftotext", "pdftoppm", "tesseract"):
            self.assertIn(tool, self.readme_text)

        # Ensure no unnegated false zero-egress promises appear in README or agent.
        for doc in (self.readme_text, self.agent_text):
            for line in doc.splitlines():
                low = line.lower()
                if any(neg in low for neg in ("no ", "not ", "never ", "do not ")):
                    continue
                self.assertNotIn("never leaves your machine", low)
                self.assertNotIn("zero data egress", low)
                self.assertNotIn("llm-blind", low)

        self.assertIn("offline / no-search mode", self.agent_text.lower())
        self.assertIn("strip and abstract party names", self.agent_text.lower())

    def test_evaluation_fixtures_valid(self) -> None:
        manifest_path = FIXTURES_DIR / "expected_attacks.json"
        self.assertTrue(manifest_path.is_file())
        data = json.loads(manifest_path.read_text(encoding="utf-8"))
        fixtures = data.get("fixtures", [])
        self.assertGreaterEqual(len(fixtures), 3)
        for entry in fixtures:
            sample_path = FIXTURES_DIR / entry["file"]
            self.assertTrue(sample_path.is_file(), f"Missing fixture {entry['file']}")
            self.assertTrue(entry["expected_attacks"])
            for battery in entry["batteries"]:
                self.assertRegex(
                    self.agent_text,
                    rf"(?m)^### \({re.escape(battery)}\)\s+",
                )


if __name__ == "__main__":
    unittest.main()
