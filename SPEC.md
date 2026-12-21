# Munasabat Protocol Specification (v0.1)

> **Document Status:** Working Draft (Phase 0 — Validation Pending)  
> **Target Audience:** Implementers, Knowledge Engineers, Digital Humanities Researchers, and AI Systems.

---

## 1. Architectural Overview

The **Munasabat Protocol** is a domain-specific knowledge modeling standard designed for classical Islamic texts, transmissions, and scholarly exegesis.

The fundamental design tenet of Munasabat is:
> **Relationships are first-class evidence assertions, not bare database edges.**

In conventional graph systems, a graph consists of:
$$G = (V, E) \quad \text{where } e = (u, v)$$

In Munasabat, a graph consists of **Entities** connected by auditable, attributed **Assertions**:
$$G = (V, A) \quad \text{where } a = (u, \text{Predicate}, v, \text{EvidenceBundle}, \text{Method}, \text{VerificationStatus}, \text{DisputeStatus}, \text{Provenance})$$

This formulation ensures:
1. Multiple classical scholars can make different claims about the same pair of entities without overwriting each other.
2. Verification status (source check / review) is strictly orthogonal to dispute status (uncontested / contested *ikhtilāf*).
3. Machine-extracted or AI-inferred hypotheses are strictly isolated from verified textual citations.
4. Every assertion is traceable to an exact primary edition, volume, page, or transmission path.
5. Narrator reliability and isnād criticism preserve nuanced classical terminology (*Jarh wa Ta'deel* phrases, hidden defects, corroborating chains) rather than collapsing into a naive scalar score.

---

## 2. Canonical Identifier Scheme (CURIEs)

To guarantee interoperability and eliminate duplicate records across federated collections, Munasabat defines deterministic Compact URIs (CURIEs):

| Domain | Canonical CURIE Format | Example | Notes |
| :--- | :--- | :--- | :--- |
| **Ayah** | `quran:<surah>:<ayah>` | `quran:18:60` | Standard 1-based Surah:Ayah index |
| **Word Segment** | `quran:<surah>:<ayah>:<word>[:<segment>]` | `quran:18:60:4` | Word position within Ayah |
| **Linguistic Root** | `root:<arabic_root_normalized>` | `root:ح-و-ت` | Hyphen-separated Arabic letters |
| **Lemma** | `lemma:<buckwalter_or_ar>` | `lemma:Hut` | Canonical lexical lemma |
| **Hadith Report** | `hadith:report:<slug>` | `hadith:report:musa_khidr_voyage` | Conceptual report identity |
| **Hadith Occurrence** | `hadith:occurrence:<collection>:<numbering>:<id>` | `hadith:occurrence:bukhari:canonical:4725` | Specific occurrence in edition |
| **Narrator / Scholar** | `scholar:<registry>:<id>` | `scholar:rawi:11042` | Primary biographical index |
| **Person / Entity** | `entity:person:<slug>` | `entity:person:al_khidr` | Disambiguated historical person |
| **Place / Location** | `entity:place:<slug>` | `entity:place:majma_al_bahrayn` | Geographic/narrative site |
| **Historical Event** | `entity:event:<slug>` | `entity:event:badr_battle` | Seerah / historical episode |
| **Tafsir Excerpt** | `tafsir:excerpt:<work>:<surah>:<ayah>:<index>` | `tafsir:excerpt:tabari:18:60:1` | Specific commentary passage |
| **Source Work** | `work:<slug>` | `work:sahih_al_bukhari` | Abstract classical work |
| **Source Edition** | `edition:<work>:<publisher>:<year>` | `edition:bukhari:dar_tawq_najat:1422` | Specific physical edition |

---

## 3. The First-Class Assertion Object

Every relationship in Munasabat is modeled as an independent, auditable record:

```typescript
export type EvidenceType =
  | "DIRECT_TEXTUAL"          // Verbatim quotation or direct textual reference
  | "SCHOLARLY_ATTESTATION"   // Established in classical Tafsir, Sharh, or Rijal works
  | "MORPHOLOGICAL_LEXICAL"   // Derived from Arabic root or lemma concordance
  | "HISTORICAL_GEOGRAPHIC"   // Established through Seerah or geographic chronicles
  | "CHAIN_TRANSMISSION"      // Established through documented narrator transmission
  | "STRUCTURAL_MUNASABAH";   // Classical intratextual coherence (Al-Biqa'i / Al-Zarkashi)

export type DerivationMethod =
  | "MANUAL_CURATION"         // Entered or attested by a qualified human specialist
  | "RULE_BASED_PARSER"       // Extracted via deterministic citation or chapter parser
  | "MORPHOLOGICAL_ALIGNMENT" // Matched via morphological lexicon
  | "LLM_SEMANTIC_INFERENCE"; // Suggested via machine learning or vector similarity

export type VerificationStatus =
  | "PROPOSED"                // Ingested draft, pending source check
  | "SOURCE_CHECKED"          // Citation coordinates verified against printed edition
  | "SCHOLAR_REVIEWED"        // Validated by qualified human domain contributor
  | "SUPERSEDED";             // Replaced by a more granular or corrected assertion

export type DisputeStatus =
  | "UNDISPUTED"              // Uncontested claim in classical literature
  | "OPEN_INQUIRY"            // Questioned, currently undergoing scholarly evaluation
  | "CONTESTED_IKHTILAF"      // Competing classical opinions formally recorded
  | "RESOLVED_WITH_POSITIONS";// Distinct scholarly positions documented side-by-side

export interface CitationLocator {
  source_work_id: string;     // e.g. "work:jami_al_bayan_tabari"
  edition_id: string;         // e.g. "edition:tabari:dar_hajar:2001"
  volume?: number;
  page?: number;
  hadith_no?: number;
  verse_range?: string;       // e.g. "18:60-18:82"
  passage_text_ar?: string;   // Quoted Arabic text where rights permit
  passage_text_en?: string;   // Verified open translation if available
  pagination_scheme: string;  // e.g. "dar_tawq_najat", "fath_al_bari", "shakir"
  external_source_url?: string; // Stable permalink where applicable
}

export interface TraditionContext {
  tradition: "Sunni" | "Shia" | "Ibadi" | "General";
  school_of_jurisprudence?: string; // e.g. "Hanafi", "Maliki", "Shafi'i", "Hanbali", "Ja'fari"
  theological_affiliation?: string; // e.g. "Athari", "Ash'ari", "Maturidi"
}

export interface Assertion {
  id: string;                 // e.g. "assertion:bukhari_4725_explains_18_60"
  subject_id: string;         // Subject entity CURIE
  predicate: PredicateType;   // Controlled vocabulary predicate
  object_id: string;          // Object entity CURIE
  
  // Epistemology & Lifecycle (Orthogonal)
  evidence_type: EvidenceType;
  derivation_method: DerivationMethod;
  verification_status: VerificationStatus;
  dispute_status: DisputeStatus;
  
  // Cross-Assertion Dispute Linkage (Ikhtilaf)
  dispute_group_id?: string;  // Groups competing assertions on the same subject-object
  dispute_notes?: string;     // Free-text context for scholarly divergence
  
  // Rights & Licensing Scope
  license_metadata: "PUBLIC_DOMAIN" | "CC_BY_4" | "GPL_NC_RESTRICTED" | "PER_SOURCE_PERMISSION";
  
  // Evidence Citations
  evidence: CitationLocator[];
  
  // Scholarly Tradition Context
  tradition_contexts: TraditionContext[];
  
  // Provenance & Audit
  contributor_id: string;     // Human, institutional, or algorithmic signature
  reviewed_by: string[];      // Array of reviewer CURIEs
  created_at: string;         // ISO 8601 UTC timestamp
  updated_at: string;
  
  // Tamper-Evident Content Checksum (computed over immutable core)
  sha256_checksum: string;
}
```

---

## 4. Controlled Predicate Ontology

Munasabat restricts relationship predicates to a typed, unambiguous vocabulary:

### 4.1 Classical Quranic Munāsabāt (Intratextual Coherence)
- `STRUCTURALLY_COHERENT_WITH`: Classical *munāsabah* pairing between two adjacent or thematic verses (Al-Biqa'i).
- `SERVES_SURAH_THEME`: Verse directly serves the overarching unifying objective (*maqṣad*) of the Surah.

### 4.2 Exegetical & Cross-Corpus Predicates
- `EXPLAINS_BACKGROUND`: Hadith provides narrative trigger or historical circumstance for the verse.
- `ASBAB_AL_NUZUL_FOR`: Hadith explicitly documents the occasion of divine revelation.
- `CITES_VERBATIM`: Subject text quotes target verse or hadith verbatim.
- `INTERPRETS_MEANING`: Commentary or hadith defines the legal or theological meaning of target.
- `INSTANCE_OF`: Connects a concrete hadith occurrence to its abstract conceptual report (`HadithOccurrence -> HadithReport`).
- `VARIANT_OF`: Connects two hadith occurrences representing parallel transmission paths of the same report (`HadithOccurrence -> HadithOccurrence`).
- `DISPUTES`: Formally asserts that this assertion contests another assertion (`Assertion -> Assertion`).

### 4.3 Transmission & Isnād Predicates
- `TRANSMITTED_TO`: Master $A$ transmitted reports directly to Student $B$ (`$A \rightarrow B$`). Direction is strictly chronological transmission.
- `REPORTED_BY`: Hadith occurrence is transmitted through a specific Narrator with an ordinal `position` index (1 to $N$).
- `CONTEMPORARY_OF`: Two narrators lived during an overlapping historical window and geographic region (distinguished from proven transmission).
- `HAS_GRADE`: Associates an attributed reliability evaluation with a narrator (`Narrator -> NarratorGrade`).
- `EVALUATED_BY`: Associates an isnad chain assessment with a transmission chain (`TransmissionChain -> ChainAssessment`).

### 4.4 Narrative & Historical Predicates
- `MENTIONS_PERSON`: Passage explicitly names or refers to a Prophet, Companion, or historical personage.
- `OCCURRED_AT`: Event or episode took place at an identified geographical location.
- `PARTICIPATED_IN`: Historical entity took part in an event (e.g. Companion fought at Badr).

### 4.5 Linguistic Predicates
- `HAS_ROOT`: Word segment derives from a specific Arabic root.
- `HAS_LEMMA`: Word segment resolves to a canonical lexical lemma.

---

## 5. Modeling Narrator Reliability & Isnād Criticism

Following the computational isnād literature (*EviLink-NA*, *AR-Sanad 280K*, *NarratorsKG*), Munasabat models narrator reliability as first-class, attributed records and models chain criticism with nuanced scholarly apparatus rather than a naive scalar minimum.

### 5.1 The NarratorGrade Entity
Narrator grading preserves the classical Arabic verdict as canonical:

```typescript
export interface NarratorGrade {
  id: string;                 // e.g. "grade:rawi_11042:ibn_hajar"
  narrator_id: string;        // e.g. "scholar:rawi:11042"
  raw_verdict_ar: string;     // Canonical classical verdict (e.g. "ثقة ثبت", "صدوق يهم", "متروك")
  normalized_tier?:           // Versioned non-lossy heuristic tier
    | "TIER_1_THIQAH_THABT"
    | "TIER_2_THIQAH"
    | "TIER_3_SADUQ"
    | "TIER_4_SADUQ_YAHIM"
    | "TIER_5_DAEEF"
    | "TIER_6_MATRUK"
    | "TIER_7_KADHDHAB";
  grading_authority: string;  // e.g. "scholar:ibn_hajar" or "scholar:yahya_ibn_main"
  source_citation: CitationLocator;
  verification_status: VerificationStatus;
}
```

### 5.2 The ChainAssessment Object
In classical Hadith sciences, chain authentication considers continuity, narrator precision (*ḍabṭ*), corroboration (*mutāba'āt* and *shawāhid*), and hidden defects (*'ilal*). The weakest-link narrator serves as a preliminary computational indicator, while the definitive *ḥukm* is an attributed scholarly judgment:

```typescript
export interface ChainAssessment {
  id: string;
  hadith_occurrence_id: string;
  ordered_transmitters: string[];      // Array of narrator CURIEs from compiler to source
  continuity_status: "MUTTASIL" | "MUNQATI" | "MUDAL" | "MURSAL" | "MUALLAQ";
  
  // Computational Baseline (Indicator only)
  weakest_link_narrator_id: string;
  computational_baseline_grade?: "SAHIH_ISNAD" | "HASAN_ISNAD" | "DAEEF_ISNAD";
  
  // Scholarly Critical Apparatus
  corroborating_chains?: string[];     // CURIEs of parallel chains (mutaba'at / shawahid)
  illah_notes?: string;                // Hidden defects identified by classical critics
  scholar_verdict: "SAHIH" | "HASAN" | "DAEEF" | "MAWDU";
  evaluator_authority: string;         // e.g. "scholar:al_tirmidhi", "scholar:al_nawawi"
  evaluator_citation: CitationLocator;
  
  verification_status: VerificationStatus;
}
```

---

## 6. Modeling Hadith Multi-Variants (*Takhreej*)

To resolve multi-variant narratives without flattening, Munasabat implements a three-tier hierarchy:

```
[ HadithReport ]  <--- Conceptual Identity: "The Expedition of Musa & Al-Khidr"
       ^
       | (INSTANCE_OF)
       +---> [ HadithOccurrence: Bukhari #74 ]   (Kitab al-Ilm: Seeking knowledge)
       |           |---> TransmissionChain A: [Humaydi -> Sufyan -> ...]
       |
       +---> [ HadithOccurrence: Bukhari #3401 ] (Ahadith al-Anbiya: Prophetic narrative)
       |           |---> TransmissionChain B: [Ali b. al-Madini -> Sufyan -> Amr -> ...]
       |
       +---> [ HadithOccurrence: Bukhari #4725 ] (Kitab al-Tafsir: Exegetical breakdown)
       |           |---> TransmissionChain C: [Sa'id ibn Jubayr -> ...]
       |
       +---> [ HadithOccurrence: Bukhari #4726 ] (Kitab al-Tafsir: Ibn Jurayj variant analysis)
                   | (VARIANT_OF) ---> Bukhari #4725
```

---

## 7. Epistemology State Machine & Hash Scope

### 7.1 Permitted Combinations Matrix

| Evidence Type | Derivation Method | Verification Status | Dispute Status | Display Badge in UI |
| :--- | :--- | :--- | :--- | :--- |
| `DIRECT_TEXTUAL` | `MANUAL_CURATION` | `SCHOLAR_REVIEWED` | `UNDISPUTED` | Verified Classical Citation |
| `DIRECT_TEXTUAL` | `LLM_SEMANTIC_INFERENCE`| `PROPOSED` | `UNDISPUTED` | AI Text Extraction (Unverified) |
| `DIRECT_TEXTUAL` | `LLM_SEMANTIC_INFERENCE`| `SCHOLAR_REVIEWED` | `UNDISPUTED` | Human-Verified AI Extraction |
| `SCHOLARLY_ATTESTATION`| `RULE_BASED_PARSER` | `SOURCE_CHECKED` | `UNDISPUTED` | Parser Matched (Source Checked) |
| `STRUCTURAL_MUNASABAH` | `MANUAL_CURATION` | `SCHOLAR_REVIEWED` | `UNDISPUTED` | Classical Munāsabah (Al-Biqa'i) |
| Any | Any | `SCHOLAR_REVIEWED` | `CONTESTED_IKHTILAF` | Contested / Ikhtilāf Documented |

### 7.2 Immutable Checksum Scope
The `sha256_checksum` is calculated strictly over the **immutable semantic core**:
```
hash_input = UTF8(
  subject_id + "|" +
  predicate + "|" +
  object_id + "|" +
  evidence_type + "|" +
  sorted_evidence_citations_json + "|" +
  license_metadata + "|" +
  contributor_id + "|" +
  created_at
)
```
Mutable workflow fields (`verification_status`, `dispute_status`, `reviewed_by`, `dispute_notes`, `updated_at`) do not alter the foundational content checksum; workflow transitions append signed `ReviewEvent` records into an audit log.

---

## 8. Prior Art & Academic Grounding

Munasabat builds upon and acknowledges foundational work in digital Islamic humanities:
- **Linguistic Corpus:** University of Leeds *Quranic Arabic Corpus* (Dukes, 2011).
- **Narrator Resolution & Linkage:** *EviLink-NA* (Abstention-aware narrator entity linking) and *NarratorsKG* (AR-Sanad 280K benchmark).
- **Ontology Precedents:** *SemanticHadith* (RDF Hadith modeling) and *SemanticTafsir* (Tabari KG, 2026).
- **Provenance Standard:** W3C PROV-O (used as an export serialization target).
