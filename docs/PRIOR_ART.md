# Prior Art & Technical Precedents

> **Document Status:** Normative Reference (Milestone 0)  
> **Scope:** Comprehensive survey of existing Islamic digital humanities initiatives, textual scholarship corpora, and technical standards relevant to the Munasabat Protocol.

---

## 1. Domain-Specific Islamic Knowledge Projects

### 1.1 SemanticTafsir (2026)
- **Reference:** Basharat, A., Kamran, A. B., & Butt, N. A. (2026). *Semantic Enrichment of Hadith Corpus—Knowledge Graph Generation From Islamic Text*. SAGE Journals (Published online November 30, 2026).
- **Institutional Affiliation:** FAST National University of Computer and Emerging Sciences (NUCES), Islamabad, Pakistan.
- **Artifact:** OWL ontology and RDF knowledge graph representing *Jami' al-Bayan* (Tafsir al-Tabari). Contains 32 classes, 37 object properties, 18 data properties, and 591,751 graph individuals.
- **Key Strengths:**
  - Implements a semi-automated pipeline ingesting TEI-encoded classical Tafsir text.
  - Models Quranic verses, commentary paragraphs, embedded hadiths, narrators, and thematic links.
  - Reuses SemanticHadith classes and evaluates competency questions against expert-annotated source text.
