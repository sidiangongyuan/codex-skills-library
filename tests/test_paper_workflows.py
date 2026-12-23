"""Regression tests for the standalone writing and diagram packages."""

from __future__ import annotations

import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest


ROOT = Path(__file__).resolve().parents[1]
WRITING = ROOT / "skills" / "paper-core-sections"
DIAGRAMS = ROOT / "skills" / "paper-schematics"
UPSTREAM = WRITING / "third_party" / "bestpaper-writing"


class PaperWorkflowsTests(unittest.TestCase):
    def test_provenance_and_public_assets(self) -> None:
        catalog = json.loads((ROOT / "skills.json").read_text(encoding="utf-8"))
        skills = {item["name"]: item for item in catalog["skills"]}
        self.assertEqual(
            skills[WRITING.name]["source_revision"],
            (UPSTREAM / "COMMIT").read_text(encoding="utf-8").strip(),
        )
        for file in (
            UPSTREAM / "LICENSE",
            UPSTREAM / "LICENSE-base-skill",
            UPSTREAM / "UPSTREAM_NOTICE.md",
            WRITING / "references/manuscript/LICENSE",
            DIAGRAMS / "references/planning/source-map.md",
        ):
            self.assertTrue(file.is_file(), file)
        self.assertFalse((UPSTREAM / "references/exemplars").exists())
        self.assertFalse((DIAGRAMS / "exemplars").exists())

    def test_example_bank_is_optional(self) -> None:
        with tempfile.TemporaryDirectory() as folder:
            root = Path(folder)
            bank = root / "bank"
            env = dict(os.environ, BESTPAPER_EXEMPLARS=str(bank), PYTHONUTF8="1")
            source = root / "draft.tex"
            source.write_text(
                r"\begin{abstract}The study evaluates one prediction.\end{abstract}",
                encoding="utf-8",
            )

            def run_tool(name: str, *args: str) -> subprocess.CompletedProcess[str]:
                return subprocess.run(
                    [sys.executable, str(WRITING / "scripts" / name), *args],
                    cwd=root,
                    env=env,
                    capture_output=True,
                    encoding="utf-8",
                )

            prose = run_tool("check_prose.py", str(source), "--sections", "abstract")
            self.assertEqual(prose.returncode, 0, prose.stderr)
            self.assertIn("[abstract]", prose.stdout)
            self.assertIn("overlap check skipped", prose.stderr)
            self.assertIn("INFO", prose.stdout)
            missing = run_tool("find_exemplars.py", "--para", "list")
            self.assertEqual(missing.returncode, 2)
            self.assertIn("BESTPAPER_EXEMPLARS", missing.stderr)
            self.assertNotIn("Traceback", missing.stderr)

            bank.mkdir()
            (bank / "paragraphs.jsonl").write_text(
                '{"function":"gap","text":"A synthetic paragraph to exercise the reader."}\n',
                encoding="utf-8",
            )
            (bank / "moves.jsonl").write_text("", encoding="utf-8")
            (bank / "phrasebank.csv").write_text("example\n", encoding="utf-8")
            listing = run_tool("find_exemplars.py", "--para", "list")
            self.assertEqual(listing.returncode, 0, listing.stderr)
            self.assertIn("gap", listing.stdout)
            prose = run_tool("check_prose.py", str(source), "--sections", "abstract")
            self.assertEqual(prose.returncode, 0, prose.stderr)
            self.assertNotIn("overlap check skipped", prose.stderr)
