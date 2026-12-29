# Contributing to Munasabat

Thank you for your interest in contributing to **Munasabat**! We welcome contributions from Islamic studies scholars, academic researchers, digital humanists, and software engineers.

---

## Areas of Contribution

1. **Protocol & Schema (`@munasabat/schema`):** Refining canonical TypeScript/JSON Schema specifications, adding validators, and testing edge cases.
2. **Curated Assertions & Datasets:** Contributing verified relationships with exact classical citations, printed editions, and Arabic excerpts.
3. **Scholarly Peer Review:** Reviewing `PROPOSED` or `SOURCE_CHECKED` assertions to bring them to `SCHOLAR_REVIEWED` status.
4. **Tooling & Ingestion Engine:** Writing idempotent, source-attributed parsers and export adapters (DuckDB, PostgreSQL, Neo4j, JSON-LD).
5. **Research Studio UI:** Improving the interactive visual graph explorer, evidence drawer, and research trail export.

---

## Submitting Assertion Data (The Ingestion Contract)

Every contributed assertion must satisfy the **Munasabat Ingestion Contract**:
- **Valid CURIEs:** Entities must use standardized CURIE identifiers (`quran:...`, `scholar:...`, etc.).
- **Evidence Locators:** Citations must specify source work, edition, volume, page, or stable permalink coordinates. Quoted Arabic text (`passage_text_ar`) is required for primary citations where rights permit; where redistribution rights are restricted, alternative locators (edition folio, hadith number, chapter, or text hashes) must be provided.
- **Printed Edition Metadata:** The source work must specify publisher, year, and pagination scheme (e.g., *Dar al-Tawq al-Najat*).
- **Controlled Vocabulary:** Predicates must match `ONTOLOGY.md`.
- **Honest Derivation Method:**
  - A human specialist directly transcribing and verifying a citation must use `MANUAL_CURATION`.
  - A deterministic citation or chapter parser must use `RULE_BASED_PARSER`.
  - Morphological alignment against classical lexicons must use `MORPHOLOGICAL_ALIGNMENT`.
  - Note: Munasabat canonical data does not accept unverified machine learning output; all assertions must be grounded in primary textual or exegetical citations.

---

## Development Workflow & Developer Certificate of Origin (DCO)

1. Fork the repository on GitHub.
2. Create a feature branch (`git checkout -b feature/musa-khidr-fixtures`).
3. Ensure all JSON fixtures validate cleanly against the canonical schema.
4. Sign off on your commits with `-s` (`git commit -s -m "..."`). By adding a Signed-off-by trailer, you certify to the **Developer Certificate of Origin (DCO) 1.1**:
   > *"By signing off, I certify that the contribution is my original work, or based on open source work with appropriate licenses, and that I have the right to submit it under the project's open licenses."*
5. Open a Pull Request referencing the relevant milestone from `ROADMAP.md`.

---

## Licensing Agreement

By contributing to Munasabat, you agree that:
- Any software code is licensed under the [Apache License 2.0](LICENSE).
- Any schemas or protocol definitions are dedicated to the public domain under [CC0 1.0](https://creativecommons.org/publicdomain/zero/1.0/).
- Any curated metadata or relationship assertions are released under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
