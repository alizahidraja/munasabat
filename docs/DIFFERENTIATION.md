# Munasabat Differentiation & Value Proposition

> **Core Thesis:** Munasabat is not another digital library, search engine, or generic knowledge graph. It is an **open, evidence-centered interoperability protocol and data model for representing how Islamic scholarly knowledge is supported, connected, assessed, and revised.**

---

## 1. Feature-by-Feature Comparison Matrix

| Capability | SemanticTafsir | OpenITI / KITAB | Islam Museum | SemanticHadith | **Munasabat Protocol** |
| :--- | :---: | :---: | :---: | :---: | :---: |
| **Primary Domain** | Tabari Tafsir | Islamicate Digital Texts | Broad Cultural Heritage | Canonical Hadith | **Cross-Corpus Scholarly Interoperability** |
| **First-Class Assertions** | No (Binary RDF triples) | No (Textual files) | Partial (Record connections) | No (Binary RDF triples) | **Yes (Full Assertion objects)** |
| **Decoupled Epistemology** (Evidence vs. Method vs. Status) | No | No | No | No | **Yes (Strict 3-axis separation)** |
| **Multi-Variant Hadith Modeling** (Takhreej) | Partial | Text reuse matching | No | No | **Yes (Report $\rightarrow$ Occurrence $\rightarrow$ Variant)** |
| **Weakest-Link Isnād Apparatus** | No | No | No | No | **Yes (Attributed grades, 'ilal, mutāba'āt)** |
| **Scholarly Disagreement (*Ikhtilāf*)** | No | No | No | No | **Yes (Coexisting assertions via `DISPUTES`)** |
| **Transparent Refused Log** (`/v1/refused`) | No | No | No | No | **Yes (Rejected assertions published with reasons)** |
| **Candidate Identity Abstention** | No | No | No | No | **Yes (Explicit candidate lists, preserves ambiguity)** |
| **OpenAPI 3.1 Keyless Agent Interface** | SPARQL endpoint | Raw text files | REST / GraphQL | SPARQL endpoint | **Yes (Deterministic JSON API + OpenAPI 3.1)** |
| **Offline-First Reference Server** | Triplestore required | Local text files | Cloud service | Triplestore required | **Yes (`python serve.py`, zero runtime network calls)** |

---

## 2. What Munasabat Adds

1. **Epistemic Traceability:** A relationship is never just `Hadith -> EXPLAINS -> Ayah`. It records who asserted it, in which edition, volume, and page, whether it was derived by a human or an algorithm, and whether any classical school contests it.
2. **Preservation of Disagreement (*Ikhtilāf*):** In classical Islam, differing opinions are valid scholarly positions. Munasabat preserves divergent positions side-by-side without flattening them into artificial consensus.
3. **Auditability through Discarded Records:** Following the classical tradition of *Kutub al-Du'afa* and ArchiveGenocide's transparency model, Munasabat publishes its rejected assertions with explicit scholarly rationales.
4. **Clean Decoupling for AI Systems:** Local SLMs and AI agents can consume verified facts from Munasabat without being poisoned by hallucinated links.

---

## 3. Explicit Non-Goals (What Munasabat Does NOT Do)

To stay disciplined, Munasabat explicitly defines what it will **not** recreate:

- **Non-Goal 1: We are NOT re-digitizing text corpora.**  
  OpenITI, Shamela, and Tanzil have already digitized thousands of classical works. Munasabat references their text identifiers and editions rather than building a redundant text repository.
- **Non-Goal 2: We do NOT issue religious edicts (*fatwas*) or resolve theological disputes.**  
  Munasabat documents what classical sources state; it is an academic and investigative research instrument, not a legislative body.
- **Non-Goal 3: We do NOT build an automated conversational chatbot.**  
  AI assistants can query Munasabat via GraphRAG, but Munasabat itself is deterministic knowledge infrastructure, not a conversational generative agent.
- **Non-Goal 4: We do NOT calculate universal scalar "truth scores" for narrations.**  
  Authentication in Hadith is an attributed scholarly assessment by qualified authorities (*Muhaddithin*), not an automated mathematical scalar.
