# MUNASABAT Data Source Register

**Version:** 0.1  
**Prepared:** 30 December 2026  
**Purpose:** Discovery and acquisition register for the Arabic/English research preview, beginning with the Musa–Khidr Takhreej workflow.

> This is a source-discovery register, not a declaration that every listed resource is reusable. A website/API being accessible, a repository having an MIT licence, or a dataset page displaying CC BY does **not** automatically clear every underlying text, translation, scan, image, annotation, or embedded third-party collection. Rights must be recorded at the resource/file/record level where needed.

## 1. Operating rules for the coding agent

1. **Do not download everything.** First inspect source manifests, schemas, API docs, licence files and sample records. Build a small source inventory, then acquire only the sources needed for the pilot.
2. **Keep source layers separate.** Never overwrite original/source files with normalised data. Keep raw snapshots immutable and make derived records in a separate layer.
3. **Never merge records by a bare Hadith number.** A Hadith reference must include collection, source namespace, numbering scheme, work/chapter where available, edition/version and source locator/URL.
4. **Preserve every candidate match.** Do not store matches in a dictionary keyed only by `hadith_no`; multiple rows or numbering schemes may collide.
5. **No automatic scholarly grades.** A dataset grade, chain score, model score or source count is not a MUNASABAT scholarly judgement. Preserve the original attribution and wording.
6. **No automatic identity merge.** Preserve narrator mentions, candidate identities, match evidence and abstentions separately.
7. **No automatic corroboration tier.** Two records may copy one source or share a transmitter. Store dependencies and sources; do not compute A–E authenticity labels from counts.
8. **Never label a chain `MUTTASIL` solely from date/geographic overlap.** That establishes, at most, compatibility/possibility. Store the actual route, transmission formula and source attestation; scholarly continuity evaluation is separate.
9. **Check rights before storing or redistributing text.** For translations and modern editions, check the actual provider/resource terms. Record API terms separately from dataset licence terms.
10. **Hash source snapshots and record versions.** A checksum supports integrity/reproducibility; it does not establish authenticity.

## 2. Rights-status vocabulary

Use these values in `source_register.json`:

- `CLEARED_FOR_STATED_USE`: the specific resource's stated licence/terms appear to permit the intended use; still keep attribution and conditions.
- `RESTRICTED`: use only within stated restrictions; keep in a segregated layer.
- `PERMISSION_REQUIRED`: query/API or content use needs approval, or commercial/redistribution permission is unclear.
- `UNKNOWN`: licence or underlying rights were not established; do not redistribute or ingest into a public release.
- `REFERENCE_ONLY`: use for human lookup/cross-checking, not bulk ingestion or republication.
- `TOOL_NOT_DATA`: useful software/library, not a text dataset.

Always separate these fields: `code_license`, `dataset_license`, `underlying_text_license`, `translation_license`, `image_license`, `api_terms`.

## 3. First acquisition wave — do these first

These sources give the pilot a realistic Arabic/English base without pulling in every corpus at once.

