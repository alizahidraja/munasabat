"""
Strict Test Suite for Experiment 001.2: Data Integrity, Schema Invariants & Negative Tests
Verifies that:
1. All six candidate occurrences are accounted for with explicit mappings.
2. Raw snapshot and crosswalk identifiers match with zero silent renaming.
3. Every single outer chain strictly terminates at Ibn Abbas (scholar:rawi:17).
4. Ubayy ibn Ka'b is structurally absent from outer chains in ALL six occurrences.
5. Full transmitter sequences match verified classical isnad paths exactly.
6. Bukhari #4726 accurately models parallel transmission branches with non-exhaustive notes.
7. Generational tier (tabaqah) is strictly separated from reliability_grade (UNASSIGNED).
8. Data files validate against schemas, and negative tests confirm that invalid data FAILS.
"""

import copy
import json
import unittest
from pathlib import Path

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent
DATA_DIR = REPO_ROOT / "data"
SCHEMA_DIR = REPO_ROOT / "schema"

def validate_candidate_structure(data, schema):
    """Rigorous structural schema validator enforcing types, required fields, and enums."""
    # Top level
    for req in schema["required"]:
        if req not in data:
            raise ValueError(f"Schema violation: missing required top-level property '{req}'")

    occurrences = data.get("occurrences", [])
    if not isinstance(occurrences, list) or len(occurrences) < 1:
        raise ValueError("Schema violation: 'occurrences' must be a non-empty array")

    occ_schema = schema["definitions"]["Occurrence"]
    for idx, occ in enumerate(occurrences):
        for req in occ_schema["required"]:
            if req not in occ:
                raise ValueError(f"Occurrence #{idx}: missing required property '{req}'")

        # Must have either outer_chain or transmission_branches
        has_outer = "outer_chain" in occ
        has_branches = "transmission_branches" in occ
        if not (has_outer or has_branches):
            raise ValueError(f"Occurrence #{idx}: must specify either 'outer_chain' or 'transmission_branches'")

        # Validate transmitters
        chains_to_check = []
        if has_outer:
            chains_to_check.append(occ["outer_chain"])
        if has_branches:
            chains_to_check.extend(occ["transmission_branches"])

        allowed_grades = set(schema["definitions"]["Transmitter"]["properties"]["reliability_grade"]["enum"])
        allowed_continuity = set(schema["definitions"]["OuterChain"]["properties"]["continuity_status"]["enum"])

        for chain in chains_to_check:
            cont = chain.get("continuity_status")
            if cont not in allowed_continuity:
                raise ValueError(f"Invalid continuity_status '{cont}'")
            if cont == "MUTTASIL" and occ.get("reconciliation", {}).get("status") != "VERIFIED_SCHOLARLY":
                raise ValueError("Candidate chain cannot claim MUTTASIL without verified scholarly status")

            transmitters = chain.get("transmitters", [])
            if not transmitters:
                raise ValueError("Chain must have at least one transmitter")
            for t in transmitters:
                grade = t.get("reliability_grade")
                if grade not in allowed_grades:
                    raise ValueError(f"Invalid reliability_grade '{grade}'")
                if "tabaqah" not in t or not t["tabaqah"]:
                    raise ValueError(f"Transmitter {t.get('scholar_id')} missing tabaqah")

    return True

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

    def test_zero_ubayy_in_outer_compiler_chains_and_terminal_ibn_abbas(self):
        """Ubayy ibn Ka'b must NEVER be in outer compiler chain, and outer chain must terminate at Ibn Abbas."""
        occurrences = self.candidates.get("occurrences", [])
        ubayy_curie = "scholar:rawi:39"
        ibn_abbas_curie = "scholar:rawi:17"

        for occ in occurrences:
            h_no = occ["canonical_reference"]["hadith_no"]
            
            if "outer_chain" in occ:
                outer_ids = [t["scholar_id"] for t in occ["outer_chain"]["transmitters"]]
                self.assertNotIn(ubayy_curie, outer_ids, f"Hadith #{h_no}: Ubayy must not be in outer chain!")
                self.assertEqual(outer_ids[-1], ibn_abbas_curie, f"Hadith #{h_no}: Outer chain must terminate at Ibn Abbas!")
            
            if "transmission_branches" in occ:
                for b in occ["transmission_branches"]:
                    branch_ids = [t["scholar_id"] for t in b["transmitters"]]
                    self.assertNotIn(ubayy_curie, branch_ids, f"Hadith #{h_no} branch: Ubayy must not be in outer chain!")
                    self.assertEqual(branch_ids[-1], ibn_abbas_curie, f"Hadith #{h_no} branch: Must terminate at Ibn Abbas!")

            embedded = occ.get("embedded_report", {})
            self.assertTrue(embedded.get("has_embedded_report"))
            self.assertEqual(embedded.get("reported_by"), ubayy_curie)
            self.assertFalse(embedded.get("is_outer_transmitter"))

    def test_full_transmitter_sequences_across_all_occurrences(self):
        """Asserts exact transmitter sequences for all six occurrences."""
        occurrences = self.candidates.get("occurrences", [])
        
        expected_chains = {
            74: ["scholar:rawi:30109", "scholar:rawi:20184", "scholar:rawi:20150", "scholar:rawi:11176", "scholar:rawi:11013", "scholar:rawi:11004", "scholar:rawi:17"],
            122: ["scholar:rawi:30351", "scholar:rawi:20005", "scholar:rawi:11081", "scholar:rawi:11050", "scholar:rawi:17"],
            3401: ["scholar:rawi:30026", "scholar:rawi:20005", "scholar:rawi:11081", "scholar:rawi:11050", "scholar:rawi:17"],
            4725: ["scholar:rawi:30418", "scholar:rawi:20005", "scholar:rawi:11081", "scholar:rawi:11050", "scholar:rawi:17"],
            4727: ["scholar:rawi:30367", "scholar:rawi:20005", "scholar:rawi:11081", "scholar:rawi:11050", "scholar:rawi:17"]
        }

        for h_no, expected in expected_chains.items():
            occ = next(o for o in occurrences if o["canonical_reference"]["hadith_no"] == h_no)
            actual = [t["scholar_id"] for t in occ["outer_chain"]["transmitters"]]
            self.assertEqual(actual, expected, f"Transmitter sequence mismatch in Hadith #{h_no}")

    def test_branching_transmission_in_bukhari_4726(self):
        """Bukhari #4726 must be modeled as parallel branches with non-exhaustive notes."""
        occurrences = self.candidates.get("occurrences", [])
        occ_4726 = next(o for o in occurrences if o["canonical_reference"]["hadith_no"] == 4726)

        branches = occ_4726["transmission_branches"]
        self.assertEqual(len(branches), 2, "Expected exactly 2 parallel transmission branches for #4726")

        branch_amr = next(b for b in branches if b["branch_transmitter"] == "scholar:rawi:11081")
        branch_yala = next(b for b in branches if b["branch_transmitter"] == "scholar:rawi:11568")

        self.assertIn("notes", branch_amr)
        self.assertIn("notes", branch_yala)

        expected_amr = ["scholar:rawi:30309", "scholar:rawi:20467", "scholar:rawi:11070", "scholar:rawi:11081", "scholar:rawi:11050", "scholar:rawi:17"]
        expected_yala = ["scholar:rawi:30309", "scholar:rawi:20467", "scholar:rawi:11070", "scholar:rawi:11568", "scholar:rawi:11050", "scholar:rawi:17"]

        self.assertEqual([t["scholar_id"] for t in branch_amr["transmitters"]], expected_amr)
        self.assertEqual([t["scholar_id"] for t in branch_yala["transmitters"]], expected_yala)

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
                self.assertTrue(len(t["tabaqah"]) > 0)
                self.assertEqual(t["reliability_grade"], "UNASSIGNED")

    def test_schema_validation_positive(self):
        """Candidate fixture must pass structural schema validation."""
        self.assertTrue(validate_candidate_structure(self.candidates, self.assertion_schema))

    def test_schema_validation_negative_rejects_bad_data(self):
        """Negative tests proving schema validator REJECTS structurally invalid fixtures."""
        # Negative 1: Empty occurrences must fail
        bad_empty = copy.deepcopy(self.candidates)
        bad_empty["occurrences"] = []
        with self.assertRaises(ValueError):
            validate_candidate_structure(bad_empty, self.assertion_schema)

        # Negative 2: Missing both outer_chain and branches must fail
        bad_no_chain = copy.deepcopy(self.candidates)
        del bad_no_chain["occurrences"][0]["outer_chain"]
        with self.assertRaises(ValueError):
            validate_candidate_structure(bad_no_chain, self.assertion_schema)

        # Negative 3: Arbitrary reliability grade ("GARBAGE") must fail
        bad_grade = copy.deepcopy(self.candidates)
        bad_grade["occurrences"][0]["outer_chain"]["transmitters"][0]["reliability_grade"] = "GARBAGE"
        with self.assertRaises(ValueError):
            validate_candidate_structure(bad_grade, self.assertion_schema)

        # Negative 4: Premature MUTTASIL in candidate layer must fail
        bad_muttasil = copy.deepcopy(self.candidates)
        bad_muttasil["occurrences"][0]["outer_chain"]["continuity_status"] = "MUTTASIL"
        with self.assertRaises(ValueError):
            validate_candidate_structure(bad_muttasil, self.assertion_schema)

    def test_source_manifest_integrity(self):
        """Source manifest must be present and correctly cite Sanadset DOI."""
        sources = self.manifest.get("sources", [])
        sanadset = next(s for s in sources if s["source_id"] == "source:mendeley:sanadset_v5")
        self.assertEqual(sanadset["doi"], "10.17632/5xth87zwb5.5")
        self.assertEqual(sanadset["license"], "CC-BY-4.0")

if __name__ == "__main__":
    unittest.main()
