# Munasabat Ontology & Predicate Semantics

> **Specification Version:** 0.1  
> **Status:** Working Draft (Normative Semantic Definitions)

---

## 1. Entity Types

| Entity Type | Description | Canonical CURIE Example |
| :--- | :--- | :--- |
| `Ayah` | A single verse of the Quran | `quran:18:60` |
| `Surah` | A chapter of the Quran | `quran:surah:18` |
| `WordSegment` | A specific word or morphological segment in a verse | `quran:18:60:4` |
| `ArabicRoot` | A normalized trilateral or quadrilateral Arabic root | `root:ح-و-ت` |
| `LexicalLemma` | A canonical dictionary lemma | `lemma:Hut` |
| `HadithReport` | An abstract conceptual report identity (e.g. the expedition of Musa & Khidr) | `hadith:report:musa_khidr_voyage` |
| `HadithOccurrence` | A specific textual record in a collection and edition | `hadith:occurrence:bukhari:canonical:4725` |
| `TransmissionChain` | An ordered sequence of transmitters from compiler to source | `isnad:bukhari:4725:chain_1` |
| `Narrator` | A transmitter or scholar in the Islamic biographical registry | `scholar:rawi:11042` |
| `NarratorGrade` | An attributed *Jarh wa Ta'deel* ruling by a classical authority | `grade:rawi_11042:ibn_hajar` |
| `ChainAssessment` | A holistic chain continuity and authenticity evaluation | `chain_eval:bukhari:4725:eval_1` |
| `Person` | An identified historical or prophetic figure | `entity:person:al_khidr` |
| `Place` | An identified geographic or narrative location | `entity:place:majma_al_bahrayn` |
| `HistoricalEvent` | A historical episode, battle, treaty, or revelation occasion | `entity:event:badr_battle` |
| `TafsirExcerpt` | A specific exegetical commentary passage | `tafsir:excerpt:tabari:18:60:1` |
| `Assertion` | A first-class relationship assertion record | `assertion:bukhari_4725_explains_18_60` |
| `SourceWork` | An abstract classical literary work | `work:sahih_al_bukhari` |
| `SourceEdition` | A specific printed or manuscript publication edition | `edition:bukhari:dar_tawq_najat:1422` |

---

## 2. Predicate Semantics & Domain/Range Contracts

### 2.1 Intra-Quranic Munāsabāt
- **`STRUCTURALLY_COHERENT_WITH`**
  - **Domain:** `Ayah`
  - **Range:** `Ayah`
  - **Definition:** Asserts classical *munāsabah* structural, rhetorical, or semantic pairing between two verses (Al-Biqa'i / Al-Zarkashi).
- **`SERVES_SURAH_THEME`**
  - **Domain:** `Ayah`
  - **Range:** `Surah`
  - **Definition:** Asserts that the verse directly serves the primary theological or narrative thesis (*maqṣad*) of the Surah.

### 2.2 Exegetical & Cross-Corpus Relations
- **`EXPLAINS_BACKGROUND`**
  - **Domain:** `HadithOccurrence` | `TafsirExcerpt`
  - **Range:** `Ayah`
  - **Definition:** Subject text documents the narrative trigger, historical context, or conversational question that preceded the revelation of the target verse.
- **`ASBAB_AL_NUZUL_FOR`**
  - **Domain:** `HadithOccurrence`
  - **Range:** `Ayah`
  - **Definition:** Explicitly identifies the historical occasion of divine revelation (*Sabab al-Nuzul*).
- **`CITES_VERBATIM`**
  - **Domain:** `HadithOccurrence` | `TafsirExcerpt`
  - **Range:** `Ayah` | `HadithOccurrence`
  - **Definition:** Subject text contains a verbatim quotation of the target passage.
- **`INTERPRETS_MEANING`**
  - **Domain:** `HadithOccurrence` | `TafsirExcerpt`
  - **Range:** `Ayah` | `WordSegment`
  - **Definition:** Subject commentary or prophetic statement defines the legal, theological, or lexical meaning of the target.
- **`INSTANCE_OF`**
  - **Domain:** `HadithOccurrence`
  - **Range:** `HadithReport`
  - **Definition:** Connects a specific textual narration in a book to its abstract underlying prophetic event or report.
- **`VARIANT_OF`**
  - **Domain:** `HadithOccurrence`
  - **Range:** `HadithOccurrence`
  - **Definition:** Links two distinct hadith occurrences representing parallel transmission paths of the same report.
- **`DISPUTES`**
  - **Domain:** `Assertion`
  - **Range:** `Assertion`
  - **Definition:** Formally asserts that this assertion contests or records a competing position against another assertion (*Ikhtilāf*).

### 2.3 Isnād & Transmission Relations
- **`TRANSMITTED_TO`**
  - **Domain:** `Narrator` (Teacher / Master)
  - **Range:** `Narrator` (Student / Disciple)
  - **Definition:** Asserts direct chronological transmission between master and disciple.
- **`REPORTED_BY`**
  - **Domain:** `HadithOccurrence`
  - **Range:** `Narrator`
  - **Properties:** Must include ordinal `position` index (1-based from nearest compiler to ultimate source).
- **`CONTEMPORARY_OF`**
  - **Domain:** `Narrator`
  - **Range:** `Narrator`
  - **Definition:** Asserts potential chronological and geographic compatibility during lifetimes (distinguished from proven direct transmission).
- **`HAS_GRADE`**
  - **Domain:** `Narrator`
  - **Range:** `NarratorGrade`
  - **Definition:** Associates an attributed reliability evaluation with a narrator.
- **`EVALUATED_BY`**
  - **Domain:** `TransmissionChain`
  - **Range:** `ChainAssessment`
  - **Definition:** Associates a chain continuity and authenticity evaluation with an isnad chain.

### 2.4 Narrative, Geographic & Linguistic Relations
- **`MENTIONS_PERSON`**
  - **Domain:** `Ayah` | `HadithOccurrence`
  - **Range:** `Person`
- **`OCCURRED_AT`**
  - **Domain:** `HistoricalEvent` | `HadithOccurrence`
  - **Range:** `Place`
- **`PARTICIPATED_IN`**
  - **Domain:** `Person`
  - **Range:** `HistoricalEvent`
- **`HAS_ROOT`**
  - **Domain:** `WordSegment` | `LexicalLemma`
  - **Range:** `ArabicRoot`
- **`HAS_LEMMA`**
  - **Domain:** `WordSegment`
  - **Range:** `LexicalLemma`