- **Gaps & Boundaries:**
  - Designed as a domain ontology for Tabari exegesis; does not model claim-level provenance or conflicting narrator reliability grades (*Jarh wa Ta'deel*).
  - Lacks an explicit epistemology state machine (cannot distinguish an AI-inferred hypothesis from a verified classical citation).
  - Lacks a formal dispute-resolution and non-erasure protocol for *Ikhtilaf*.
- **Munasabat Interoperability:** Munasabat will provide mapping profiles allowing assertions to link directly to SemanticTafsir commentary sections (`tafsir:excerpt:tabari:...`).

### 1.2 SemanticHadith (2023)
- **Reference:** Research initiative modeling Kutub al-Sittah as an RDF knowledge graph using Semantic Web standards.
- **Key Strengths:** Ontological representation of hadith components (Matn, Sanad, Chapter, Book).
- **Gaps & Boundaries:** Uses simplistic binary edges (`Hadith -> hasNarrator -> Narrator`); cannot represent nested narrations, textual variants between transmitters, or weakest-link chain assessment apparatus.
- **Munasabat Interoperability:** Munasabat can export canonical hadith occurrence records into SemanticHadith RDF compatible triples.

### 1.3 OpenITI / KITAB Project
- **Reference:** Savant, S. B. et al., Aga Khan University / British Library / University of Maryland.
- **Artifact:** 10,000+ machine-actionable Islamicate texts, text reuse detection engines (passim), and the mARkdown transcription standard.
- **Licensing:** Creative Commons Attribution-NonCommercial-ShareAlike 4.0 (CC BY-NC-SA 4.0).
- **Key Strengths:**
  - Canonical text URI scheme for Islamic literature (`BookURI`, `AuthorURI`).
  - Rigorous version control for divergent digital digitizations and manuscript witnesses.
- **Munasabat Interoperability:** Munasabat does not reinvent an Islamic digital library; it maps `SourceWork` entities to OpenITI persistent text identifiers.

### 1.4 Corpus Coranicum
- **Reference:** Berlin-Brandenburg Academy of Sciences and Humanities (BBAW).
- **Artifact:** Critical edition of early Quran manuscripts, historical Qira'at (variant readings), intertextual historical traditions, and comprehensive commentary.
- **Key Strengths:** Deep manuscript documentation and variant reading collation.
- **Munasabat Interoperability:** Reference point for variant Quranic readings (*Qira'at*) in Munasabat's textual realization layer.

### 1.5 Quranic Arabic Corpus (QAC)
- **Reference:** Dukes, K. (2011). *The Quranic Arabic Corpus*. University of Leeds.
- **Artifact:** Word-by-word morphological segmentation, POS tagging, syntactic dependency graphs, and a conceptual ontology of Quranic concepts.
- **Licensing:** GPL v3 with explicit non-commercial research restrictions.
- **Munasabat Interoperability:** Quarantined as a restricted `NON_COMMERCIAL_RESEARCH` layer; assertions cite QAC for root and lemma concordance with mandatory source attribution.

### 1.6 Qur'an Gateway
- **Reference:** Research platform for academic Quranic studies providing morphological search, root concordance, phrase association, and manuscript correction tracking.
- **Key Strengths:** Exemplary research studio UX for philological and textual investigation.
### 1.7 Early Islamic Works (islamicworks.vercel.app)
- **Reference:** Chronological library and database of authors, works, manuscripts, and physical epigraphy of the formative period of Islam (to 316 AH / 929 CE).
- **Artifacts:** 377 works, 196 authors, 1,855 Quran manuscripts, 298 manuscripts of Islamic works (hadith, law, tafsir, history), and 174 physical evidence records (inscriptions, coins, tombstones).
- **Licensing:** Catalogue text and metadata released under Creative Commons Attribution 4.0 International (CC BY 4.0) with machine-actionable JSON Lines releases (`authors.jsonl`, `works.jsonl`, `quran-manuscripts.jsonl`, `work-manuscripts.jsonl`, `evidence.jsonl`).
- **Key Strengths:**
  - Source-first bibliographic and manuscript catalog linking classical texts to physical codices, leaves, and papyri (e.g. *Muwatta PERF 731*, Vienna; *Ibn Ishaq Khulafa' Papyrus*, Chicago).
  - Four-tier attestation classification for classical works (Rigorous consensus, Widely accepted, Disputed or later, Attribution rejected).
  - Models physical epigraphic evidence (inscriptions, coins) whose literary source work is unidentified or non-extant.
- **Munasabat Interoperability:** Munasabat directly federates Early Islamic Works' persistent manuscript and epigraphy identifiers into its `ManuscriptWitness` and `MaterialEvidence` entities.

---

## 2. Non-Domain Technical Precedents

### 2.1 Archive Genocide (War Crimes Documentation Network, 2024–2026)
- **Artifact:** Keyless, read-only OpenAPI 3.1 service, self-hostable tiny server (`python serve.py`), WebGL node map, and signed SQLite/CSV distributions documenting 118,000+ events.
- **Core Engineering Principle:**
  > *"No incident was authored by hand, and no coordinate was ever produced by a model — places resolve to OpenStreetMap rows by id, so each point on the map can be checked against its source."*
- **Direct Munasabat Adaptations:**
  - Strict separation of confirmed findings (solid lines, `lead: false`) from investigative leads (dashed lines, `lead: true`).
  - Citation precision ladder (`precision_level: 1..4`, `locator_exact: bool`).
  - Public `/v1/refused` log documenting discarded candidate assertions with explicit reasons.
  - Offline-first runtime architecture with cryptographic manifest verification (`verify.sh`).

### 2.2 Papyri.info
- **Relevance:** Multi-institutional collaborative scholarly editing platform for ancient Greek, Latin, and Coptic papyrological documents with continuous peer review and transparent editorial curation.

### 2.3 Homer Multitext Project (HMT)
- **Relevance:** Exemplary implementation of the CITE/CTS architecture for representing multi-version textual traditions, scholia, and manuscript witnesses without reducing them to a single composite text.

### 2.4 EpiDoc
- **Relevance:** International TEI-based standard for encoding epigraphic and papyrological manuscript witnesses, preserving scribal variants, lacunae, and editorial conjectures.

---

## 3. Applicable International Standards

| Standard / Protocol | Governance / Origin | Function in Munasabat |
| :--- | :--- | :--- |
| **IFLA LRM** | International Federation of Library Associations | 4-tier text hierarchy: Work $\rightarrow$ Expression $\rightarrow$ Manifestation $\rightarrow$ Item |
| **CTS / CITE Architecture** | Homer Multitext / Digital Humanities | Canonical passage citation URNs independent of physical files |
| **TEI P5** | Text Encoding Initiative | Critical apparatus representation for hadith matn variants |
| **W3C PROV-O** | World Wide Web Consortium | Core provenance ontology (Entity, Activity, Agent, Derivation, Attribution) |
| **SKOS / OWL** | World Wide Web Consortium | Controlled concept mapping (`skos:exactMatch`, `skos:closeMatch`) |
| **W3C Web Annotation** | World Wide Web Consortium | Exact text quote selectors and character offsets for citations |
| **IIIF Presentation API** | International Image Interoperability Framework | Direct deep-linking to digitized manuscript folios and pages |
| **SHACL** | World Wide Web Consortium | Structural graph shape constraint validation |
| **FAIR Data Principles** | Force11 / Nature (2016) | Findable, Accessible, Interoperable, Reusable protocol compliance |
| **RO-Crate & DataCite** | RO-Crate Community / DataCite | Self-describing dataset release packaging with DOI attribution |
