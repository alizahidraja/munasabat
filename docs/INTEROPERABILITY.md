# Munasabat Interoperability & External Federation Strategy

> **Specification Version:** 0.2  
> **Status:** Normative Interoperability Architecture (Milestone 1)  
> **Philosophy:** Munasabat is an interoperability protocol, not a centralized data monopoly. It enables existing scholarly initiatives to communicate without forcing them to abandon their own tools, identifiers, or methodologies.

---

## 1. Federation Architecture

```
                                +---------------------------+
                                |    MUNASABAT PROTOCOL     |
                                | (Evidence Assertions Core)|
                                +---------------------------+
                                              |
        +---------------------+---------------+---------------------+---------------------+
        |                     |                                     |                     |
        v                     v                                     v                     v
[ OpenITI / KITAB ]   [ SemanticTafsir ]                 [ Early Islamic Works ]   [ Corpus Coranicum ]
Text URIs & Versions  Tabari Exegetical RDF               Manuscripts & Papyri     Quranic Manuscripts &
(Aga Khan Univ / BL)  (FAST NUCES Islamabad)             (CC BY 4.0 JSON Lines)    Variant Readings
```

---

## 2. External Project Mapping Profiles

### 2.1 Early Islamic Works (islamicworks.vercel.app)
- **Primary Domain:** Physical textual witnesses, papyri, parchments, and epigraphic evidence of the formative period (up to 316 AH / 929 CE).
- **Data Availability:** CC BY 4.0 JSON Lines (`authors.jsonl`, `works.jsonl`, `quran-manuscripts.jsonl`, `work-manuscripts.jsonl`, `evidence.jsonl`).
- **Munasabat Integration Model:**
  - `Early Islamic Works: Author` $\rightarrow$ `scholar:rawi:...` / `entity:person:...`
  - `Early Islamic Works: Work` $\rightarrow$ `work:...` (`SourceWork`)
  - `Early Islamic Works: Manuscript` $\rightarrow$ `witness:manuscript:...` (`ManuscriptWitness`)
  - `Early Islamic Works: Physical Evidence` $\rightarrow$ `evidence:material:...` (`MaterialEvidence`)
- **Key Predicate:**
  - `expression:... -WITNESSED_BY-> witness:manuscript:...`
- **Initial 3-Record Pilot Integration:**
  1. `work:sahih_al_bukhari` mapped to Work record.
  2. Earliest catalogued Bukhari manuscript witness (dated ~359–390 AH) modeled as distinct `ManuscriptWitness`.
  3. *Muwatta PERF 731* (Vienna Austrian National Library papyrus fragment, ~175–190 AH) modeled as `ManuscriptWitness` witnessing a specific chapter expression of Malik's Muwatta.

### 2.2 OpenITI / KITAB Project
- **Primary Domain:** Massive machine-actionable Islamicate digital texts and text reuse detection.
- **Licensing:** CC BY-NC-SA 4.0.
- **Munasabat Integration Model:**
  - Munasabat does **not** ingest or redistribute OpenITI's textual corpus under Apache/CC BY.
  - Munasabat stores persistent OpenITI `BookURI` and `AuthorURI` identifiers in `SourceWork` metadata (`openiti_book_uri: "0256Bukhari.Sahih"`), enabling downstream research tools to resolve primary digital texts on demand.

### 2.3 SemanticTafsir (FAST NUCES Islamabad)
- **Primary Domain:** OWL ontology and RDF knowledge graph for *Tafsir al-Tabari* (591,751 individuals).
- **Munasabat Integration Model:**
  - Munasabat `tafsir:excerpt:tabari:<surah>:<ayah>:<index>` maps to SemanticTafsir commentary paragraph individuals.
  - Munasabat provides an export adapter converting `Assertion` records into SemanticTafsir-compatible RDF triples.

### 2.4 Corpus Coranicum
- **Primary Domain:** Early Quranic manuscripts, scribal variants, and historical Qirāʾāt.
- **Munasabat Integration Model:**
  - Connects Quranic textual realizations and manuscript folios for variant readings.

---

## 3. Standards Export Profiles

| Standard | Export Mechanism | Purpose |
| :--- | :--- | :--- |
| **W3C PROV-O** | JSON-LD context (`@context: "http://www.w3.org/ns/prov"`) | Serializes assertion provenance (Entity, Activity, Agent, wasDerivedFrom, wasAttributedTo) |
| **W3C Web Annotation** | `oa:Annotation` with `TextQuoteSelector` | Precise character-level text quote selections in primary editions |
| **IIIF Presentation API** | `iiif:Canvas` / `iiif:Annotation` | Direct linking to digitized manuscript image folios |
| **CSL-JSON & BibTeX** | Export directory (`exports/csl-json/`, `exports/bibtex/`) | Academic citation management for Zotero, Mendeley, and LaTeX |
