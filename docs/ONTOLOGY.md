# Munasabat Ontology & Predicate Semantics (v0.2)

> **Specification Version:** 0.2  
> **Status:** Normative Semantic Definitions (Milestone 2)

---

## 1. Entity Classes

| Entity Class | Semantics / Purpose | Canonical CURIE Example |
| :--- | :--- | :--- |
| `Ayah` | A single canonical verse of the Quran | `quran:18:60` |
| `Surah` | A canonical chapter of the Quran | `quran:surah:18` |
| `WordSegment` | Morphological segment within an Ayah | `quran:18:60:4` |
| `ArabicRoot` | Normalized trilateral or quadrilateral Arabic root | `root:ح-و-ت` |
| `LexicalLemma` | Canonical lexical lemma | `lemma:Hut` |
| `HadithReport` | Abstract conceptual prophetic narrative identity | `hadith:report:musa_khidr_voyage` |
| `HadithOccurrence` | Concrete textual narration in a specific collection | `hadith:occurrence:bukhari:canonical:4725` |
| `TransmissionChain` | Ordered sequence of transmitters from compiler to source | `isnad:bukhari:4725:chain_1` |
| `Narrator` | Historical transmitter in the biographical registry | `scholar:rawi:11042` |
| `NarratorMention` | Raw onomastic mention of a transmitter in a matn/isnad | `mention:narrator:bukhari_4725:pos_3` |
| `NarratorGrade` | Classical *Jarh wa Ta'deel* reliability verdict | `grade:rawi_11042:ibn_hajar` |
| `ChainAssessment` | Critical chain continuity and defect evaluation | `chain_eval:bukhari:4725:eval_1` |
| `Person` | Historical or prophetic personage | `entity:person:al_khidr` |
| `Place` | Physical geographical or narrative site | `entity:place:majma_al_bahrayn` |
| `HistoricalEvent` | Episode, expedition, treaty, or revelation context | `entity:event:badr_battle` |
| `TafsirExcerpt` | Exegetical commentary passage | `tafsir:excerpt:tabari:18:60:1` |
| `Assertion` | First-class auditable relationship assertion | `assertion:bukhari_4725_explains_18_60` |
| `SourceWork` | IFLA LRM Work (abstract intellectual creation) | `work:sahih_al_bukhari` |
| `SourceExpression`| IFLA LRM Expression (specific textual recension) | `expression:bukhari:recension:al_firabri` |
| `SourceManifestation`| IFLA LRM Manifestation (printed edition) | `manifestation:bukhari:dar_tawq_najat:1422` |
| `ManuscriptWitness`| Physical codex, folio, or papyrus witness | `witness:manuscript:vienna:perf_731` |
| `MaterialEvidence`| Physical epigraphy, inscription, coin, or monument | `evidence:material:inscription:hisma_01` |

---

## 2. Predicate Semantics, Domain/Range & Inverse Contracts