| Priority | Source | Language(s) | What it is useful for | Access / format | Initial rights posture |
|---|---|---|---|---|---|
| P0 | Existing local Quran/Hadith/Kaggle files (`data/quran/`, `data/hadith/`) | Arabic + English (varies) | Reproduce current audit; inspect exact source lineage, schemas, IDs, duplicates, number systems and row-level origins. | Already downloaded; CSV; inspect every file and upstream dataset card. | `UNKNOWN` until each upstream source and its terms are mapped. Do not treat Kaggle as a licence. |
| P0 | [Tanzil downloads](https://tanzil.net/pub/download/index.php) | Arabic Quran; translations may be separately available | Frozen Arabic Quran text reference. Preserve the chosen Tanzil text verbatim; use stable verse references. | Downloaded text formats. | `RESTRICTED`: Tanzil's terms require verbatim preservation, attribution and link; do not modify the supplied text. |
| P0 | [Quranic Universal Library (QUL)](https://qul.tarteel.ai/) — [resources](https://qul.tarteel.ai/resources), [docs](https://qul.tarteel.ai/docs/getting-started), [FAQ](https://qul.tarteel.ai/faq) | Arabic + English + many other languages | Resource discovery for Quran scripts, translations, tafsir, morphology, metadata, word/ayah resources. JSON and SQLite. | Download-first platform; inspect the catalogue/manifest and each resource's own licence. | Resource-specific. `CLEARED_FOR_STATED_USE` only after checking that resource's licence; otherwise `PERMISSION_REQUIRED`/`UNKNOWN`. QUL says there is no general blanket licence. |
| P0 | [QuranEnc API](https://quranenc.com/en/home/api/) | Arabic + English + many translations | Selected Quran translations and verse-level text for bilingual presentation/cross-checking. | REST API; surah/ayah endpoints. | `RESTRICTED`: preserve text as supplied, keep translator/source attribution and comply with QuranEnc's reuse conditions. |
| P0 | [Sunnah.com](https://sunnah.com/) — [developer/API info](https://sunnah.com/developers) | Arabic + English | Cross-check exact Hadith pages, collection/chapter labels, current numbering and text; API where approved. | Website and partial API; request API access/key. | `REFERENCE_ONLY` / `PERMISSION_REQUIRED` for bulk or republication. API does not represent an unrestricted bulk dump. |
| P0 | [Open Hadith Data](https://github.com/Jaguar16/open-hadith-data) | Arabic + English (dataset claims bilingual) | Structured pilot comparison; individual records, collection labels, Arabic/English fields, separated isnad/matn where available; SQLite/JSON/CSV. | GitHub release; inspect pinned release and `DATA_LICENSE.md`. | Dataset/code terms must be separated. English material sourced from other publishers may have separate rights; verify before public reuse. Treat as prototype/comparison until row-level source/rights audit. |
| P0 | [HadeethEnc](https://hadeethenc.com/en/home) — [API docs](https://hadeethenc.com/en/home/api) | Arabic + English + other languages | Selected Hadith, translations, explanations, topical content and source citations. | Free REST JSON API, query-oriented. | `RESTRICTED`: retain attribution and text integrity; not a complete canonical Hadith dump. Follow API/content terms. |
| P0 | [Tafsir API](https://github.com/spa5k/tafsir_api) | Arabic + English + Urdu + other languages | Discover and inspect ayah-linked tafsir editions; useful for prototyping source-specific Tafsir retrieval. | Static JSON/CDN; pin a release, inspect `editions.json`, known issues and text licences. | Repository code is MIT, **but individual Tafsir texts have separate terms**. Some are non-commercial or require attribution/permission. Do not infer text rights from MIT. |
| P0 | [Early Islamic Works open dataset](https://islamicworks.vercel.app/dataset) | Primarily Arabic/English metadata | Authors, early works, Quran manuscripts, manuscript witnesses, physical evidence; JSONL with record IDs and source lists. | Public JSONL files and `dataset/index.json` manifest. | Catalogue data states CC BY 4.0; cite the dataset. Images/third-party texts excluded and retain their own rights. |
| P0 | [Sanadset 650K v5](https://data.mendeley.com/datasets/5xth87zwb5/5) | Arabic | Large Arabic Hadith/NLP corpus for parsing, chain extraction experiments and comparison. | Mendeley download; 650,986 records from 926 historical Arabic books. DOI `10.17632/5xth87zwb5.5`. | Dataset record states CC BY 4.0; attribute Mohammed Mghari, Omar Bouras and Abdelaaziz El Hibaoui. Do not treat automatically-derived labels as scholarly verdicts. |

## 4. Quran, translation, morphology and Quranic relations

| Source | Language(s) | Use | Access | Rights / caveat |
|---|---|---|---|---|
| [Quran Foundation APIs](https://api-docs.quran.foundation/) | Arabic + English + many translations | Maintained Quran text, translations, Tafsir, search and recitations. Best for authorized application integration. | Developer Console / API application. | Respect source-specific content rights and API terms; not a general permission to bulk redistribute all content. |
| [Quran Gallery developer resources](https://qurangallery.com/quran/developers) | Arabic + 154 translations / 23 Tafsirs claimed by project | Static JSON, Quran scripts, per-word and mushaf layout metadata; potentially useful coverage source. | `https://cfp-quran.qurangallerystatic.com/v1` and its `index.json`. | Check the licence attached to each resource in the index before using or redistributing. Do not assume all resources share one licence. |
| [Quranics downloads](https://quranics.net/en/downloads.html) | Arabic, English, Urdu, Indonesian | Research data: per-verse/per-word datasets, Tafsir comparisons, cross-verse references across 16 classical Tafsirs, story alignments and analysis scripts. Very relevant as a comparison/benchmark source. | Versioned research ZIP/CSV/JSON packages; page lists v5 2026-11-25. | Project's own columns/scripts/results say CC BY 4.0, but underlying Tanzil and QAC-derived content keeps its own terms. Treat interpretive/analytic outputs as research claims to independently evaluate, not authoritative annotations. |
| [Quranic Arabic Corpus](https://corpus.quran.com/) — [download](https://corpus.quran.com/download/) | Arabic | Quran morphology, POS, syntax/treebank and semantic ontology. | Download files and website. | `RESTRICTED` pending clarification: download notice says GNU/verbatim/no changes; FAQ describes non-commercial research conditions. Do not modify/repackage or include in commercial exports without written permission. |
| [Qabas Arabic lexicon](https://sina.birzeit.edu/qabas) — [2024 paper](https://aclanthology.org/2024.lrec-main.1170/) | Arabic | Lemma/lexicon graph connecting ~58K lemmas with many lexicons and morphologically annotated corpora. Useful for lexical alignment, not a religious authority. | Website, tools/downloads; separate [SinaLab resources](https://sina.birzeit.edu/resources/). | **Licence discrepancy to resolve:** paper/news calls it open-source, but current resource catalogue lists Qabas CC BY-ND 4.0. Do not adapt or redistribute the downloaded lexicon until the exact resource licence is confirmed in writing. |
| [Arabic Ontology / Arabic WordNet (SinaLab)](https://ontology.birzeit.edu/) | Arabic | Concept/sense relations and controlled vocabulary; useful external lexical concept mapping. | Web service / ontology download; access may require API key. | Resource catalogue lists Arabic Ontology CC BY 4.0; verify current resource metadata. |
| [CAMeL Tools](https://camel-tools.readthedocs.io/) | Arabic | Morphological analysis, tokenisation, NER, dialect tools; use as a computational tool to propose analyses, not as an authoritative classical dictionary. | Python package and models. | Toolkit is MIT; models/resources may have separate licences. `TOOL_NOT_DATA`. |
| [Arabic WordNet / Open Multilingual WordNet](https://omwn.org/) | Arabic + multilingual | General lexical-sense relationships and cross-language alignment. | WordNet datasets. | Some Arabic WordNet materials are CC BY-SA 3.0; check exact release and share-alike implications. Not Quran-specific. |
| [Quran–Hadith and Quran–Quran datasets (LREC 2022)](https://github.com/ShathaTm/Quran_Hadith_Datasets) | Arabic + English elements | 310 Quran–Hadith related/unrelated pairs; Quran–Quran relatedness sets; Arabic Tafsir material and five English translation pair sets. Useful for relation-retrieval/evaluation experiments, not primary-source data. | CSV files and linked paper in repository. | Licence not clearly specified in the repository README; check individual files/underlying source text and ask authors before reuse. |

## 5. Hadith, isnad, matn, narrator and grading resources

| Source | Language(s) | Use | Access | Rights / caveat |
|---|---|---|---|---|
| [Al-Jāmiʿ — Hadith Knowledge Graph](https://huggingface.co/datasets/emadjumaah/hadith-kg) — [project code](https://github.com/emadjumaah/hadith) | Arabic | High-value comparison/benchmark candidate: dataset card claims 715,790 Hadith, 425 collections, 577,024 chains, ~49,819 narrator biographies and 127,863 jarh-wa-ta'dil statements. SQLite. | Hugging Face files; inspect the `meta` table, README and `DATA_REPORT.md` first. | HF page declares CC BY 4.0. Dataset card itself warns that some narrator records are stubs and some meaning-group counts are legacy values to recompute. Do not treat it as ground truth; audit upstream text provenance and source rights. |
| [SemanticHadith v2 ontology](https://github.com/A-Kamran/SemanticHadith-V2) and [SemanticHadith Knowledge Graph](https://github.com/A-Kamran/SemanticHadithKG) | Arabic / structured graph | Existing ontology and RDF graph for Hadith collections; study identifiers, modelling, competency questions and SPARQL. | GitHub OWL/RDF releases and SPARQL resources. | Ontology licence metadata indicates CC BY-SA 4.0; check the RDF data and embedded source-text licences separately. Interoperate; do not simply copy. |
| [SemanticTafsir](https://github.com/A-Kamran/SemanticTafsir) — [paper](https://journals.sagepub.com/doi/10.1177/22104968261500248) | Arabic + linked structured data | Tabari-based ontology/graph including Quranic verses, Hadith, narrators, themes and locations. Highest-priority collaboration/interoperability candidate. | OWL/Turtle, graph and SPARQL endpoint described in paper. | Check ontology, graph and embedded text licences separately. Preserve source attribution and original identifiers. |
| [Thaqalayn API](https://api.thaqalayn.com/) — [developer docs](https://thaqalayn.net/developers) | Arabic + English + Urdu | Imami/Twelver Shia Hadith, sanad, matn, gradings and commentary; useful for multi-tradition representation and comparison. | REST API, API key. | Thaqalayn states CC BY 4.0 for its structured scholarly data; preserve attribution and original source/grader attribution. Verify per-resource exceptions. Do not generalise this corpus to all Shia traditions. |
| [Dorar / Al-Durar Al-Saniyyah](https://dorar.net/) — [API services](https://dorar.net/services) | Arabic + English resources | Hadith search, grading, narrator/Tafsir and scholarly lookup; useful as a reference cross-check. | API requires request/approval. | `PERMISSION_REQUIRED`: terms restrict approved-app use, attribution and source-link display; no bulk scraping, full-database storage, republication or derivative API. Keep query-only unless written permission says otherwise. |
| [Sunnah.com](https://sunnah.com/) — [API information](https://sunnah.com/developers) | Arabic + English | Public reference interface for canonical collections; pilot cross-checking of exact text and numbering. | Website; API access/key by request; API only covers part of the site's data. | `REFERENCE_ONLY` / `PERMISSION_REQUIRED` for bulk text reuse. Do not treat website availability as an open data licence. |
| [LK-Hadith Corpus](https://github.com/ShathaTm/LK-Hadith-Corpus) | Arabic + English | 39,038 annotated Hadith from the six canonical collections, with separate Arabic/English Hadith, isnad, matn and grade columns. The project says the Bukhari folder was manually checked; other collection segmentation was automated and reported at 92% accuracy. Useful for bilingual parsing tests, not a gold-standard corpus across all books. | GitHub repository; CSV files and `starter.py`. | Licence not clearly stated in the repository material reviewed. `UNKNOWN`; contact the author before reuse or redistribution. |
| [Jaguar16 Open Hadith Data](https://github.com/Jaguar16/open-hadith-data) | Arabic + English | 46,891 records across 17 collections in SQLite/JSON/CSV; developer-friendly data for pipeline testing. | Pinned GitHub release; read `DATA_LICENSE.md` and source docs. | The project claims an open structured dataset, but translations may originate from Sunnah.com and retain separate terms. Audit each field and collection before redistribution. |
| [Hugging Face six-book bilingual Hadith dataset](https://huggingface.co/datasets/meeAtif/hadith_datasets) | Arabic + English | Convenient CSV/JSON with collection/chapter, grade and Sunnah.com references. Good for comparison only. | Hugging Face dataset. | Licence/source provenance not established in this audit. `UNKNOWN`; do not redistribute until clarified. |
| [AR-Sanad 280K paper](https://www.mdpi.com/2078-2489/13/2/55) | Arabic | Research on narrator entity linking; includes artificial chains and evaluation insights. Useful for test design and identity-resolution caution. | Paper and any author-linked code/data. | Do not confuse synthetic training examples with historical transmission evidence. Check dataset licence and access separately. |
| [Rijāl al-Hadith / Taqrib search](https://thehadith.co.uk/) | English (from Arabic source) | Search/reference for narrator biographies and Taqrib al-Tahdhib entries. | Website and apps. | Proprietary conversion/database; no blanket open licence established. `REFERENCE_ONLY`; do not scrape or republish. |
| [Maktaba Shamela](https://shamela.ws/) | Primarily Arabic | Discovery and manual reference for classical Hadith, Rijal, Tafsir, fiqh and history works. | Website and downloadable library/app. | No blanket licence for the entire library. Each work/digitisation/version must be evaluated individually; no bulk redistribution assumption. |
| [Maktabati / Shamela-v2](https://huggingface.co/datasets/Maktabati/shamela-v2) | Arabic | Retrieval-oriented corpus/index with separately represented Hadith entries, footnotes and search indexes across 774 books; useful for search/benchmark exploration, not as MUNASABAT's canonical data layer. | Hugging Face dataset and companion tools. | Dataset card displays CC BY 4.0 for the released dataset, but underlying Shamela text provenance and rights need a separate audit. Do not assume every underlying book can be redistributed or used for AI training. |
| [Sanadset 650K v5](https://data.mendeley.com/datasets/5xth87zwb5/5) | Arabic | NLP and chain-extraction source collection; large-scale examples from hundreds of books. | Mendeley dataset. | CC BY 4.0 dataset record; retain authors/DOI. Validate the text and source references before using examples as canonical evidence. |

## 6. Tafsir and classical Arabic text corpora

| Source | Language(s) | Use | Access | Rights / caveat |
|---|---|---|---|---|
| [OpenITI / KITAB](https://kitab-project.org/) — [corpus](https://kitab-project.org/corpus/about) — [documentation](https://openiti.org/documentation/) | Mainly Arabic; some Persian and other Arabic-script texts | Large versioned corpus with book/author/version metadata, mARkdown, manuscript subcorpus and CTS-like identifiers. Particularly useful for Tabari, Jalalayn and classical works where present. | GitHub working repos and versioned Zenodo releases. | OpenITI release licence is CC BY-NC-SA 4.0. Non-commercial/share-alike constraints matter. Cite the exact text URI, release and version. Do not place into a CC BY 4.0 or commercial export by default. |
| [Tafsir API](https://github.com/spa5k/tafsir_api) | Arabic + English + Urdu + other languages | 155 listed Tafsir editions; convenient per-ayah static JSON. | `editions.json`, surah and ayah JSON on CDN; pin release tag. | MIT applies to code, not automatically to text. The repo's own `Text licenses` and `Known data issues` sections must be read for every selected edition. Some non-commercial, some require credit/permission; avoid blanket bulk ingestion. |
| [QUL Tafsir resources](https://qul.tarteel.ai/resources/tafsir) | Arabic + English + other languages | Resource-level Tafsir collection with per-resource metadata and downloads. | JSON/SQLite downloads. | Per-resource licence. QUL does not provide Hadith corpora at present according to FAQ. |
| [Altafsir](https://www.altafsir.com/) | Arabic + English + other languages | Research reference for multiple classical Tafsir and Asbab al-Nuzul works. | Website. | Rights vary by text/translation; use as lookup unless specific rights are confirmed. |
| [Quranpedia dumps](https://quranpedia.net/dumps/) | Arabic | Arabic Tafsir and Quran-related text dumps; some Tafsir API editions source from here. | Downloads. | The Tafsir API points to terms requiring attribution/version citation for republished datasets; inspect Quranpedia's current terms for each dump. |
| [Maktaba Shamela](https://shamela.ws/) | Arabic | Discover and manually inspect classical source works and editions. | Web/app library. | Copyright and digitisation rights vary; no blanket bulk-reuse licence. |

## 7. Manuscripts, works, physical evidence and bibliographic metadata

| Source | Language(s) | Use | Access | Rights / caveat |
|---|---|---|---|---|
| [Early Islamic Works dataset](https://islamicworks.vercel.app/dataset) | Arabic/English metadata | Authors, works, Quran manuscripts, manuscript witnesses of Islamic works, physical evidence; ideal external source for author/work/witness metadata. | JSONL + manifest. | CC BY 4.0 for catalogue data. Images and third-party text are not included and retain their own licences. |
| [Corpus Coranicum](https://corpuscoranicum.de/en) | Arabic + scholarly multilingual metadata | Quran manuscripts, textual variants/readings, intertexts, commentary and manuscript witness data. | Online research databases; inspect exports and per-item image rights. | Project database metadata may be openly reusable with attribution as stated by project; manuscript facsimiles/images retain item-specific rights. |
| [OpenITI MSS subcorpus](https://github.com/OpenITI/MSS) | Arabic and Arabic-script manuscript materials | Transcriptions, physical manuscript records, institutional locations, multiple transcriptions and CTS-like IDs. | GitHub repository and documentation. | OpenITI CC BY-NC-SA 4.0 release terms; source-specific rights still matter. |
| [Fihrist](https://fihrist.org.uk/) | Arabic, Persian, Ottoman Turkish and other catalogue languages | Union catalogue of Islamic manuscripts in UK collections; TEI/XML discovery and catalogue metadata. | Web catalogue and linked TEI/GitHub records where available. | Not a single fully open manuscript-image corpus. Check each record, underlying library and export terms. |
| [Al-Furqan Islamic Heritage Foundation](https://al-furqan.com/) | Arabic + multilingual metadata | Manuscript and Islamic heritage catalogue discovery; useful for finding holding institutions and bibliographic evidence. | Digital Library / catalogue. | No blanket bulk-data licence established. `REFERENCE_ONLY` pending permission. |
| [Qatar Digital Library](https://www.qdl.qa/) | Arabic + English | Manuscripts, maps, archives and contextual records; useful historical/geographic source discovery. | Item-based online catalogue and image viewers. | Rights are item-specific (public domain, CC, Qatar Digital Library, or third-party). Inspect each item's rights statement. |
| [Princeton Islamic manuscripts](https://dpul.princeton.edu/islamicmss) | Arabic, Persian, Ottoman Turkish and others | Manuscript metadata and selected digitised collections. | Digital PUL catalogue and image access. | Item-level image and metadata terms; no assumption that all images are reusable. |
| [IIIF collections and manifests](https://iiif.io/) | Language-independent metadata; manuscript contents vary | Standard way to refer to pages/canvases/regions and images across libraries. | Manifest URLs from participating repositories. | IIIF is an interoperability standard, not a licence. Follow the hosting library's rights statement. |

## 8. Places, people and general authority files

| Source | Use | Access | Rights / caveat |
|---|---|---|---|
| [Wikidata](https://www.wikidata.org/) | External authority IDs and cross-links for people, places, works and organisations. | SPARQL/API/dumps. | Structured data CC0. Not an authority for Islamic scholarly truth; preserve references and use candidate mappings rather than force identity equivalence. |
| [Pleiades](https://pleiades.stoa.org/) | Ancient geography, alternate place names and spatial identifiers. | API/data downloads. | Data CC BY 3.0. Coverage is mainly ancient Mediterranean/near eastern; check chronological/geographic fit. |
| [VIAF](https://viaf.org/) | Library authority records for author identity disambiguation. | Search/API/data. | Terms and source contributions vary; use as authority discovery, not as definitive historical identity. |
| [WorldCat](https://www.worldcat.org/) | Edition and library-holding discovery; OpenITI YAML sometimes points to WorldCat records. | Web search/catalogue. | Do not scrape/repackage catalogue data without checking terms. |

## 9. Research benchmarks and NLP-only resources

| Source | Use | Language(s) | Rights / caveat |
|---|---|---|---|
| [Quran–Hadith relatedness research dataset (LREC 2022)](https://github.com/ShathaTm/Quran_Hadith_Datasets) | Small evaluation benchmark for related/unrelated Quran–Hadith pairs and cross-text matching. | Arabic + English | Research benchmark only, not source text authority; check repository licence and third-party source rights. |
| [AR-Sanad 280K](https://www.mdpi.com/2078-2489/13/2/55) | Narrator disambiguation benchmark and methodology; useful negative/adversarial cases. | Arabic | Artificial chains in important parts; do not treat generated data as historical transmission evidence. Verify dataset availability/licence. |
| [CAMeL Tools](https://camel-tools.readthedocs.io/) | Tokenisation, morphology, NER, dialect and NLP baselines. | Arabic | Toolkit/model licences differ; tool, not primary corpus. |
| [Qabas](https://sina.birzeit.edu/qabas) | Arabic lemma and lexical-link graph. | Arabic | Current listed licence CC BY-ND 4.0 conflicts with broad “open-source” descriptions; permission/clarification before adapting. |
| [Classical Arabic Dictionary (LDC)](https://catalog.ldc.upenn.edu/LDC2021L01) | Classical Arabic corpus/dictionary with word occurrences and source metadata. | Arabic | LDC user agreement and fees; not an open redistribution source. |
| [OpenITI MAKHZAN](https://zenodo.org/records/19861912) | Arabic-script OCR/transcription ground truth and evaluation data across Arabic, Persian, Ottoman Turkish and Urdu print/manuscripts. | Arabic + other Arabic-script languages | Large dataset; inspect release metadata and exact licence before downloading/using. Useful for future OCR quality, not first Hadith pilot. |

## 10. Recommended first acquisition order

### Download or inspect now

1. **Existing local files:** inventory every CSV/JSON/Parquet and preserve original source path, source name, version, and upstream licence evidence.
2. **Tanzil Arabic Quran:** one frozen, attributed Arabic reference; do not modify the source text.
3. **QUL catalogue:** discover a small set of Arabic script, one or two English translations, and Arabic/English Tafsir resources; download only resources whose own terms permit the intended use.
4. **Early Islamic Works:** download the JSONL files and manifest; begin with authors, works, Bukhari manuscript witnesses and evidence records.
5. **Sanadset v5:** use as a separate Arabic NLP/chain candidate source, preserve DOI and attribution.
6. **Open Hadith Data:** inspect a pinned release and its exact licence/source fields; compare records but do not publish translations until cleared.
7. **Al-Jāmiʿ:** inspect SQLite `meta` tables, source mappings and `DATA_REPORT.md`; test matching rows and narrator/chain representations against the pilot. Do not import wholesale into canonical data.
8. **OpenITI:** identify the exact versions of Tabari/Jalalayn and relevant Rijal works; keep this as a separate CC BY-NC-SA layer.
9. **Sunnah.com:** use current page references and approved API for the exact pilot occurrence crosswalk; do not bulk-scrape.
10. **HadeethEnc / Thaqalayn:** use as selected supplementary source sets; keep distinct collection/tradition, attribution and grade provenance.

### Use for discovery or research only until permission/rights are cleared

- Dorar API (approval and strict anti-bulk/republication restrictions).
- Maktaba Shamela (no blanket corpus licence).
- FIHRIST, Qatar Digital Library, Princeton, Al-Furqan (record/item rights vary).
- LK-Hadith and MeeAtif datasets (licence/provenance not established here).
- Qabas downloaded lexicon (licence discrepancy).
- QAC morphology (clarify restrictions before modifications/commercial reuse).

## 11. Source manifest template

Each source **and each separately licensed resource within it** should have a record with at least:

```json
{
  "source_id": "source:provider:dataset:version",
  "source_name": "Human-readable title",
  "provider": "Organisation or contributor",
  "source_url": "https://...",
  "access_method": "download|api|catalogue|manual_reference",
  "source_version": "version or release identifier",
  "retrieved_at": "ISO-8601 UTC",
  "language": ["ar", "en"],
  "coverage": "What this exact resource contains",
  "format": ["jsonl", "csv", "sqlite"],
  "source_record_locator": "file/path, API endpoint, collection/book/record ID",
  "source_work_id": null,
  "source_edition_id": null,
  "licence_state": "CLEARED_FOR_STATED_USE|RESTRICTED|PERMISSION_REQUIRED|UNKNOWN|REFERENCE_ONLY|TOOL_NOT_DATA",
  "dataset_license": "Exact licence or unknown",
  "underlying_text_license": "Exact terms or unknown",
  "translation_license": "Exact terms or unknown",
  "image_license": "Exact terms or not_applicable",
  "api_terms": "URL to applicable API terms",
  "permitted_uses": ["research"],
  "redistribution": "allowed|restricted|prohibited|unknown",
  "modification": "allowed|restricted|prohibited|unknown",
  "commercial_use": "allowed|restricted|permission_required|unknown",
  "ai_training": "allowed|restricted|permission_required|unknown",
  "attribution_required": true,
  "attribution_text": "Exact citation/credit statement",
  "checksum_sha256": "...",
  "dependencies": [],
  "known_limitations": [],
  "review_status": "DISCOVERED|RIGHTS_REVIEWED|SAMPLE_AUDITED|APPROVED_FOR_INGESTION"
}
```

Do not fill uncertain licence fields with guesses. Use `unknown` and keep the resource outside public release until resolved.

## 12. Musa–Khidr pilot audit instruction

The current agent audit found disagreement between the local Kaggle CSV's `hadith_no` values and current Sunnah.com references. The agent's claimed #4772/#4773/#4774 candidates are **not Musa–Khidr under current Sunnah.com numbering**. Current Sunnah.com pages show Musa–Khidr material at #74, #122, #3401, #4725 and #4726. These are candidates to crosswalk, not proof that the list is complete.

The coding agent must:

- Export the **full raw row** for every matching local CSV record, not only a preview.
- Preserve all rows; never overwrite by bare `hadith_no`.
- Include CSV filename, row number, every original field, source string, collection, numbering field, internal ID, chapter/book, `chain_indx`, full Arabic and English text.
- Compute exact text hashes and compare normalised and unnormalised text separately.
- Record the Sunnah.com URL and numbering namespace for every external comparison.
- Explain each mismatch instead of silently replacing a number.
- Extract each chain from the occurrence's actual text and independently map every narrator candidate to the rawis registry.
- Treat `chain_indx` as a foreign-key/candidate field until its schema and direction are documented.
- Never infer `MUTTASIL`, `SAHIH`, narrator identity or independent corroboration from name/date/place overlaps alone.
- Produce a discrepancy report before building the canonical pilot fixture.

Current reference checks (Sunnah.com numbering):

- Bukhari 74: https://sunnah.com/bukhari:74
- Bukhari 122: https://sunnah.com/bukhari:122
- Bukhari 3401: https://sunnah.com/bukhari:3401
- Bukhari 4725: https://sunnah.com/bukhari:4725
- Bukhari 4726: https://sunnah.com/bukhari:4726

Do not use Bukhari 4772, 4773 or 4774 as Musa–Khidr records under Sunnah.com numbering; those pages concern different material. Crosswalk other print editions separately.

## 13. References consulted

- QUL FAQ and resource docs: https://qul.tarteel.ai/faq ; https://qul.tarteel.ai/docs/getting-started
- Quran Foundation developer docs: https://api-docs.quran.foundation/
- QuranEnc: https://quranenc.com/en/home/api/
- Tanzil: https://tanzil.net/pub/download/index.php
- Quranic Arabic Corpus: https://corpus.quran.com/download/
- Tafsir API and its text licence caveats: https://github.com/spa5k/tafsir_api
- OpenITI/KITAB corpus and licence: https://kitab-project.org/corpus/about ; https://openiti.org/documentation/
- Early Islamic Works dataset: https://islamicworks.vercel.app/dataset
- SemanticTafsir paper: https://journals.sagepub.com/doi/10.1177/22104968261500248
- SemanticHadith v2: https://github.com/A-Kamran/SemanticHadith-V2
- Al-Jāmiʿ Hadith Knowledge Graph: https://huggingface.co/datasets/emadjumaah/hadith-kg
- Sanadset v5: https://data.mendeley.com/datasets/5xth87zwb5/5
- Open Hadith Data: https://github.com/Jaguar16/open-hadith-data
- Thaqalayn: https://api.thaqalayn.com/ ; https://thaqalayn.net/developers
- Dorar: https://dorar.net/services
- Corpus Coranicum: https://corpuscoranicum.de/en
- Qabas paper: https://aclanthology.org/2024.lrec-main.1170/
- Quranics research downloads: https://quranics.net/en/downloads.html
- Sunnah.com API information: https://sunnah.com/developers
