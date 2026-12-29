# Munasabat Protocol Specification (v0.2)

> **Document Status:** Working Draft (Protocol v0.2 — Milestone 2)  
> **Target Audience:** Implementers, Knowledge Engineers, Digital Humanities Researchers, and AI Systems.

---

## 1. Architectural Overview

The **Munasabat Protocol** is an open, vendor-neutral standard for modeling classical Islamic scholarship, primary texts, transmissions, and exegesis as an interoperable, evidence-backed knowledge network.

The core architectural principle of Munasabat is:
> **Relationships are first-class evidence assertions, not bare database edges.**

$$G = (V, A) \quad \text{where } a = (u, \text{Predicate}, v, \text{EvidenceBundle}, \text{Method}, \text{VerificationStatus}, \text{DisputeStatus}, \text{Provenance})$$

In Protocol v0.2, the specification incorporates four structural advancements:
1. **IFLA LRM Bibliographic Hierarchy:** Distinguishes conceptual Works from textual Expressions, printed Manifestations, and digital Items.
2. **Abstention-Aware Narrator Disambiguation:** Distinguishes textual onomastic mentions from resolved historical identities, preserving ambiguity when evidence is insufficient.
3. **Weakest-Link Critical Apparatus:** Preserves classical *'ilal* (hidden defects), corroborating chains (*mutāba'āt*), and attributed scholar verdicts.
4. **Epistemic Traceability Tiers:** Every assertion exposes a computed `attestation_tier` (A–E), `precision_level` (1–4), and `lead` status (solid vs. dashed in UI).

---

## 2. Bibliographic Source Model (IFLA LRM Alignment)

Munasabat implements the four-tier International Federation of Library Associations (IFLA) Library Reference Model to eliminate citation ambiguity:

```
[ Work ]             --> work:sahih_al_bukhari (The intellectual creation)
   |
   +--> [ Expression ]   --> expression:bukhari:recension:al_firabri (Textual realization)
           |
           +--> [ Manifestation ] --> manifestation:bukhari:dar_tawq_najat:1422 (Printed edition)
                   |
                   +--> [ DigitalItem ]   --> item:bukhari:shamela:0001 (Digital file / facsimile)
```

```typescript
export interface SourceWork {
  id: string;                 // e.g. "work:sahih_al_bukhari"
  title_ar: string;           // "الجامع المسند الصحيح المختصر..."
  title_en: string;           // "Sahih al-Bukhari"
  author_id: string;          // "scholar:rawi:muhammad_ibn_ismail_al_bukhari"
  death_year_ah: number;      // 256
  openiti_book_uri?: string;  // e.g. "0256Bukhari.Sahih"
}

export interface SourceExpression {
  id: string;                 // e.g. "expression:bukhari:recension:al_firabri"
  work_id: string;            // "work:sahih_al_bukhari"
  recension_name: string;     // "Riwayah Muhammad ibn Yusuf al-Firabri"
  transmitter_id: string;     // "scholar:rawi:al_firabri"
}

export interface SourceManifestation {
  id: string;                 // e.g. "manifestation:bukhari:dar_tawq_najat:1422"
  expression_id: string;
  publisher: string;          // "Dar Tawq al-Najat"
  publication_place: string;  // "Beirut"
  publication_year_ah: number;// 1422
  editor?: string;            // "Muhammad Zuhayr ibn Nasir al-Nasir"
  volumes_count: number;      // 9
  pagination_scheme: string;  // "dar_tawq_najat"
}
```

---

## 3. Canonical Identifier Scheme (CURIEs)

