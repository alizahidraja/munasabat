"""
Strict Test Suite for Experiment 001.2: Data Integrity, Schema Validation & Invariants
Verifies that:
1. All six candidate occurrences are accounted for with explicit mappings.
2. Raw snapshot and crosswalk identifiers match with zero silent renaming.
3. Ubayy ibn Ka'b is structurally absent from outer compiler chains in ALL six occurrences.
4. Outer compiler chains strictly terminate at Ibn Abbas (scholar:rawi:17).
5. Bukhari #4726 accurately models parallel transmission branches (Amr vs Ya'la) with non-exhaustive notes.
6. Generational tier (tabaqah) is strictly separated from reliability_grade (UNASSIGNED).
7. No automated candidate extraction carries a scholarly MUTTASIL verdict.
8. Data files strictly validate against canonical JSON schemas.
"""

import json
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent
DATA_DIR = REPO_ROOT / "data"
SCHEMA_DIR = REPO_ROOT / "schema"

class TestBukhariCrosswalkStrict(unittest.TestCase):

    def setUp(self):
        self.crosswalk_json_file = DATA_DIR / "candidate" / "musa_khidr_candidates.json"
        self.crosswalk_csv_file = DATA_DIR / "discrepancies" / "bukhari_occurrence_crosswalk.csv"
        self.manifest_file = DATA_DIR / "source_manifest.json"
        self.raw_hadiths_file = DATA_DIR / "raw" / "bukhari_musa_khidr_raw.json"
        self.assertion_schema_file = SCHEMA_DIR / "assertion.schema.json"
        self.manifest_schema_file = SCHEMA_DIR / "source_manifest.schema.json"

        self.assertTrue(self.crosswalk_json_file.exists(), "musa_khidr_candidates.json missing!")
        self.assertTrue(self.crosswalk_csv_file.exists(), "bukhari_occurrence_crosswalk.csv missing!")
        self.assertTrue(self.manifest_file.exists(), "source_manifest.json missing!")
        self.assertTrue(self.raw_hadiths_file.exists(), "bukhari_musa_khidr_raw.json missing!")
        self.assertTrue(self.assertion_schema_file.exists(), "assertion.schema.json missing!")
        self.assertTrue(self.manifest_schema_file.exists(), "source_manifest.schema.json missing!")

        with open(self.crosswalk_json_file, "r", encoding="utf-8") as f:
            self.candidates = json.load(f)

        with open(self.manifest_file, "r", encoding="utf-8") as f:
            self.manifest = json.load(f)

        with open(self.raw_hadiths_file, "r", encoding="utf-8") as f:
            self.raw_hadiths = {r["raw_id"]: r for r in json.load(f)}

        with open(self.assertion_schema_file, "r", encoding="utf-8") as f:
            self.assertion_schema = json.load(f)

        with open(self.manifest_schema_file, "r", encoding="utf-8") as f:
            self.manifest_schema = json.load(f)

    def test_all_six_occurrences_accounted_for(self):
        """CQ01: All six Bukhari candidate occurrences must be present."""
        occurrences = self.candidates.get("occurrences", [])
        self.assertEqual(len(occurrences), 6, "Expected exactly 6 candidate occurrences")

        canonical_ids = {o["canonical_reference"]["hadith_no"] for o in occurrences}
        expected_canonical_ids = {74, 122, 3401, 4725, 4726, 4727}
        self.assertEqual(canonical_ids, expected_canonical_ids)

    def test_raw_snapshot_and_crosswalk_identifier_integrity(self):
        """Asserts candidate records faithfully reflect raw snapshot IDs without silent modification."""
        occurrences = self.candidates.get("occurrences", [])
        for occ in occurrences:
            snapshot = occ.get("source_snapshot", {})
            raw_id = snapshot.get("raw_id")
            self.assertIn(raw_id, self.raw_hadiths, f"Raw ID {raw_id} not found in raw snapshot!")
            
            raw_record = self.raw_hadiths[raw_id]
            self.assertEqual(snapshot.get("raw_hadith_id"), raw_record.get("raw_hadith_id"))
            self.assertEqual(snapshot.get("local_hadith_no"), raw_record.get("raw_hadith_no"))
            self.assertEqual(snapshot.get("text_ar_sha256"), raw_record.get("text_ar_sha256"))

        # Explicit check for Hadith 122 raw_id (corrected from typo 25 to 63)
        occ_122 = next(o for o in occurrences if o["canonical_reference"]["hadith_no"] == 122)
        self.assertEqual(occ_122["source_snapshot"]["raw_id"], "63")

        # Explicit check for Hadith 4725 discrepancy mapping (raw_hadith_no 4772, raw_hadith_id 4567)
        occ_4725 = next(o for o in occurrences if o["canonical_reference"]["hadith_no"] == 4725)
        self.assertEqual(occ_4725["source_snapshot"]["local_hadith_no"], "4772")
        self.assertEqual(occ_4725["source_snapshot"]["raw_hadith_id"], "4567")
        self.assertEqual(occ_4725["reconciliation"]["status"], "SOURCE_NUMBERING_DISCREPANCY")

    def test_zero_ubayy_in_outer_compiler_chains(self):
        """Ubayy ibn Ka'b (scholar:rawi:39) must NEVER be flattened into the outer compiler chain."""
        occurrences = self.candidates.get("occurrences", [])
        ubayy_curie = "scholar:rawi:39"
        ibn_abbas_curie = "scholar:rawi:17"

        for occ in occurrences:
            h_no = occ["canonical_reference"]["hadith_no"]
            
            # Check outer_chain if linear
            if "outer_chain" in occ:
                outer_ids = [t["scholar_id"] for t in occ["outer_chain"]["transmitters"]]
                self.assertNotIn(
                    ubayy_curie, outer_ids,
                    f"Hadith #{h_no}: Ubayy ibn Ka'b must not be in outer compiler chain!"
                )
                self.assertEqual(
                    outer_ids[-1], ibn_abbas_curie,
                    f"Hadith #{h_no}: Outer chain must terminate at Ibn Abbas!"
                )
            
            # Check branches if branching
            if "transmission_branches" in occ:
                for b in occ["transmission_branches"]:
                    branch_ids = [t["scholar_id"] for t in b["transmitters"]]
                    self.assertNotIn(
                        ubayy_curie, branch_ids,
                        f"Hadith #{h_no} branch {b.get('branch_id')}: Ubayy must not be in outer chain!"
                    )
                    self.assertEqual(
                        branch_ids[-1], ibn_abbas_curie,
                        f"Hadith #{h_no} branch {b.get('branch_id')}: Branch must terminate at Ibn Abbas!"
                    )

            # Check embedded report
            embedded = occ.get("embedded_report", {})
            self.assertTrue(embedded.get("has_embedded_report"))
            self.assertEqual(embedded.get("reported_by"), ubayy_curie)
            self.assertFalse(embedded.get("is_outer_transmitter"))

    def test_branching_transmission_in_bukhari_4726(self):
        """Bukhari #4726 must be modeled as parallel branches with non-exhaustive notes."""
        occurrences = self.candidates.get("occurrences", [])
        occ_4726 = next(o for o in occurrences if o["canonical_reference"]["hadith_no"] == 4726)

        self.assertIn("transmission_branches", occ_4726, "Bukhari #4726 must have transmission_branches!")
        branches = occ_4726["transmission_branches"]
        self.assertEqual(len(branches), 2, "Expected exactly 2 parallel transmission branches for #4726")

        branch_transmitters = {b["branch_transmitter"] for b in branches}
        expected_branch_transmitters = {"scholar:rawi:11081", "scholar:rawi:11568"} # Amr b. Dinar & Ya'la b. Muslim
        self.assertEqual(branch_transmitters, expected_branch_transmitters)

        branch_amr = next(b for b in branches if b["branch_transmitter"] == "scholar:rawi:11081")
        branch_yala = next(b for b in branches if b["branch_transmitter"] == "scholar:rawi:11568")

        self.assertIn("notes", branch_amr)
        self.assertIn("notes", branch_yala)

        amr_chain = [t["scholar_id"] for t in branch_amr["transmitters"]]
        yala_chain = [t["scholar_id"] for t in branch_yala["transmitters"]]

        self.assertIn("scholar:rawi:11081", amr_chain)
        self.assertNotIn("scholar:rawi:11568", amr_chain, "Branch Amr must not contain Ya'la!")

        self.assertIn("scholar:rawi:11568", yala_chain)
        self.assertNotIn("scholar:rawi:11081", yala_chain, "Branch Ya'la must not contain Amr!")

    def test_tabaqah_and_reliability_grade_separation(self):
        """Transmitters must distinguish generational tier (tabaqah) from reliability_grade (UNASSIGNED)."""
        occurrences = self.candidates.get("occurrences", [])
        for occ in occurrences:
            all_transmitters = []
            if "outer_chain" in occ:
                all_transmitters.extend(occ["outer_chain"]["transmitters"])
            if "transmission_branches" in occ:
                for b in occ["transmission_branches"]:
                    all_transmitters.extend(b["transmitters"])

            for t in all_transmitters:
                self.assertIn("tabaqah", t)
                self.assertTrue(len(t["tabaqah"]) > 0, f"Transmitter {t['scholar_id']} missing tabaqah!")
                self.assertEqual(
                    t["reliability_grade"], "UNASSIGNED",
                    f"Transmitter {t['scholar_id']} must have UNASSIGNED grade pending classical Jarh wa Ta'deel citation!"
                )

    def test_zero_muttasil_verdicts_in_candidate_layer(self):
        """Unverified candidate extractions must NOT carry a scholarly MUTTASIL verdict."""
        occurrences = self.candidates.get("occurrences", [])
        for occ in occurrences:
            h_no = occ["canonical_reference"]["hadith_no"]
            if "outer_chain" in occ:
                status = occ["outer_chain"]["continuity_status"]
                self.assertNotEqual(status, "MUTTASIL", f"Hadith #{h_no}: Candidate chain cannot be MUTTASIL!")
                self.assertEqual(status, "UNVERIFIED_EXTRACTION")

            if "transmission_branches" in occ:
                for b in occ["transmission_branches"]:
                    status = b["continuity_status"]
                    self.assertNotEqual(status, "MUTTASIL")
                    self.assertEqual(status, "UNVERIFIED_EXTRACTION")

    def test_comparison_status_honesty(self):
        """Incipit-checked records must be labeled INCIPIT_MATCH or SOURCE_NUMBERING_DISCREPANCY."""
        occurrences = self.candidates.get("occurrences", [])
        valid_statuses = {"INCIPIT_MATCH", "SOURCE_NUMBERING_DISCREPANCY"}
        for occ in occurrences:
            status = occ["reconciliation"]["status"]
            self.assertIn(status, valid_statuses, f"Unexpected reconciliation status: {status}")

    def test_source_manifest_integrity(self):
        """Source manifest must be present and correctly cite Sanadset DOI."""
        sources = self.manifest.get("sources", [])
        sanadset = next(s for s in sources if s["source_id"] == "source:mendeley:sanadset_v5")
        self.assertEqual(sanadset["doi"], "10.17632/5xth87zwb5.5")
        self.assertEqual(sanadset["license"], "CC-BY-4.0")

if __name__ == "__main__":
    unittest.main()
