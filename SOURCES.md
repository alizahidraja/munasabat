# Munasabat Sources & Rights Manifest

> **Guiding Principle:** Every primary text, translation, morphological corpus, and biographical dictionary retains its original attribution and licensing terms. Munasabat asserts rights only over its original curated metadata, protocol schemas, and engine codebase.

---

## 1. Licensing Architecture & Multi-Layer Governance

To prevent licensing conflicts between permissive code and restricted corpora, Munasabat implements **multi-layer licensing**:

```
+----------------------------------------------------------------------------------+
| LAYER A: Codebase & Engine (Apache-2.0)                                          |
| Python SDK, ingestion parsers, validator schemas, studio UI                      |
+----------------------------------------------------------------------------------+
| LAYER B: Protocol Specifications & Ontologies (CC0 1.0 Universal)                |
| Canonical CURIE schemas, predicate definitions, assertion data model             |
+----------------------------------------------------------------------------------+
| LAYER C: Curated Assertion Graph & Metadata (CC BY 4.0)                          |
| Original relationship assertions, citation locators, review audit logs           |
+----------------------------------------------------------------------------------+
| LAYER D: Quarantined Research Corpora (Per-Source Terms)                         |
| - Quranic Arabic Corpus (GPL + Non-Commercial Research Restriction)              |
| - Tanzil Quranic Text (CC BY 3.0 with Verbatim Preservation & Attribution)       |
| - Sanadset 650K Hadith Dataset (CC BY 4.0 - DOI: 10.17632/5xth87zwb5.5)          |
| - Kaggle Rawis Biographical Registry (Independent Research Layer)                |
| - Classical Arabic Heritage Texts (Classical Works; modern editions cited)       |
| - Third-Party Modern Translations (Copyright of respective publishers)           |
+----------------------------------------------------------------------------------+
```

---

## 2. Rights Decision Records (RDR)

### RDR-001: Quranic Arabic Corpus (QAC)
- **Source:** University of Leeds (Dr. Kais Dukes), Version 0.4.
- **License Terms:** Distributed under the GNU General Public License with explicit research download conditions:
  > *"The data is made available for research purposes on condition that you do not use the data for commercial purposes... permission is granted to copy and distribute verbatim copies of this file, but changing it is not allowed."*
- **Rights Determination:**
  - QAC morphological annotations (roots, lemmas, POS tags) **cannot** be licensed under CC BY 4.0 or Apache-2.0.
  - QAC annotations are maintained in a quarantined `NON_COMMERCIAL_RESEARCH` data layer (`license_metadata: "GPL_NC_RESTRICTED"`).
  - Any assertion whose relationship depends on QAC annotations is dual-scoped: the assertion schema metadata is CC BY 4.0, but its morphological payload carries `license_metadata: "GPL_NC_RESTRICTED"`.
  - Downstream commercial AI training exports must filter out QAC-derived payloads unless explicit commercial licensing is obtained from the maintainer.
  - Required Attribution: `Dukes, K. (2011). The Quranic Arabic Corpus. University of Leeds.`

### RDR-002: Tanzil Quranic Text
- **Source:** Tanzil Project (tanzil.net).
- **License:** Creative Commons Attribution 3.0 (CC BY 3.0).
- **Conditions:** Text must be preserved verbatim without modification; proper credit and a direct link to Tanzil must be provided.
- **Rights Determination:** Fully compatible with Munasabat's open data layers provided the text is unmodified and Tanzil attribution is preserved.

### RDR-003: Classical Hadith Collections (Kutub al-Sittah)
- **Classical Arabic Heritage Text:** The historical intellectual content of the 9th-century classical works is public domain. Citations reference standard printed editions (e.g. *Dar al-Tawq al-Najat* 1422 AH, ed. Muhammad Zuhayr al-Nasir).
- **Modern Editions & Digital Transcriptions:** Modern typography, notes, and digital transcriptions may carry separate rights. Munasabat records edition provenance (`edition_id`, `pagination_scheme`) without asserting blanket public domain status over third-party proprietary digital databases.
- **Modern Translations:** Proprietary copyrights are held by their respective publishers (e.g. Darussalam). Canonical evidence in Munasabat is anchored strictly to verified Arabic text and citation coordinates.

### RDR-004: Classical Exegesis (Tafsir al-Tabari, Al-Jalalayn, Ibn Kathir)
- **Classical Arabic Text:** Public domain historical heritage, anchored to scholarly editions (e.g. *Dar Hajar* for Tabari, ed. Dr. Abdullah al-Turki; *Dar al-Hadith* for Ibn Kathir).
- **Modern Translations:** Copyrighted scholarly translations (e.g. Oxford University Press translation of Tabari by Cooper/Madelung/Jones) are not redistributed. Citations provide Arabic passages, volume/page locators, and scholarly metadata.

### RDR-005: Sanadset 650K Hadith Narrations
- **Source:** Mendeley Data, Version 5 (2024).
- **Persistent Identifier:** DOI: `10.17632/5xth87zwb5.5`
- **Authors:** Mohammed Mghari, Omar Bouras, and Abdelaaziz El Hibaoui.
- **License:** Creative Commons Attribution 4.0 International (CC BY 4.0).
- **Coverage:** 650,987 hadith records across 957 classical books with parsed `<SANAD>` and `<MATN>` tags.
- **Rights Determination:** Fully redistributable and adaptable under CC BY 4.0 with attribution to Mghari et al. (2024).

### RDR-006: Kaggle Rawis Biographical Registry
- **Source:** Independent narrator registry derived from classical biographical dictionaries (*Taqrib al-Tahdhib*, *Tahdhib al-Kamal*, *Mizan al-I'tidal*).
- **Coverage:** 24,028 narrator profiles with birth/death years, locations, and teacher/student linkages.
- **Status:** Evaluated as an independent research layer distinct from Sanadset; biographical assertions must cite the classical biographical authority (*Ibn Hajar*, *Al-Mizzi*, *Al-Dhahabi*).

---

## 3. Machine-Readable Source Manifest Schema

Every ingested source collection must provide a manifest matching this schema:

```json
{
  "source_id": "source:sanadset:v5",
  "source_name": "Sanadset 650K Data on Hadith Narrators",
  "source_url": "https://data.mendeley.com/datasets/5xth87zwb5/5",
  "version": "5.0",
  "doi": "10.17632/5xth87zwb5.5",
  "authors": ["Mohammed Mghari", "Omar Bouras", "Abdelaaziz El Hibaoui"],
  "license": "CC-BY-4.0",
  "redistribution": "ALLOWED",
  "modification": "ALLOWED",
  "commercial_use": "ALLOWED",
  "ai_training": "ALLOWED",
  "attribution_required": true,
  "attribution_statement": "Mghari, M., Bouras, O., & El Hibaoui, A. (2024). Sanadset: 650K Data on Hadith Narrators. Mendeley Data, V5, doi: 10.17632/5xth87zwb5.5"
}
```