| Domain | Canonical CURIE Format | Example |
| :--- | :--- | :--- |
| **Ayah** | `quran:<surah>:<ayah>` | `quran:18:60` |
| **Word Segment** | `quran:<surah>:<ayah>:<word>[:<segment>]` | `quran:18:60:4` |
| **Linguistic Root** | `root:<arabic_root_normalized>` | `root:ح-و-ت` |
| **Lexical Lemma** | `lemma:<buckwalter_or_ar>` | `lemma:Hut` |
| **Hadith Report** | `hadith:report:<slug>` | `hadith:report:musa_khidr_voyage` |
| **Hadith Occurrence** | `hadith:occurrence:<collection>:<numbering>:<id>` | `hadith:occurrence:bukhari:canonical:4725` |
| **Narrator / Scholar** | `scholar:<registry>:<id>` | `scholar:rawi:11042` |
| **Narrator Mention** | `mention:narrator:<occurrence_id>:<position>` | `mention:narrator:bukhari_4725:pos_3` |
| **Person / Entity** | `entity:person:<slug>` | `entity:person:al_khidr` |
| **Place / Location** | `entity:place:<slug>` | `entity:place:majma_al_bahrayn` |
| **Historical Event** | `entity:event:<slug>` | `entity:event:badr_battle` |
| **Tafsir Excerpt** | `tafsir:excerpt:<work>:<surah>:<ayah>:<index>` | `tafsir:excerpt:tabari:18:60:1` |
| **Manuscript Witness** | `witness:manuscript:<holding_institution>:<shelfmark>` | `witness:manuscript:vienna:perf_731` |
| **Material Evidence** | `evidence:material:<type>:<id>` | `evidence:material:inscription:hisma_01` |

---

## 4. The First-Class Assertion Object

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
  | "SCHOLARLY_ATTESTATION";  // Derived from explicit classical commentary or sharh citation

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

export type AssertionLifecycle =
  | "ACTIVE"                  // Current canonical assertion
  | "SUPERSEDED"              // Replaced by refined assertion (returns 410 in API)
  | "RETRACTED"               // Removed due to confirmed error (preserved in refused log)
  | "WITHDRAWN";              // Withdrawn by original contributor

export interface CitationLocator {
  manifestation_id: string;   // e.g. "manifestation:tabari:dar_hajar:2001"
  volume?: number;
  page?: number;
  hadith_no?: number;
  verse_range?: string;       // e.g. "18:60-18:82"
  passage_text_ar?: string;   // Quoted Arabic text where rights permit
  passage_text_en?: string;   // Verified open translation if available
  precision_level: 1 | 2 | 3 | 4; // 1=Work, 2=Chapter/Book, 3=Vol/Page, 4=Exact Word/Line
  locator_exact: boolean;     // Whether coordinates point to an exact un-interpolated site
  external_source_url?: string;
}

export interface TraditionContext {
  tradition: "Sunni" | "Shia" | "Ibadi" | "General";
  school_of_jurisprudence?: string;
  theological_affiliation?: string;
}

export interface Assertion {
  id: string;                 // e.g. "assertion:bukhari_4725_explains_18_60"
  subject_id: string;         // Subject entity CURIE
  predicate: PredicateType;   // Controlled vocabulary predicate
  object_id: string;          // Object entity CURIE
  
  // Epistemology & Lifecycle
  evidence_type: EvidenceType;
  derivation_method: DerivationMethod;
  verification_status: VerificationStatus;
  dispute_status: DisputeStatus;
  lifecycle: AssertionLifecycle;
  
  // Epistemic Rendering Flags
  lead: boolean;              // true = dashed UI lead (unreviewed PROPOSED extraction); false = solid attested fact
  attestation_tier: "A" | "B" | "C" | "D" | "E"; // A=2+ independent works/chains; E=inferred
  
  // Cross-Assertion Dispute Linkage (Ikhtilaf)
  dispute_group_id?: string;
  dispute_notes?: string;
  
  // Rights & Licensing Scope
  license_metadata: "PUBLIC_DOMAIN" | "CC_BY_4" | "GPL_NC_RESTRICTED" | "PER_SOURCE_PERMISSION";
  
  // Evidence Citations (Multiple locators supported)
  evidence: CitationLocator[];
  
  // Scholarly Tradition Context
  tradition_contexts: TraditionContext[];
  
  // Provenance & Audit
  contributor_id: string;
  reviewed_by: string[];
  created_at: string;
  updated_at: string;
  
  // Tamper-Evident Content Checksum (computed over immutable core)
  sha256_checksum: string;
}
```

---

## 5. Abstention-Aware Narrator Disambiguation

Following *EviLink-NA* and *NarratorsKG*, Munasabat treats narrator identification as an open-set, abstention-aware resolution problem. A raw textual mention is never forcibly merged into an identity without documented evidence:

```typescript
export interface NarratorMention {
  id: string;                 // e.g. "mention:narrator:bukhari_4726:pos_3"
  occurrence_id: string;      // "hadith:occurrence:bukhari:canonical:4726"
  isnad_position: number;     // 3
  raw_name_ar: string;        // "عَمْرِو بْنِ دِينَارٍ"
  raw_formula_ar?: string;    // "عَنْ" / "حَدَّثَنَا" / "أَخْبَرَنِي"
}

