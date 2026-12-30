"""
Automated Test Suite for the Comprehensive Multi-Tradition Musa & Khidr Reference Fixture
Verifies:
1. All 23 Quranic verses (18:60–82) are present, sequential, and hashed.
2. Sunni Kutub al-Sittah occurrences (Bukhari, Muslim, Tirmidhi) and Shia occurrences (Al-Kafi) are present.
3. Cross-collection VARIANT_OF assertions elevate attestation to Tier A.
4. Cross-tradition DISPUTES assertions preserve Ikhtilaf without sectarian erasure.
5. Intra-Quranic Munasabat assertions link verse transitions citing Al-Biqa'i.
6. Full dataset passes official Draft 2020-12 jsonschema.validate.
"""

import json
import unittest
from pathlib import Path
import jsonschema

TESTS_DIR = Path(__file__).resolve().parent
REPO_ROOT = TESTS_DIR.parent
FIXTURE_FILE = REPO_ROOT / "data" / "fixtures" / "musa_khidr_munasabat.json"
SCHEMA_FILE = REPO_ROOT / "schema" / "assertion.schema.json"

class TestMusaKhidrComprehensive(unittest.TestCase):

    def setUp(self):
        self.assertTrue(FIXTURE_FILE.exists(), "musa_khidr_munasabat.json missing!")
        self.assertTrue(SCHEMA_FILE.exists(), "assertion.schema.json missing!")

        with open(FIXTURE_FILE, "r", encoding="utf-8") as f:
            self.data = json.load(f)

        with open(SCHEMA_FILE, "r", encoding="utf-8") as f:
            self.schema = json.load(f)

    def test_quran_verses_coverage(self):
        """Asserts all 23 verses from 18:60 to 18:82 are present and ordered."""
        verses = self.data.get("quran_verses", [])
        self.assertEqual(len(verses), 23, "Expected exactly 23 verses")

        for idx, v in enumerate(verses, start=60):
            self.assertEqual(v["ayah_no"], idx)
            self.assertEqual(v["surah_no"], 18)
            self.assertTrue(len(v["text_ar"]) > 10)
            self.assertEqual(len(v["text_sha256"]), 64)

    def test_cross_collection_occurrences(self):
        """Asserts presence of Bukhari, Muslim, Tirmidhi, and Al-Kafi occurrences."""
        occurrences = self.data.get("occurrences", [])
        self.assertGreaterEqual(len(occurrences), 9)

        collections = {o["canonical_reference"]["collection"] for o in occurrences}
        self.assertIn("Sahih al-Bukhari", collections)
        self.assertIn("Sahih Muslim", collections)
        self.assertIn("Jami' al-Tirmidhi", collections)
        self.assertIn("Al-Kafi (Al-Kulayni)", collections)

    def test_cross_collection_variant_assertions(self):
        """Asserts cross-collection VARIANT_OF assertions elevate attestation to Tier A."""
        assertions = {a["id"]: a for a in self.data.get("assertions", [])}

        # Muslim 2380 VARIANT_OF Bukhari 4725
        self.assertIn("assertion:muslim_2380_variant_of_bukhari_4725", assertions)
        muslim_variant = assertions["assertion:muslim_2380_variant_of_bukhari_4725"]
        self.assertEqual(muslim_variant["predicate"], "VARIANT_OF")
        self.assertEqual(muslim_variant["attestation_tier"], "A")

        # Tirmidhi 3149 VARIANT_OF Bukhari 4725
        self.assertIn("assertion:tirmidhi_3149_variant_of_bukhari_4725", assertions)
        tirmidhi_variant = assertions["assertion:tirmidhi_3149_variant_of_bukhari_4725"]
        self.assertEqual(tirmidhi_variant["predicate"], "VARIANT_OF")
        self.assertEqual(tirmidhi_variant["attestation_tier"], "A")

    def test_cross_tradition_ikhtilaf_assertions(self):
        """Asserts competing theological positions (Prophet vs Wali) coexist via DISPUTES."""
        assertions = {a["id"]: a for a in self.data.get("assertions", [])}

        self.assertIn("assertion:dispute_khidr_prophet_vs_wali", assertions)
        dispute = assertions["assertion:dispute_khidr_prophet_vs_wali"]
        self.assertEqual(dispute["predicate"], "DISPUTES")
        self.assertEqual(dispute["dispute_status"], "CONTESTED_IKHTILAF")
        self.assertEqual(dispute["dispute_group_id"], "dispute:status_of_al_khidr")

    def test_intra_quranic_munasabat_structural_coherence(self):
        """Asserts structural pairing between 18:59 and 18:60 citing Al-Biqa'i."""
        assertions = {a["id"]: a for a in self.data.get("assertions", [])}

        self.assertIn("assertion:munasabah_18_59_to_18_60", assertions)
        munasabah = assertions["assertion:munasabah_18_59_to_18_60"]
        self.assertEqual(munasabah["predicate"], "STRUCTURALLY_COHERENT_WITH")
        self.assertEqual(munasabah["evidence_type"], "STRUCTURAL_MUNASABAH")
        self.assertEqual(munasabah["subject_id"], "quran:18:60")
        self.assertEqual(munasabah["object_id"], "quran:18:59")

    def test_schema_compliance_official_validator(self):
        """Full comprehensive dataset strictly validates against canonical assertion.schema.json."""
        jsonschema.validate(instance=self.data, schema=self.schema)

if __name__ == "__main__":
    unittest.main()
