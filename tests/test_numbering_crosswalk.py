"""
Test Suite for Bukhari Musa-Khidr Occurrence Reconciliation (Experiment 001)
Verifies that:
1. All six candidate occurrences are accounted for with explicit mappings.
2. No original source identifiers are silently overwritten.
3. Nested reports (e.g. Ubayy ibn Ka'b in Bukhari #74) remain structurally separated from outer compiler chains.
4. Epistemic safety defaults (PROPOSED, lead: true) are strictly enforced.
"""

import json
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent
DATA_DIR = REPO_ROOT / "data"

class TestBukhariCrosswalk(unittest.TestCase):

    def setUp(self):
        self.crosswalk_json_file = DATA_DIR / "candidate" / "musa_khidr_candidates.json"
        self.manifest_file = DATA_DIR / "source_manifest.json"
        
        self.assertTrue(self.crosswalk_json_file.exists(), "Candidate fixture musa_khidr_candidates.json missing!")
        self.assertTrue(self.manifest_file.exists(), "source_manifest.json missing!")

        with open(self.crosswalk_json_file, "r", encoding="utf-8") as f:
            self.candidates = json.load(f)

        with open(self.manifest_file, "r", encoding="utf-8") as f:
            self.manifest = json.load(f)

    def test_all_six_occurrences_accounted_for(self):
        """CQ01 & Exp 001: All six Bukhari candidate occurrences must be present."""
        occurrences = self.candidates.get("occurrences", [])
        self.assertEqual(len(occurrences), 6, "Expected exactly 6 candidate occurrences")

        canonical_ids = {o["canonical_reference"]["hadith_no"] for o in occurrences}
        expected_canonical_ids = {74, 122, 3401, 4725, 4726, 4727}
        self.assertEqual(canonical_ids, expected_canonical_ids)

    def test_no_silent_identifier_overwrites(self):
        """Ensures both local snapshot number and canonical reference number survive side-by-side."""
        occurrences = self.candidates.get("occurrences", [])
        for occ in occurrences:
            snapshot = occ.get("source_snapshot", {})
            canonical = occ.get("canonical_reference", {})
            
            self.assertIn("local_hadith_no", snapshot)
            self.assertIn("hadith_no", canonical)
            self.assertIn("numbering_scheme", canonical)
            self.assertEqual(canonical["numbering_scheme"], "sunnah_com_canonical")

            # Check specific discrepancy mapping
            if canonical["hadith_no"] == 4725:
                self.assertEqual(snapshot["local_hadith_no"], "4772")
                self.assertEqual(occ["reconciliation"]["status"], "SOURCE_NUMBERING_DISCREPANCY")

    def test_nested_narration_structural_separation(self):
        """Bukhari #74: Ubayy must NOT be flattened into outer compiler chain."""
        occurrences = self.candidates.get("occurrences", [])
        occ_74 = next(o for o in occurrences if o["canonical_reference"]["hadith_no"] == 74)

        outer_transmitters = [t["scholar_id"] for t in occ_74["outer_chain"]["transmitters"]]
        
        # In Bukhari #74, outer chain ends at Ibn Abbas (scholar:rawi:17)
        self.assertIn("scholar:rawi:17", outer_transmitters, "Ibn Abbas must be in outer chain")
        
        # Ubayy ibn Ka'b (scholar:rawi:39) was asked in the matn, NOT in outer chain
        self.assertNotIn("scholar:rawi:39", outer_transmitters, "Ubayy must NOT be flattened into outer chain")
        
        # Ubayy must be explicitly captured in embedded_report
        embedded = occ_74.get("embedded_report", {})
        self.assertTrue(embedded.get("has_embedded_report"))
        self.assertEqual(embedded.get("reported_by"), "scholar:rawi:39")
        self.assertFalse(embedded.get("is_outer_transmitter"))

    def test_epistemic_safety_defaults(self):
        """All unverified candidate records must be PROPOSED and lead: true."""
        self.assertEqual(self.candidates.get("review_status"), "PROPOSED")
        self.assertTrue(self.candidates.get("lead"))

        for occ in self.candidates.get("occurrences", []):
            self.assertEqual(occ["outer_chain"]["review_status"], "PROPOSED")
            self.assertTrue(occ["outer_chain"]["lead"])
            self.assertEqual(occ["outer_chain"]["derivation_method"], "RULE_BASED_PARSER")

    def test_source_manifest_integrity(self):
        """Source manifest must declare licenses, redistribution terms, and attributions."""
        sources = self.manifest.get("sources", [])
        self.assertGreaterEqual(len(sources), 4)

        sanadset = next(s for s in sources if s["source_id"] == "source:mendeley:sanadset_v5")
        self.assertEqual(sanadset["doi"], "10.17632/5xth87zwb5.5")
        self.assertEqual(sanadset["license"], "CC-BY-4.0")

if __name__ == "__main__":
    unittest.main()
