# Bukhari Musa–Khidr Occurrence Crosswalk & Reconciliation

> **Audit Notice:** This crosswalk reconciles candidate rows from the local QURAN-NLP / Kaggle snapshot against standard canonical references (Sunnah.com / Dar al-Tawq al-Najat). Original source identifiers are preserved without silent modification.

| Local Snapshot No. | Canonical Reference | Status | Outer Compiler Transmitter | Narrative Context |
| :---: | :---: | :---: | :--- | :--- |
| `74` | [Sahih al-Bukhari 74](https://sunnah.com/bukhari:74) | `EXACT_TEXT_MATCH` | Verified in text | Direct match between local snapshot and canonical reference. Contains embedded dialogue where Ibn Abbas calls Ubayy ibn Ka'b. |
| `122` | [Sahih al-Bukhari 122](https://sunnah.com/bukhari:122) | `EXACT_TEXT_MATCH` | Verified in text | Direct match. Contains Sa'id ibn Jubayr's discussion with Ibn Abbas regarding Nawf al-Bikali. |
| `3401` | [Sahih al-Bukhari 3401](https://sunnah.com/bukhari:3401) | `EXACT_TEXT_MATCH` | Verified in text | Direct match. Full prophetic narrative transmitted via Ali ibn al-Madini -> Sufyan -> Amr -> Sa'id -> Ibn Abbas -> Ubayy. |
| `4772` | [Sahih al-Bukhari 4725](https://sunnah.com/bukhari:4725) | `SOURCE_NUMBERING_DISCREPANCY` | Verified in text | Local snapshot numbers this Tafsir occurrence as 4772, but verbatim Arabic text matches canonical Sunnah.com / Darussalam Bukhari #4725 (Al-Humaydi -> Sufyan -> Amr -> Sa'id -> Ibn Abbas). |
| `4773` | [Sahih al-Bukhari 4726](https://sunnah.com/bukhari:4726) | `SOURCE_NUMBERING_DISCREPANCY` | Verified in text | Local snapshot numbers as 4773; text matches canonical Bukhari #4726 (Ibn Jurayj explicit contrast between Amr ibn Dinar and Ya'la ibn Muslim). |
| `4774` | [Sahih al-Bukhari 4727](https://sunnah.com/bukhari:4727) | `SOURCE_NUMBERING_DISCREPANCY` | Verified in text | Local snapshot numbers as 4774; text matches canonical Bukhari #4727 (Qutaybah ibn Sa'id -> Sufyan ibn Uyaynah). |

## Methodological Invariants
1. **Never Overwrite Source IDs:** The local snapshot number is retained in `source_snapshot_no` while the canonical edition locator uses `canonical_hadith_no`.
2. **Nested Reporting Preservation:** In Bukhari #74 and #122, Ubayy ibn Ka'b is cited inside the matn dialogue by Ibn Abbas; he is modeled as an `embedded_report` and not flattened into the outer compiler chain.
3. **Epistemic Labeling:** All unreviewed machine crosswalk mappings remain `review_status: PROPOSED` and `lead: true`.
