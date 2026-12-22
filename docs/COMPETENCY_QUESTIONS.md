# Munasabat Competency Questions & Acceptance Tests

> **Specification Version:** 0.2  
> **Target Workflow:** Musa (AS) & Al-Khidr Investigation (Surah Al-Kahf 18:60–82 & Sahih al-Bukhari)  
> **Status:** Normative Acceptance Suite (Milestone 1)

---

## 1. Overview

In ontology engineering and digital humanities, **Competency Questions (CQs)** represent the formal requirements that a knowledge representation system must satisfy. 

For the Munasabat Protocol v0.2 and the Musa–Khidr reference slice, ten canonical Competency Questions define the acceptance criteria. A dataset or software engine is considered compliant only if it can successfully answer all ten questions with verifiable evidence citations.

---

## 2. The Ten Competency Questions

### CQ01: Multi-Occurrence Discovery
- **Question:** Which canonical occurrences contain the prophetic report regarding the expedition of Prophet Musa (AS) and Al-Khidr?
- **Input Parameter:** `hadith:report:musa_khidr_voyage`
- **Required Output:**
  - `hadith:occurrence:bukhari:canonical:74` (*Kitab al-Ilm*)
  - `hadith:occurrence:bukhari:canonical:3401` (*Kitab Ahadith al-Anbiya*)
  - `hadith:occurrence:bukhari:canonical:4725` (*Kitab al-Tafsir*)
  - `hadith:occurrence:bukhari:canonical:4726` (*Kitab al-Tafsir*)
- **Evaluation Rule:** All 4 occurrences must resolve independently; no occurrence may be flattened into another.

---

### CQ02: Textual Variant Inspection (*Ikhtilāf al-Alfādh*)
- **Question:** What specific textual differences exist in the Arabic matn between parallel occurrences of this report?
- **Input Parameters:** `hadith:occurrence:bukhari:canonical:4725` vs. `hadith:occurrence:bukhari:canonical:4726`
- **Required Output:** Textual alignment identifying Ibn Jurayj's transmission noting the variant phrases between Amr ibn Dinar and Ya'la ibn Muslim.
- **Evaluation Rule:** System must return typed variant spans with their attributed transmitters.

---

### CQ03: Isnad Path Reconstruction
- **Question:** What distinct transmission chains are documented for each occurrence from compiler to primary source?
- **Input Parameter:** `hadith:occurrence:bukhari:canonical:3401`
- **Required Output:** Ordered transmitter sequence:
  1. Al-Bukhari (`compiler`)
  2. Ali ibn al-Madini (`position: 1`)
  3. Sufyan ibn Uyaynah (`position: 2`)
  4. Amr ibn Dinar (`position: 3`)
  5. Sa'id ibn Jubayr (`position: 4`)
  6. Ibn Abbas (`position: 5`)
  7. Ubayy ibn Ka'b (`position: 6`, Companion)
  8. Prophet Muhammad (ﷺ) (`source`)
- **Evaluation Rule:** Transmission direction must be chronological ($A \rightarrow B$); positions must be strictly 1-indexed.

---

### CQ04: Common Link Identification (*Takhrīj al-Madār*)
- **Question:** Which transmitters are shared across all four Bukhari transmission routes?
- **Input Parameters:** Set of transmission chains for Bukhari #74, #3401, #4725, #4726
- **Required Output:** Intersection of chains identifying **Sa'id ibn Jubayr** and **Amr ibn Dinar** as the primary transmission junctions (*Al-Madār*).
- **Evaluation Rule:** Common link must be computationally derivable from the graph edges.

---

### CQ05: Identity Resolution & Disambiguation
- **Question:** What biographical evidence supports distinguishing *Amr ibn Dinar al-Makki* from contemporary narrators with similar names?
- **Input Parameter:** `scholar:rawi:amr_ibn_dinar`
- **Required Output:**
  - Full canonical name: Amr ibn Dinar al-Athram al-Jumahi al-Makki.
  - Life interval: ~46 AH – 126 AH.
  - Primary location: Makkah.
  - Generational tier (*Tabaqah*): 3rd / 4th tier (Tabi'i).
- **Evaluation Rule:** Shorter onomastic mentions (*"Amr"*) must maintain candidate candidate lists and abstain from premature identity forcing.

---

### CQ06: Attributed Narrator Evaluation (*Jarḥ wa Taʿdīl*)
- **Question:** What classical reliability assessments exist for Sa'id ibn Jubayr, and who authored them?
- **Input Parameter:** `scholar:rawi:said_ibn_jubayr`
- **Required Output:**
  - Verdict: `ثقة ثبت إمام حجة` (Ibn Hajar, *Taqrib al-Tahdhib*, #2277).
  - Verdict: `كان من كبار العلماء والتابعين ثقة حجة` (Al-Dhahabi, *Siyar A'lam al-Nubala*).
- **Evaluation Rule:** Assessments must be attributed to named classical authorities with exact book locators.

---

### CQ07: Classical Exegetical Commentary Links
- **Question:** Which classical Tafsir passages provide commentary on Surah Al-Kahf 18:60 citing this prophetic report?
- **Input Parameter:** `quran:18:60`
- **Required Output:**
  - `tafsir:excerpt:tabari:18:60:1` (*Jami' al-Bayan*, Dar Hajar ed., Vol 15, pp. 272–278).
  - `tafsir:excerpt:jalalayn:18:60:1` (*Tafsir al-Jalalayn*, commentary on 18:60).
- **Evaluation Rule:** Tafsir passages must specify physical edition identifiers and volume/page coordinates.

---

### CQ08: Provenance of Cross-Corpus Association
- **Question:** Who first established the relationship asserting that Bukhari #4725 explains the background of Ayah 18:60?
- **Input Parameter:** `assertion:bukhari_4725_explains_18_60`
- **Required Output:**
  - Primary citation: Al-Bukhari (*Kitab al-Tafsir*, Bab 18).
  - Textual evidence: Direct matn recitation of 18:60 by Ubayy ibn Ka'b.
  - Secondary attestation: Ibn Jarir al-Tabari (*Jami' al-Bayan*).
- **Evaluation Rule:** The assertion must document both the classical author who made the connection and the contributor who transcribed it.

---

### CQ09: Evidence Inspection & Contestation (*Ikhtilāf*)
- **Question:** What classical evidence supports the position that Al-Khidr was a Prophet versus the position that he was a righteous servant (*Wali*)?
- **Input Parameter:** `entity:person:al_khidr` $\rightarrow$ `hasTheologicalStatus`
- **Required Output:**
  - **Position A (Prophet):** Supported by Al-Qurtubi (*Al-Jami' li-Ahkam al-Qur'an*) and Ibn Hajar (*Al-Isabah*) citing verse 18:82 (*"I did it not of my own accord"*).
  - **Position B (Wali):** Supported by Al-Qushairi citing sufi traditions.
- **Evaluation Rule:** Both assertions must coexist linked via `DISPUTES` sharing `dispute_status: CONTESTED_IKHTILAF`.

---

### CQ10: Reproducible Research Dossier Export
- **Question:** Can a researcher export the entire investigation of Surah Al-Kahf 18:60–82 and verify every citation independently?
- **Input Parameter:** `workflow:export_dossier(quran:18:60)`
- **Required Output:** A self-describing research dossier bundle containing:
  - JSON-LD graph slice with SHA-256 checksums.
  - CSL-JSON and BibTeX citation records for all primary sources.
  - Human-readable research summary with verifiable locators.
- **Evaluation Rule:** Independent validation script must verify 100% of checksums against `manifest.sha256`.
