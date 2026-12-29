# Bukhari Musa–Khidr Occurrence Crosswalk & Reconciliation (Experiment 001.1)

> **Audit Notice:** Reconciles candidate rows from local QURAN-NLP / Kaggle snapshot against standard canonical references (Sunnah.com / Dar al-Tawq al-Najat). Original source identifiers are preserved without silent modification.

| Local Raw ID | Local No. | Canonical No. | Reference | Status | Terminal Outer Transmitter | Narrative Context |
| :---: | :---: | :---: | :--- | :---: | :--- | :--- |
| `15` | `74` | `74` | [Sahih al-Bukhari 74](https://sunnah.com/bukhari:74) | `INCIPIT_MATCH` | `scholar:rawi:17` | Incipit matches canonical Sunnah.com Bukhari #74. Outer chain terminates at Ibn Abbas; embeds Ubayy ibn Ka'b dialogue in matn. |
| `63` | `122` | `122` | [Sahih al-Bukhari 122](https://sunnah.com/bukhari:122) | `INCIPIT_MATCH` | `scholar:rawi:17` | Incipit matches canonical Bukhari #122. Outer chain terminates at Ibn Abbas; matn contains Sa'id ibn Jubayr's discussion regarding Nawf al-Bikali. |
| `73` | `3401` | `3401` | [Sahih al-Bukhari 3401](https://sunnah.com/bukhari:3401) | `INCIPIT_MATCH` | `scholar:rawi:17` | Incipit matches canonical Bukhari #3401 (Ali ibn al-Madini -> Sufyan -> Amr -> Sa'id -> Ibn Abbas). Embeds Ubayy narration. |
| `253` | `4772` | `4725` | [Sahih al-Bukhari 4725](https://sunnah.com/bukhari:4725) | `SOURCE_NUMBERING_DISCREPANCY` | `scholar:rawi:17` | Local snapshot numbers as 4772; verbatim Arabic incipit matches canonical Bukhari #4725 (Al-Humaydi -> Sufyan -> Amr -> Sa'id -> Ibn Abbas). |
| `254` | `4773` | `4726` | [Sahih al-Bukhari 4726](https://sunnah.com/bukhari:4726) | `SOURCE_NUMBERING_DISCREPANCY` | `scholar:rawi:17` | Local snapshot numbers as 4773; text matches canonical Bukhari #4726. Contains Ibn Jurayj's parallel branching between Amr ibn Dinar and Ya'la ibn Muslim. |
| `255` | `4774` | `4727` | [Sahih al-Bukhari 4727](https://sunnah.com/bukhari:4727) | `SOURCE_NUMBERING_DISCREPANCY` | `scholar:rawi:17` | Local snapshot numbers as 4774; text matches canonical Bukhari #4727 (Qutaybah ibn Sa'id -> Sufyan -> Amr -> Sa'id -> Ibn Abbas). |

## Methodological Invariants (Experiment 001.1)
1. **Preserve All Upstream Identifiers:** The local snapshot record keeps `raw_id`, `raw_hadith_id`, and `local_hadith_no` intact.
2. **Nested Reporting Separation:** In all six occurrences, Ubayy ibn Ka'b (`scholar:rawi:39`) is cited inside the narrative dialogue by Ibn Abbas; he is modeled as `embedded_report` and strictly excluded from `outer_chain.transmitters`.
3. **Branching Transmission in Bukhari #4726:** Modeled as two distinct transmission branches (Branch A: Amr ibn Dinar; Branch B: Ya'la ibn Muslim) under Ibn Jurayj, preventing linear chain flattening.
4. **Honest Epistemic Defaults:** Candidate records are marked `verification_status: PROPOSED`, `continuity_status: UNVERIFIED_EXTRACTION`, and `lead: true`.
