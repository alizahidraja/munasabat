# MUNASABAT (مُـنَـاسَـبَـات)

> **The Open Knowledge & Evidence Protocol for Islamic Scholarship and AI.**  
> *Connecting primary texts, scholarly exegesis, transmission chains, historical events, and linguistic roots through first-class, verifiable provenance.*

---

## 1. What is Munasabat?

In classical Islamic sciences, **'Ilm al-Munāsabāt (عِـلْـمُ الْمُـنَـاسَـبَـات)** is the revered discipline of **intratextual structural harmony and contextual coherence within Quranic discourse**—pioneered by classical masters such as Burhan al-Din al-Biqa'i (*Nazm al-Durar fi Tanasub al-Ayat wal-Suwar*), Al-Zarkashi, and Al-Suyuti.

In modern knowledge engineering, a graph is defined by its entities and relationships. Taking inspiration from this rich intellectual heritage, **Munasabat** extends the concept of *Munāsabah* (relational relevance and coherence) into an open-source, vendor-agnostic knowledge protocol and research infrastructure designed to:

1. **Model Islamic texts and traditions as an interconnected, auditable network** (Quran $\leftrightarrow$ Hadith $\leftrightarrow$ Isnads $\leftrightarrow$ Tafsir $\leftrightarrow$ Seerah $\leftrightarrow$ Roots).
2. **Make every relationship a first-class assertion** backed by explicit textual citations, primary editions, and scholarly attestations.
3. **Preserve scholarly disagreement (*Ikhtilaf*)** as first-class data rather than flattening complex traditions into artificial consensus.
4. **Decouple epistemological evidence from computational derivation**, ensuring that machine-generated suggestions never masquerade as verified scholarly facts.
5. **Serve as an open, evidence-backed data layer** for researchers, academic institutions, and next-generation local Small Language Models (SLMs).

---

## 2. Why Munasabat Exists (The Problem)

For 1,400 years, Islamic scholarship produced one of the most rigorously cited, interlinked textual traditions in human history. Yet today:

- **Knowledge is trapped in disconnected silos:** A student reading Surah Al-Kahf in a Quran app has no native way to traverse into Sahih al-Bukhari's *Kitab al-Tafsir*, trace transmission chains back to the Companions, examine classical commentary in Tafsir al-Tabari, and inspect the geographic movements of narrators.
- **Visual exploration without verification:** Many knowledge graph implementations prioritize broad entity connectivity and visual exploration over rigorous source verification. In Islamic scholarship, an unverified citation or anachronistic link destroys academic trust.
- **Relational oversimplification:** Conventional databases frequently flatten relationships into unannotated edges such as `Hadith -RELATED_TO-> Ayah`. This fails researchers: *Why* are they related? Who established this connection? In what classical work, volume, and page? Is the interpretation unanimous or contested?

**Researchers come first. Everyone else benefits from the infrastructure they help us make trustworthy.**

---

## 3. Core Principles

### I. Evidence-First Assertions
A relationship in Munasabat is **not a simple database edge**. It is an independent, auditable record with full provenance:

```
[ Subject ] ------( Assertion Record )------> [ Object ]
                          |
             +------------+------------+
             |                         |
     [ Evidence Bundle ]       [ Provenance Stamp ]
     - Source Work             - Derivation Method
     - Specific Edition        - Review Lifecycle
     - Exact Locator (Vol/P.)  - Contributor Attestation
     - Textual Excerpt         - Scholarly Attestation
```

### II. Decoupled Epistemology
Munasabat strictly decouples three distinct axes:
1. **Evidence Type (What supports the claim?):** Direct Textual Citation, Scholarly Exegesis, Morphological / Lexical Concordance, Historical Chronicle, Chain Transmission.
2. **Derivation Method (How was the link identified?):** Manual Scholarly Curation, Rule-Based Parser, Morphological Dictionary Alignment, LLM Semantic Inference.
3. **Review Status (Who has verified it?):** `PROPOSED` $\rightarrow$ `SOURCE_CHECKED` $\rightarrow$ `SCHOLAR_REVIEWED` $\rightarrow$ `DISPUTED` / `SUPERSEDED`.

An AI-suggested link is labeled `DerivationMethod: LLM_SEMANTIC_INFERENCE` and enters the system as `ReviewStatus: PROPOSED`. It has zero scholarly authority on its own and can be filtered out with a single toggle by researchers seeking strictly classical citations.