export interface CandidateResolution {
  mention_id: string;
  candidate_scholar_id: string; // e.g. "scholar:rawi:11042"
  confidence_score: number;     // 0.0 to 1.0
  evidential_channels: {
    textual_similarity: number;
    chronological_fit: number;
    geographical_fit: number;
    path_consistency: number;
  };
  resolution_verdict: "CONFIRMED" | "PROBABLE" | "ABSTAIN_AMBIGUOUS";
  review_status: VerificationStatus;
}
```

---

## 6. Isnād Criticism & Weakest-Link Apparatus

```typescript
export interface NarratorGrade {
  id: string;
  narrator_id: string;
  raw_verdict_ar: string;     // Canonical classical phrase: "ثقة ثبت", "صدوق يهم", "ضعيف"
  normalized_tier?:
    | "TIER_1_THIQAH_THABT"
    | "TIER_2_THIQAH"
    | "TIER_3_SADUQ"
    | "TIER_4_SADUQ_YAHIM"
    | "TIER_5_DAEEF"
    | "TIER_6_MATRUK"
    | "TIER_7_KADHDHAB";
  grading_authority: string;  // "scholar:ibn_hajar"
  source_citation: CitationLocator;
  verification_status: VerificationStatus;
}

export interface ChainAssessment {
  id: string;
  hadith_occurrence_id: string;
  ordered_transmitters: string[];
  continuity_status: "MUTTASIL" | "MUNQATI" | "MUDAL" | "MURSAL" | "MUALLAQ" | "UNVERIFIED_EXTRACTION";
  
  // Computational Baseline Heuristic (Indicator only)
  weakest_link_narrator_id: string;
  computational_baseline_grade?: "SAHIH_ISNAD" | "HASAN_ISNAD" | "DAEEF_ISNAD";
  
  // Scholarly Critical Apparatus
  corroborating_chains?: string[];
  illah_notes?: string;
  scholar_verdict: "SAHIH" | "HASAN" | "DAEEF" | "MAWDU";
  evaluator_authority: string;
  evaluator_citation: CitationLocator;
  
  verification_status: VerificationStatus;
}

export interface TransmissionChain {
  id: string;
  occurrence_id: string;
  chain_role: "OUTER_COMPILER_CHAIN" | "MATN_EMBEDDED_CHAIN";
  branch_id?: string;                  // e.g. "branch:amr_ibn_dinar" vs "branch:yala_ibn_muslim" in #4726
  parent_chain_id?: string;            // Links embedded report to outer chain
  ordered_transmitters: string[];      // Strictly chronological: nearest compiler to source
  continuity_status: "MUTTASIL" | "MUNQATI" | "MUDAL" | "MURSAL" | "MUALLAQ" | "UNVERIFIED_EXTRACTION";
  continuity_note?: string;            // e.g. "Outer chain ends at Ibn Abbas; embeds Ubayy in dialogue"
  verification_status: VerificationStatus;
}

export interface EmbeddedReport {
  occurrence_id: string;
  reported_by: string;                 // "scholar:rawi:39" (Ubayy ibn Ka'b)
  attributed_to: string;               // "scholar:prophet_muhammad"
  narrative_context_ar: string;        // e.g. "سؤال ابن عباس لأبي بن كعب لما ناظر الحر بن قيس"
  is_outer_transmitter: boolean;       // Must be FALSE when cited inside matn dialogue
  text_span_start?: number;
  text_span_end?: number;
}
```

---

## 7. W3C PROV-O & Standards Mapping

Munasabat exports natively to international standards:
- `Assertion` $\rightarrow$ `prov:Entity` (attributed claim)
- `ReviewEvent` $\rightarrow$ `prov:Activity`
- `Contributor / Reviewer` $\rightarrow$ `prov:Agent`
- `wasDerivedFrom` $\rightarrow$ Points to `SourceManifestation` / `CitationLocator`
- `wasAttributedTo` $\rightarrow$ Points to `scholar:...` or `contributor:...`
- `Text Spans` $\rightarrow$ W3C Web Annotation Data Model (`TextQuoteSelector`)
