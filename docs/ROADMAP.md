# Munasabat Implementation Roadmap

> **North Star:** Build an open, interoperable, evidence-backed network of Islamic knowledge that researchers, scholars, developers, and AI systems can collectively extend, verify, and use.

---

## Overview of Phases

```
+---------------+     +---------------+     +--------------------+
|    Phase 0    | --> |    Phase 1    | --> |      Phase 2       |
| Protocol Spec |     | Musa & Khidr  |     |  Research Studio   |
+---------------+     +---------------+     +--------------------+
                                                      |
+---------------+     +---------------+     +---------v----------+
|    Phase 5    | <-- |    Phase 4    | <-- |      Phase 3       |
|   Ecosystem   |     | Scale Engine  |     | Scholar Validation |
+---------------+     +---------------+     +--------------------+
```

---

## Phase 0: The Munasabat Protocol Specification
**Focus:** Foundational data model, assertion ontology, rights manifest, and schema validation.
**Status:** *Specification Drafted — Validation Pending*

- [x] Canonical CURIE identifier scheme (`quran:18:60`, `hadith:occurrence:bukhari:canonical:4725`, `scholar:rawi:11042`).
- [x] First-class Assertion schema (Subject, Predicate, Object, Multiple Evidence Locators, Method, ReviewStatus, Checksum).
- [x] Epistemological decoupling: separating Evidence Type from Derivation Method from Review Status.
- [x] First-class Narrator Grading (`NarratorGrade`) and Weakest-Link Chain Assessment (`ChainAssessment`).
- [x] Multi-tradition extensible metadata (`tradition_contexts: TraditionContext[]`).
- [x] Intra-Quranic Munāsabāt predicates (`STRUCTURALLY_COHERENT_WITH`, `SERVES_SURAH_THEME`).
- [ ] Normative JSON Schema & TypeScript validator package (`@munasabat/schema`).
- [ ] Reference edge-case test fixtures:
  - `fixtures/edge/narrator_grade_dispute.json` (conflicting Jarh wa Ta'deel rulings)
  - `fixtures/edge/matn_variant_nested.json` (Ibn Jurayj / Amr b. Dinar vs Ya'la b. Muslim variants)
  - `fixtures/edge/disputed_munasabah.json` (theological divergence on Khidr's status)

**Exit Gate:** Canonical schema formally verified against normative invariants and the three edge-case fixtures.

---

## Phase 1: The Musa & Khidr Pilot Slice
**Focus:** Dense, auditable reference dataset for Surah Al-Kahf (18:60–82).

- [ ] Freeze Reference Fixture Manifest: Document exact printed editions (e.g. *Dar al-Tawq al-Najat* for Bukhari, *Dar Hajar / Shakir* for Tabari).
- [ ] Extract 23 Ayat from Surah Al-Kahf (Uthmani text from verified public sources, word-by-word morphological links).
- [ ] Ingest the 6 Bukhari occurrences with distinct transmission routes:
  - Bukhari #74 (*Kitab al-Ilm*: Outer chain terminates at Ibn Abbas; embeds dialogue with Ubayy)
  - Bukhari #122 (*Kitab al-Ilm*: Sa'id ibn Jubayr discussing Nawf al-Bikali with Ibn Abbas)
  - Bukhari #3401 (*Ahadith al-Anbiya*: Ali b. al-Madini $\rightarrow$ Sufyan $\rightarrow$ Amr $\rightarrow$ Sa'id $\rightarrow$ Ibn Abbas, embedding Ubayy)
  - Bukhari #4725 (*Kitab al-Tafsir*: Al-Humaydi $\rightarrow$ Sufyan $\rightarrow$ Amr $\rightarrow$ Sa'id $\rightarrow$ Ibn Abbas)
  - Bukhari #4726 (*Kitab al-Tafsir*: Ibn Jurayj branching between Amr ibn Dinar and Ya'la ibn Muslim)
  - Bukhari #4727 (*Kitab al-Tafsir*: Qutaybah b. Sa'id $\rightarrow$ Sufyan $\rightarrow$ Amr $\rightarrow$ Sa'id $\rightarrow$ Ibn Abbas; chapter heading notes 18:103)
- [ ] Ingest narrator chain profiles (Ali ibn al-Madini, Sufyan ibn Uyaynah, Amr ibn Dinar, Sa'id ibn Jubayr, Ibn Abbas, Ubayy ibn Ka'b).
- [ ] Model individual narrator reliability grades citing classical authorities (*Taqrib al-Tahdhib*, *Mizan al-I'tidal*).
- [ ] Link classical Arabic commentary from *Jami' al-Bayan* (Al-Tabari) and *Tafsir al-Jalalayn*.
- [ ] Quarantine linguistic annotations (roots `ح-و-ت`, `ص-خ-ر`, `س-ف-ن`, `خ-ر-ق`) into an explicitly attributed research layer.
- [ ] Compile into verified reference fixture: `data/fixtures/musa_khidr_munasabat.json`.

**Exit Gate:** 100% of published assertions have traceable source references, explicit printed editions, pagination schemes, and documented review statuses.

---

## Phase 2: Munasabat Research Studio Prototype
**Focus:** Interactive research workspace to explore and test the user experience.

- [ ] Standalone interactive canvas with zero external database server dependencies.
- [ ] **Progressive Graph Expansion:** Nodes reveal connections on demand rather than exploding into visual clutter.
- [ ] **Composable Research Lenses:** Toggleable filters for:
  - *Exegetical Lens* (Hadith commentary & Tafsir)
  - *Isnād & Transmission Lens* (Narrator DAG & chain grading)
  - *Classical Munāsabāt Lens* (Intratextual verse pairing & surah objectives)
  - *Linguistic Root Lens* (Arabic lexical concordance)
  - *Historical Context Lens* (Seerah timeline & locations)
- [ ] **Evidence Drawer:** Clicking any connection slides open the original Arabic passage, volume/page citation, printed edition, and reviewer attribution.
- [ ] **Disagreement Visualization:** Competing classical views (e.g. Khidr as Nabi vs. Wali) rendered side-by-side with distinct source citations.
- [ ] **Research Trail Export:** Save investigation paths to Markdown / JSON with full bibliographic citations.

**Exit Gate:** Researchers can successfully navigate from Ayah 18:60 to Bukhari #4725 to its Isnad chain and inspect the underlying evidence without leaving the interface.

---

## Phase 3: Academic & Scholarly Validation
**Focus:** Human testing with Islamic studies researchers and traditional scholars.

- [ ] Structured evaluation with 5–10 researchers (academics and talabat 'ilm).
- [ ] Benchmark verification tasks:
  - *Takhreej Task:* Locate all 6 Bukhari candidate occurrences of the Musa & Khidr expedition and identify the branching transmitter.
  - *Isnad Verification:* Check continuity between Sa'id ibn Jubayr and Ibn Abbas.
  - *Ikhtilaf Inspection:* Compare Tabari's commentary with Ibn Kathir's assessment.
- [ ] Independent citation audit: 100% of sampled assertions checked against physical printed editions.

**Exit Gate:** 80%+ task completion rate by researchers and 0% unverified citations in independent audits.

---

## Phase 4: Scalable Ingestion Pipeline
**Focus:** Repeatable, idempotent extraction, entity resolution, and rights governance.

- [ ] Automated parser for Bukhari *Kitab al-Tafsir* (509 hadiths) $\rightarrow$ Quran Ayat with explicit citation classification.
- [ ] Automated parser for Tirmidhi *Abwab al-Tafsir* (492 hadiths) $\rightarrow$ Quran Ayat.
- [ ] Seerah & Battles pipeline: Bukhari *Kitab al-Maghazi* (499 hadiths) $\rightarrow$ Historical Events $\rightarrow$ Surah Al-Anfal / Ali 'Imran.
- [ ] Prophet Stories pipeline: Bukhari *Ahadith al-Anbiya* (154 hadiths) $\rightarrow$ Prophets & Story Arcs.
- [ ] Entity disambiguation pipeline resolving onomastic ambiguity (leveraging *EviLink-NA* / *NarratorsKG* conventions).
- [ ] Mandatory Rights Decision Record generation for every ingested source collection.

**Exit Gate:** Idempotent ingestion pipeline operating across Kutub al-Sittah with automated provenance stamping and zero schema migrations required.

---

## Phase 5: Open Ecosystem & External Consumer Profiles
**Focus:** Keyless OpenAPI 3.1 endpoints, third-party GraphRAG adapters, and citation benchmarks.
- [ ] High-performance GraphRAG retrieval adapters (FastAPI + DuckDB / LadybugDB / PostgreSQL).
- [ ] W3C PROV-O JSON-LD export endpoint.
- [ ] **Munasabat-Eval Benchmark:** 1,000 multi-hop Islamic research questions measuring citation accuracy, isnad verification, and hallucination rates in LLMs.
- [ ] Python SDK (`pip install munasabat`) for querying entities, isnads, and assertions.
