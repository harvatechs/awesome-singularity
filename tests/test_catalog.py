"""Offline regression and integrity test suite for harvatechs/awesome-singularity."""
from __future__ import annotations

import copy
import json
import shutil
import tempfile
import unittest
from pathlib import Path

from scripts.generate import build_outputs, csv_safe, run as run_generate
from scripts.validate import (
    ROOT,
    ValidationError,
    load_repository,
    validate_collection,
    validate_date,
    validate_problem,
    validate_result,
    validate_safe_url,
)


class CatalogValidationTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.results, cls.problems, cls.sources, cls.queue = load_repository(ROOT)
        cls.sources_by_id = {s["id"]: s for s in cls.sources}
        cls.sample_result = copy.deepcopy(cls.results[0])
        cls.sample_problem = copy.deepcopy(
            next(p for p in cls.problems if p["id"] == "millennium-navier-stokes")
        )

    def test_live_repository_is_valid(self) -> None:
        stats = validate_collection(self.results, self.problems, self.sources, self.queue)
        self.assertGreaterEqual(stats["catalog"], 20)
        self.assertEqual(stats["problems"], 7)
        math_count = sum(
            1
            for r in self.results
            if r["evidence"]["editorial_location"] == "catalog" and r["domain"] == "mathematics"
        )
        self.assertGreaterEqual(math_count, 20)

    def test_valid_single_record(self) -> None:
        validate_result(self.sample_result, self.sources_by_id)

    def test_duplicate_result_id_title_and_alias(self) -> None:
        # Duplicate ID
        dup_id = copy.deepcopy(self.results) + [copy.deepcopy(self.results[0])]
        with self.assertRaises(ValidationError):
            validate_collection(dup_id, self.problems, self.sources, self.queue)

        # Duplicate title with distinct ID
        dup_title_rec = copy.deepcopy(self.results[0])
        dup_title_rec["id"] = "distinct-id-same-title"
        dup_title_rec["slug"] = "distinct-id-same-title"
        dup_title_rec["aliases"] = []
        with self.assertRaises(ValidationError):
            validate_collection(self.results + [dup_title_rec], self.problems, self.sources, self.queue)

        # Alias collision
        dup_alias_rec = copy.deepcopy(self.results[0])
        dup_alias_rec["id"] = "distinct-id-same-alias"
        dup_alias_rec["slug"] = "distinct-id-same-alias"
        dup_alias_rec["title"] = "Completely Different Unique Title"
        dup_alias_rec["aliases"] = [self.results[0]["aliases"][0]]
        with self.assertRaises(ValidationError):
            validate_collection(self.results + [dup_alias_rec], self.problems, self.sources, self.queue)

    def test_missing_and_unknown_citations(self) -> None:
        no_assertions = copy.deepcopy(self.sample_result)
        no_assertions["assertions"] = []
        with self.assertRaises(ValidationError):
            validate_result(no_assertions, self.sources_by_id)

        bad_source = copy.deepcopy(self.sample_result)
        bad_source["assertions"][0]["source_ids"] = ["nonexistent-source-id"]
        with self.assertRaises(ValidationError):
            validate_result(bad_source, self.sources_by_id)

    def test_fabricated_prize_promotion_rejected(self) -> None:
        result_ids = {r["id"] for r in self.results}
        queue_ids = {q["id"] for q in self.queue}

        # Promoting Navier-Stokes to solved/awarded without an authority award decision in history
        fake_prize = copy.deepcopy(self.sample_problem)
        fake_prize["official_status"] = "solved"
        fake_prize["prize_status"] = "awarded-accepted"
        with self.assertRaises(ValidationError):
            validate_problem(fake_prize, self.sources_by_id, result_ids, queue_ids)

        # Promoting solved without any independent-authority source
        no_auth = copy.deepcopy(self.sample_problem)
        no_auth["official_status"] = "solved"
        no_auth["source_ids"] = ["openai-navier-stokes-blog"]
        with self.assertRaises(ValidationError):
            validate_problem(no_auth, self.sources_by_id, result_ids, queue_ids)

    def test_artifact_link_mislabeled_as_replayed_rejected(self) -> None:
        bad = copy.deepcopy(self.sample_result)
        bad["evidence"]["formal_evidence"] = "independently-replayed"
        bad["evidence"]["formal_replay"] = None
        with self.assertRaises(ValidationError):
            validate_result(bad, self.sources_by_id)

        bad_exit = copy.deepcopy(self.sample_result)
        bad_exit["evidence"]["formal_evidence"] = "independently-replayed"
        bad_exit["evidence"]["formal_replay"] = {
            "scope_note": "Failed replay",
            "checked_date": "2026-12-25",
            "exit_code": 1,
        }
        with self.assertRaises(ValidationError):
            validate_result(bad_exit, self.sources_by_id)

    def test_invalid_dates_rejected(self) -> None:
        for bad_date in ("2026-02-30", "2026-13-01", "2026-00-10", "01/01/2026", "1800-01-01", "not-a-date"):
            with self.subTest(bad_date=bad_date), self.assertRaises(ValidationError):
                validate_date(bad_date)
        # Year-only and year-month are allowed when require_full=False
        validate_date("2024", require_full=False)
        validate_date("2024-11", require_full=False)
        with self.assertRaises(ValidationError):
            validate_date("2024", require_full=True)

    def test_unsafe_urls_rejected(self) -> None:
        for bad_url in (
            "javascript:alert(1)",
            "http://example.org/insecure",
            "file:///etc/passwd",
            "https://127.0.0.1/secret",
            "https://localhost/admin",
            "https://192.168.1.1/router",
            "https://example.org/has space",
        ):
            with self.subTest(bad_url=bad_url), self.assertRaises(ValidationError):
                validate_safe_url(bad_url)

    def test_withdrawn_challenged_and_queue_highlights_rejected(self) -> None:
        for mutation in (
            {"lifecycle": "withdrawn"},
            {"independent_assessment": "challenged"},
            {"independent_assessment": "refuted"},
            {"editorial_location": "queue"},
        ):
            bad = copy.deepcopy(self.sample_result)
            bad["evidence"].update(mutation)
            bad["evidence"]["editors_pick"] = True
            bad["evidence"]["editors_pick_note"] = "Should fail validation."
            with self.subTest(mutation=mutation), self.assertRaises(ValidationError):
                validate_result(bad, self.sources_by_id)

    def test_csv_formula_injection_protection(self) -> None:
        for payload in ("=CMD|' /C calc'!A0", "+1+1", "-2+3", "@SUM(A1:A2)", "\t=1+1"):
            escaped = csv_safe(payload)
            self.assertTrue(escaped.startswith("'"), f"Failed to escape {payload!r} -> {escaped!r}")
        self.assertEqual(csv_safe("Normal Title"), "Normal Title")

    def test_deterministic_generation_and_stale_detection_in_clean_checkout(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            tmp_root = Path(tmp) / "awesome-singularity"
            shutil.copytree(ROOT / "data", tmp_root / "data")
            shutil.copytree(ROOT / "schemas", tmp_root / "schemas")

            # First build
            self.assertEqual(run_generate(tmp_root, check=False), 0)
            first_bytes = {
                p.relative_to(tmp_root): p.read_bytes()
                for p in sorted(tmp_root.rglob("*"))
                if p.is_file()
            }

            # Second build must be byte-for-byte identical
            self.assertEqual(run_generate(tmp_root, check=False), 0)
            second_bytes = {
                p.relative_to(tmp_root): p.read_bytes()
                for p in sorted(tmp_root.rglob("*"))
                if p.is_file()
            }
            self.assertEqual(first_bytes, second_bytes)

            # Non-writing freshness check passes
            self.assertEqual(run_generate(tmp_root, check=True), 0)

            # Mutating README causes freshness check to fail
            (tmp_root / "README.md").write_text("stale content\n", encoding="utf-8")
            self.assertEqual(run_generate(tmp_root, check=True), 1)

    def test_export_parity(self) -> None:
        outputs = build_outputs(ROOT)
        catalog_json = json.loads(outputs[ROOT / "exports/catalog.json"].decode("utf-8"))
        expected_catalog_count = sum(1 for r in self.results if r["evidence"]["editorial_location"] == "catalog")
        self.assertEqual(len(catalog_json), expected_catalog_count)
        csv_lines = outputs[ROOT / "exports/catalog.csv"].decode("utf-8").strip().splitlines()
        self.assertEqual(len(csv_lines), expected_catalog_count + 1)  # header + rows

    def test_readme_contains_required_sections_and_counts(self) -> None:
        outputs = build_outputs(ROOT)
        readme = outputs[ROOT / "README.md"].decode("utf-8")
        expected_catalog_count = sum(1 for r in self.results if r["evidence"]["editorial_location"] == "catalog")
        for heading in (
            "# Awesome Singularity",
            "## Catalog Snapshot",
            "## Explore the Atlas",
            "## Evidence Model",
            "## Editor's Picks",
            "## Complete Catalog of AI Findings",
            "### Mathematics — Theorems, Proofs, Conjectures & Counterexamples",
            "### Mathematics — Bounds, Constructions & Numerical Observations",
            "### Algorithms & Computation",
            "### Scientific Discovery & Theoretical Physics",
            "### Scientific Integrity & Automated Literature Audits",
            "## Millennium Prize Tracker",
            "## Highlighted Items in Review Queue",
            "## Research Queue Backlog",
            "## How This Repository Works",
            "## Machine-Readable Exports",
            "## Quick Start (Offline Verification)",
            "## Contributing",
            "## Citation",
            "## Governance & License",
        ):
            self.assertIn(heading, readme)
        self.assertIn(f"**{expected_catalog_count}**", readme)
        self.assertIn(f"catalog-{expected_catalog_count}%20entries", readme)
        self.assertIn("```mermaid", readme)
        self.assertIn("exports/catalog.json", readme)
        self.assertIn("exports/problems.json", readme)
        self.assertIn("exports/catalog.csv", readme)
        self.assertIn("exports/catalog.bib", readme)
        for r in self.results:
            if r["evidence"]["editorial_location"] == "catalog":
                self.assertIn(f"entries/{r['slug']}.md", readme)


if __name__ == "__main__":
    unittest.main()