### III. Preserving Classical Munāsabāt & Ikhtilāf
- **Intra-Quranic Coherence:** Munasabat dedicates a specialized predicate family (`STRUCTURALLY_COHERENT_WITH`, `SERVES_SURAH_THEME`) to capture classical *munāsabah* in Al-Biqa'i’s precise intratextual sense.
- **Scholarly Disagreement (*Ikhtilaf*):** When classical authorities differ (e.g. whether a narrator is *Thiqah* or *Da'eef*, or whether Al-Khidr was a Prophet or a righteous Wali), Munasabat **never forces a false consensus**. Competing assertions coexist side-by-side with their respective primary source citations.

### IV. Format & Storage Independence
Munasabat is a **protocol and canonical schema**, not a database product. The underlying model is portable (JSON-LD, W3C PROV-O exportable, Parquet) and projects cleanly into analytical and graph backends (DuckDB, LadybugDB, PostgreSQL, Neo4j) without vendor lock-in.

---

## 4. Conceptual Data Architecture

```
+-----------------------------------------------------------------------------------+
|                            LAYER 4: INTERACTION SURFACES                          |
|                                                                                   |
|  [ Research Studio ]     [ Scholar Console ]   [ Local SLM / Agent ]  [ Dev API ] |
|  (Web App for Academics) (Peer-Review Portal)  (GraphRAG + Citations) (GraphQL/REST)|
+-----------------------------------------------------------------------------------+
                                         ^
                                         |
+-----------------------------------------------------------------------------------+
|                         LAYER 3: THE MUNASABAT CORE                               |
|                                                                                   |
|                      FIRST-CLASS EVIDENCE ASSERTIONS                              |
|           [Subject]  ----(Typed Predicate + Evidence Bundle)---->  [Object]       |
|                                                                                   |
|   * Canonical CURIEs                            * Multi-Tradition Metadata        |
|   * Lifecycle: PROPOSED -> SOURCE_CHECKED -> SCHOLAR_REVIEWED -> DISPUTED         |
+-----------------------------------------------------------------------------------+
                                         ^
                                         |
+-----------------------------------------------------------------------------------+
|                        LAYER 2: CANONICAL CANON & ENTITIES                        |
|                                                                                   |
|  [Primary Texts]    [Entities]        [Linguistics]        [Transmission]         |
|  - Surahs & Ayat    - Prophets        - Roots & Lemmas     - Narrators & Scholars |
|  - Hadith Reports   - Sahabah         - POS & Syntax       - Transmission Chains  |
|  - Hadith Occurrences - Historic Events - Semantic Themes  - Narrator Grades      |
|  - Tafsir Works     - Places          - Passages           - Chain Assessments    |
+-----------------------------------------------------------------------------------+
                                         ^
                                         |
+-----------------------------------------------------------------------------------+
|                         LAYER 1: IMMUTABLE SOURCE REGISTRY                        |
|                                                                                   |
|   Classical Arabic Texts | Printed Editions | Biographical Registries | Corpora   |
|   (Each source carries explicit attribution, license terms, and edition hashes)   |
+-----------------------------------------------------------------------------------+
```

---

## 5. The Test Fixture: Musa (AS) & Khidr

Rather than attempting to ingest millions of unreviewed records prematurely, Munasabat is validated against a dense, multi-layered reference corpus: **The Story of Musa and Al-Khidr (Surah Al-Kahf 18:60–82)**.

This pilot exercises the real-world complexity of classical Islamic scholarship:
- **Quranic Anchor:** Surah Al-Kahf, Verses 18:60 to 18:82 (23 Ayat).
- **Hadith Multi-Occurrences & Matn Variants (*Takhreej*):**
  - **Sahih al-Bukhari #74** (*Kitab al-Ilm*): Outer compiler chain terminates at Ibn Abbas; matn embeds dialogue calling upon Ubayy ibn Ka'b.
  - **Sahih al-Bukhari #122** (*Kitab al-Ilm*): Outer compiler chain terminates at Ibn Abbas; matn preserves Sa'id ibn Jubayr's discussion on Nawf al-Bikali.
  - **Sahih al-Bukhari #3401** (*Ahadith al-Anbiya*): The prophetic narrative through Ali ibn al-Madini $\rightarrow$ Sufyan ibn Uyaynah $\rightarrow$ Amr ibn Dinar $\rightarrow$ Sa'id ibn Jubayr $\rightarrow$ Ibn Abbas, embedding Ubayy's report.
  - **Sahih al-Bukhari #4725** (*Kitab al-Tafsir*): Verse-by-verse exegesis through Al-Humaydi $\rightarrow$ Sufyan $\rightarrow$ Amr $\rightarrow$ Sa'id $\rightarrow$ Ibn Abbas.
  - **Sahih al-Bukhari #4726** (*Kitab al-Tafsir*): Transmission via Ibn Jurayj explicitly branching between Amr ibn Dinar and Ya'la ibn Muslim.
  - **Sahih al-Bukhari #4727** (*Kitab al-Tafsir*): Parallel transmission through Qutaybah ibn Sa'id $\rightarrow$ Sufyan $\rightarrow$ Amr $\rightarrow$ Sa'id $\rightarrow$ Ibn Abbas (noting chapter heading references 18:103).
- **Narrator & Chain Evaluation:** Profiles for the transmitters with teacher-student lineages and explicit *Jarh wa Ta'deel* grades citing classical authorities.
- **Classical Exegesis:** Exegetical passages from *Jami' al-Bayan* (Al-Tabari) and *Tafsir al-Jalalayn*.
- **Linguistic Concordance:** Arabic roots such as `ح-و-ت` (the fish), `ص-خ-ر` (the rock), `س-ف-ن` (the ship), and `خ-ر-ق` (to scuttle).

---

## 6. Phased Roadmap

| Phase | Milestone | Deliverable & Acceptance Gate |
| :--- | :--- | :--- |
| **Phase 0** | **The Protocol Spec** | Canonical JSON Schema, assertion ontology, provenance standard, and Rights Decision Record. *(Status: Drafted — Validation Pending)* |
| **Phase 1** | **Musa & Khidr Reference Slice** | Reference dataset fixture covering 18:60–82, 6 Bukhari occurrences (#74, #122, #3401, #4725, #4726, #4727), Isnads, and Tafsir with traceable source references and documented review status. |
| **Phase 2** | **Munasabat Research Studio** | Standalone interactive research workspace featuring progressive graph traversal, composable research lenses, evidence drawer, and citation export. |
| **Phase 3** | **Scholarly Validation** | Academic evaluation with Islamic studies researchers and source audits to verify citation accuracy and task completion. |
| **Phase 4** | **Scalable Ingestion Pipeline** | Idempotent, source-attributed ingestion engine expanding across canonical Hadith collections and Quranic narrative arcs. |
| **Phase 5** | **Ecosystem & AI Benchmarks** | Public APIs, GraphRAG retrieval adapters for local SLMs, and an Islamic Factuality & Citation Evaluation Benchmark. |

---
## 7. Documentation & Architecture Reference

All architectural specifications, governance policies, and research foundations are maintained in [`docs/`](docs/):

| Document | Purpose & Scope |
| :--- | :--- |
| [**`docs/SPEC.md`**](docs/SPEC.md) | Canonical Munasabat Protocol v0.2, IFLA LRM hierarchy, and TypeScript interfaces |
| [**`docs/ONTOLOGY.md`**](docs/ONTOLOGY.md) | Entity classes, controlled predicates, domain/range contracts, and inverse relations |
| [**`docs/COMPETENCY_QUESTIONS.md`**](docs/COMPETENCY_QUESTIONS.md) | The 10 formal research acceptance questions (CQ01–CQ10) for the Musa–Khidr workflow |
| [**`docs/DATA_GOVERNANCE.md`**](docs/DATA_GOVERNANCE.md) | Dual-axis verification and Ikhtilāf governance, reviewer accountability, and ML policy |
| [**`docs/SOURCES.md`**](docs/SOURCES.md) | Rights Decision Records, licensing matrix, and source manifest schemas |
| [**`docs/PRIOR_ART.md`**](docs/PRIOR_ART.md) | Survey of SemanticTafsir, OpenITI, Early Islamic Works, Corpus Coranicum, and standards |
| [**`docs/DIFFERENTIATION.md`**](docs/DIFFERENTIATION.md) | Core value proposition, feature comparison matrix, and explicit non-goals |
| [**`docs/INTEROPERABILITY.md`**](docs/INTEROPERABILITY.md) | Federation architecture with external Islamic and DH corpora |
| [**`docs/ROADMAP.md`**](docs/ROADMAP.md) | Detailed 6-phase implementation plan and exit gates |

---


## 8. Licensing & Attribution

Munasabat implements strict per-component rights governance:
- **Codebase & Tooling:** [Apache License 2.0](LICENSE)
- **Protocol Specifications & Canonical Schemas:** [Creative Commons Zero (CC0 1.0)](https://creativecommons.org/publicdomain/zero/1.0/)
- **Curated Relational Metadata & Assertions:** [Creative Commons Attribution 4.0 (CC BY 4.0)](https://creativecommons.org/licenses/by/4.0/)
- **Third-Party Corpora & Annotations:** Retain their respective research licenses (e.g. QAC non-commercial research terms) and are maintained in quarantined, source-attributed layers as documented in our [Sources & Rights Manifest](docs/SOURCES.md).

---

*Part of the [Islam & AI](https://islamandai.com) open knowledge initiative.*