### 2.1 Intra-Quranic Munāsabāt
- **`STRUCTURALLY_COHERENT_WITH`**
  - **Domain:** `Ayah` | **Range:** `Ayah`
  - **Inverse:** Symmetric (`STRUCTURALLY_COHERENT_WITH`)
  - **Required Evidence:** Classical Tafsir citation (e.g. Al-Biqa'i *Nazm al-Durar*, Al-Razi *Mafatih al-Ghayb*).
- **`SERVES_SURAH_THEME`**
  - **Domain:** `Ayah` | **Range:** `Surah`
  - **Inverse:** `THEME_SERVED_BY`
  - **Required Evidence:** Exegetical demonstration of relation to surah's central objective (*maqṣad*).

### 2.2 Exegetical & Cross-Corpus Relations
- **`EXPLAINS_BACKGROUND`**
  - **Domain:** `HadithOccurrence` | `TafsirExcerpt` | **Range:** `Ayah`
  - **Inverse:** `BACKGROUND_EXPLAINED_BY`
  - **Required Evidence:** Textual quotation or classical tafsir citation linking narration to verse trigger.
- **`ASBAB_AL_NUZUL_FOR`**
  - **Domain:** `HadithOccurrence` | **Range:** `Ayah`
  - **Inverse:** `HAS_SABAB_AL_NUZUL`
  - **Required Evidence:** Explicit formula in matn (e.g. *فَنَزَلَتْ هَذِهِ الآيَةُ*) or classical Asbab al-Nuzul work (Al-Wahidi, Al-Suyuti).
- **`CITES_VERBATIM`**
  - **Domain:** `HadithOccurrence` | `TafsirExcerpt` | **Range:** `Ayah` | `HadithOccurrence`
  - **Inverse:** `CITED_BY`
  - **Required Evidence:** Verbatim Arabic text match with character span locators.
- **`INTERPRETS_MEANING`**
  - **Domain:** `HadithOccurrence` | `TafsirExcerpt` | **Range:** `Ayah` | `WordSegment`
  - **Inverse:** `MEANING_INTERPRETED_BY`
- **`INSTANCE_OF`**
  - **Domain:** `HadithOccurrence` | **Range:** `HadithReport`
  - **Inverse:** `HAS_OCCURRENCE`
- **`VARIANT_OF`**
  - **Domain:** `HadithOccurrence` | **Range:** `HadithOccurrence`
  - **Inverse:** Symmetric (`VARIANT_OF`)
- **`DISPUTES`**
  - **Domain:** `Assertion` | **Range:** `Assertion`
  - **Inverse:** Symmetric (`DISPUTES`)
  - **Semantics:** Asserts that Subject assertion and Object assertion represent conflicting classical positions (*Ikhtilāf*).

### 2.3 Isnād & Transmission Relations
- **`TRANSMITTED_TO`**
  - **Domain:** `Narrator` (Teacher) | **Range:** `Narrator` (Student)
  - **Inverse:** `RECEIVED_FROM`
  - **Semantics:** Proven direct transmission documented in biographical dictionaries.
- **`REPORTED_BY`**
  - **Domain:** `HadithOccurrence` | **Range:** `Narrator`
  - **Inverse:** `REPORTS_OCCURRENCE`
  - **Properties:** Requires ordinal `position` index (1-based from nearest compiler to source).
- **`CONTEMPORARY_OF`**
  - **Domain:** `Narrator` | **Range:** `Narrator`
  - **Inverse:** Symmetric (`CONTEMPORARY_OF`)
  - **Semantics:** Documented overlapping lifespan and geographical proximity without proven direct transmission.
- **`HAS_GRADE`**
  - **Domain:** `Narrator` | **Range:** `NarratorGrade`
  - **Inverse:** `GRADE_OF`
- **`EVALUATED_BY`**
  - **Domain:** `TransmissionChain` | **Range:** `ChainAssessment`
  - **Inverse:** `EVALUATES_CHAIN`
- **`EMBEDS_REPORT`**
  - **Domain:** `HadithOccurrence` | **Range:** `Person`
  - **Inverse:** `EMBEDDED_IN`
  - **Semantics:** Asserts that an eyewitness or interlocutor is cited within the narrative dialogue of the matn rather than forming part of the outer compiler transmission isnad.

### 2.4 Narrative, Geographic & Linguistic Relations
- **`MENTIONS_PERSON`**
  - **Domain:** `Ayah` | `HadithOccurrence` | **Range:** `Person`
  - **Inverse:** `MENTIONED_IN`
- **`OCCURRED_AT`**
  - **Domain:** `HistoricalEvent` | `HadithOccurrence` | **Range:** `Place`
  - **Inverse:** `SITE_OF`
- **`PARTICIPATED_IN`**
  - **Domain:** `Person` | **Range:** `HistoricalEvent`
  - **Inverse:** `HAS_PARTICIPANT`
- **`HAS_ROOT`**
  - **Domain:** `WordSegment` | `LexicalLemma` | **Range:** `ArabicRoot`
  - **Inverse:** `ROOT_OF`
- **`HAS_LEMMA`**
  - **Domain:** `WordSegment` | **Range:** `LexicalLemma`
  - **Inverse:** `LEMMA_OF`
### 2.5 Material & Manuscript Witness Relations
- **`WITNESSED_BY`**
  - **Domain:** `SourceExpression` | `HadithOccurrence` | `Ayah`
  - **Range:** `ManuscriptWitness`
  - **Inverse:** `WITNESSES_TEXT`
  - **Semantics:** Asserts that a physical codex, papyrus leaf, or parchment preserves this textual expression or passage.
- **`DOCUMENTED_ON`**
  - **Domain:** `HistoricalEvent` | `Person`
  - **Range:** `MaterialEvidence`
  - **Inverse:** `DOCUMENTS_ENTITY`
  - **Semantics:** Asserts that an epigraphic inscription, tombstone, or coin physically documents the historical entity or event.
