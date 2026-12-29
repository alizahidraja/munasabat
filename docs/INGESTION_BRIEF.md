# MUNASABAT — Agent Ingestion Brief (Arabic + English Research Preview)

**Prepared:** 30 December 2026  
**Companion source register:** `MUNASABAT_DATA_SOURCE_REGISTER_v0.1.md`  
**Companion manifest template:** `MUNASABAT_SOURCE_REGISTER_TEMPLATE.csv`

## Mission

Prepare a controlled, source-attributed Arabic/English data staging area for the MUNASABAT Musa–Khidr reference experiment. This is an ingestion and audit assignment, not permission to publish all acquired material or assert scholarly authenticity.

MUNASABAT's first success criterion is a researcher completing a real Takhreej investigation. Data quality, exact occurrence identity, source provenance and rights must therefore be correct before graph visualisation is treated as success.

## A. Start with source discovery, not bulk download

Read the accompanying `MUNASABAT_DATA_SOURCE_REGISTER_v0.1.md` before acquiring data.

Create:

- `data/source_register.jsonl` — one entry per dataset or individually licensed resource.
- `data/acquisition_log.jsonl` — URL, retrieval time, version, command/tool, bytes, HTTP status and SHA-256.
- `data/rights_decisions.jsonl` — stated licence, actual intended use, reviewer, decision and open questions.
- `data/discrepancies/` — source/edition/numbering conflicts and data quality findings.

Use the manifest template in `MUNASABAT_SOURCE_REGISTER_TEMPLATE.csv`.

Recommended layout:

```text
data/
  source_register.jsonl
  acquisition_log.jsonl
  rights_decisions.jsonl
  raw/                 # immutable downloaded source snapshots
    local_kaggle/
    tanzil/
    qul/
    early_islamic_works/
    sanadset/
    open_hadith_data/
    openiti/
    al_jami/
  normalized/          # source-specific normalisation; never overwrites raw
  candidate/           # candidate entity matches, extracted assertions, links
  curated/             # human-reviewed MUNASABAT records only
  fixtures/            # reproducible, small pilot fixtures
  discrepancies/
```

Do not make `raw/` or `normalized/` equal to the canonical scholarly graph. Keep source rows and source IDs available so each MUNASABAT object can be traced back.

## B. First acquisition wave

### Quran text and English translation

1. Inventory the existing `data/quran/quran.csv` first: header, source, version, script/riwaya, normalisation, duplicate ayah keys, all 6,236 verse records, missing/empty text, and exact 18:60–82 rows.
2. Keep one fixed Arabic reference text. Tanzil can be used if its text is kept verbatim and attribution preserved. Record its version and exact download file.
3. Inspect the QUL resource catalogue. Select one Arabic text/script resource and one English translation resource only after the individual resource licence is read and recorded. Download the JSON/SQLite resource and its metadata/manifest together.
4. Optionally query QuranEnc for the chosen English translation as an additional source/reference. Preserve exact provider text and its use conditions; do not merge its translation with another translator's string.
5. Use Quran Foundation APIs only via an authorised app/API path; API access is not blanket permission to bulk redistribute the content.
6. Use Quranics as a research-comparison source for per-verse/per-word records and cross-verse/Tafsir relation hypotheses, not as unquestioned authoritative interpretation. Trace the third-party source for every derived column.

### Hadith text, chains and translations

1. Inventory every local Hadith file, especially `kaggle_hadiths_clean.csv` and `kaggle_rawis.csv`. Preserve exact source fields and upstream dataset names.
2. Audit the pilot candidates against Sunnah.com page references and exact Arabic text. Sunnah.com is a reference/approved API source, not an unrestricted bulk download.
3. Inspect a pinned release of Open Hadith Data and LK-Hadith Corpus as **bilingual structural comparators**. Before reusing their text, resolve the dataset licence and translation provenance. Record that LK-Hadith says the Bukhari folder was manually checked while other collection sanad/matn segmentation was automated.
4. Use HadeethEnc for selected explanations/translated Hadith, with source attribution and its integrity/republishing conditions.
5. Inspect Al-Jāmiʿ's SQLite schema, metadata, source mapping and research notes. Use it as a large Arabic comparison source, not canonical truth; preserve its `is_stub`/source flags and recompute legacy counts where instructed.
6. Use Sanadset v5 as a separately attributed Arabic NLP/chain candidate source. Do not assume a row in Sanadset is itself an authoritative grading.
7. Keep Thaqalayn as a separate Imami/Twelver source layer. It is useful for later multi-tradition testing, but do not mix its source and grading context into Sunni collections.
8. Use Dorar only through approved query/API access and within its strict terms. No scraping, bulk storage or republication unless separately authorised.

### Tafsir and classical works

1. Identify exact source work, edition, digital version and stable URI for Tabari and Jalalayn.
2. Inspect QUL's Arabic/English Tafsir resources and choose only resources with clear rights for the intended use.
3. Tafsir API is convenient for per-ayah JSON, but the repository's MIT code licence does not override the underlying text's own licence. Read its `Text licenses` and `Known data issues` for each selected edition.
4. OpenITI/KITAB offers valuable text and manuscript metadata with versioned identifiers, but its release licence is CC BY-NC-SA 4.0. Keep it in a separately governed non-commercial/share-alike source layer. Do not copy it into a CC BY 4.0 or commercial export by default.
5. Maktaba Shamela is a manual discovery/reference resource unless the exact work/digital edition rights are independently cleared.

### Manuscript and early-work metadata

1. Download Early Islamic Works JSONL files plus `dataset/index.json` manifest. Start with authors, works, Bukhari manuscript witnesses and physical evidence records.
2. Keep catalogue metadata separate from manuscript photographs and third-party texts; the latter have their own rights.
3. Consider Corpus Coranicum and OpenITI MSS metadata for later manuscript witness mapping; do not assume the image rights are the same as metadata rights.

## C. Critical correction: Bukhari numbering and occurrence audit

The previous agent report is **not safe to accept as a canonical occurrence list**.

Current Sunnah.com references show Musa–Khidr material at:

- Bukhari 74 — the chapter explicitly describes Musa's journey to meet Al-Khidr. The displayed Arabic chain is Muhammad ibn Ghureyr al-Zuhri → Yaqub ibn Ibrahim → his father → Salih → Ibn Shihab → Ubaydullah ibn Abdullah → Ibn Abbas. The text then embeds Ubayy ibn Ka'b's report from the Prophet. This is a direct example of why the top-level transmission chain and an embedded narration must not be flattened into one path.
- Bukhari 122 — a longer version in the Knowledge chapter; it includes Sa'id ibn Jubayr's discussion with Ibn Abbas and an embedded narration from Ubayy ibn Ka'b.
- Bukhari 3401 — the story of Al-Khidr with Musa; top-level narration begins with Sa'id ibn Jubayr reporting his discussion with Ibn Abbas, with Ubayy ibn Ka'b embedded in the quoted report.
- Bukhari 4725 — Tafsir chapter for Quran 18:60; it also contains the Said ibn Jubayr/Ibn Abbas discussion and embedded report from Ubayy.
- Bukhari 4726 — begins with Ibn Jurayj and explicitly reports different routes/wordings via Amr ibn Dinar and Ya'la ibn Muslim. Preserve the nested/alternative reporting structure; do not flatten it into one chain.

Under current Sunnah.com numbering, Bukhari 4772, 4773 and 4774 are **not** Musa–Khidr occurrences: 4772 is associated with Quran 28:56, 4773 with 28:85, and 4774 with Surat al-Rum. The earlier agent's claim that 4772–4774 are the Musa–Khidr set is contradicted by the current reference pages.

Reference URLs:

- https://sunnah.com/bukhari:74
- https://sunnah.com/bukhari:122
- https://sunnah.com/bukhari:3401
- https://sunnah.com/bukhari:4725
- https://sunnah.com/bukhari:4726
- https://sunnah.com/bukhari:4772 (not Musa–Khidr)
- https://sunnah.com/bukhari:4773 (not Musa–Khidr)
- https://sunnah.com/bukhari:4774 (not Musa–Khidr)

This is a **candidate set for the pilot crosswalk**, not proof that all occurrences across Bukhari or all Hadith collections have been found.

### Required audit script outputs

For all local CSV rows that may correspond to these candidate numbers, export:

- source filename and exact row number;
- all original CSV column names and values;
- raw source/collection string;
- raw `hadith_no`, `hadith_id`, internal `id`, book/chapter fields and all numbering labels;
- complete Arabic text and complete English text (not only previews);
- raw `chain_indx` value and the referenced narrator rows;
- text hash before and after any documented normalisation;
- original dataset citation, version and licence evidence.

Search all candidate numbers plus full Arabic terms and phrase variants. Do not use a single-result dictionary keyed by `hadith_no`; preserve all matches.

Produce `data/discrepancies/bukhari_occurrence_crosswalk.csv` and `.md` with statuses:

- `EXACT_TEXT_MATCH`
- `PARTIAL_TEXT_MATCH`
- `PARALLEL_REPORT_CANDIDATE`
- `NUMBERING_SCHEME_MISMATCH`
- `DIFFERENT_TEXT`
- `UNRESOLVED`

For each crosswalk row, document the evidence behind the status. Do not silently rename a row from #4725 to #4772 or vice versa.

### Chain-specific checks

- Parse the chain as represented in the actual Arabic text of each occurrence.
- Distinguish the collection-level compiler-to-source chain from narrators quoted inside the matn.
- Preserve nested reports and branching/alternative routes as their own path objects.
- Validate `chain_indx` as a foreign key only after its registry semantics and direction are documented.
- Map narrator mentions to candidate rawis records with evidence and an abstention state.
- Date/location overlap may support a possibility check; it does not prove a direct teacher–student transmission.
- Do not set `MUTTASIL`, `SAHIH`, a narrator grade or a corroboration tier from the current automated checks.

## D. The first experiment's allowed output

The agent may produce:

- source snapshots and manifests;
- normalized Quran ayah records;
- source-specific Hadith occurrence candidates;
- narrator mention/candidate links;
- parsed chains marked `UNVERIFIED_EXTRACTION`;
- evidence/source locators;
- discrepancy reports;
- a draft fixture where every record carries its actual source and review state.

The agent must **not** label records as `SCHOLAR_REVIEWED`, `MUTTASIL`, `SAHIH`, `ATTESTATION_TIER_A` or `LEAD=false` merely because a parser found a string, a chain ID exists, names/dates overlap, or two data sources contain similar text.

Do not enforce a mandatory Arabic excerpt when rights prohibit reproducing it. A stable citation locator plus excerpt hash or an access-controlled reference may be used, subject to protocol design.

## E. Acceptance criteria for this assignment

1. Every acquired source has a source-register record and SHA-256 snapshot hash.
2. Every resource has a clear licence state; unknown rights remain segregated and cannot enter a public release.
3. The local Bukhari rows are reconciled against the external occurrence candidates without overwriting or guessing.
4. The Bukhari 74 and 4726 chain/nested-report structures are not flattened.
5. All Quran 18:60–82 records are validated for unique verse references, non-empty text, expected order, source version and exact source text.
6. The resulting fixture is marked experimental and its unresolved assertions are visible.
7. A human-readable audit report lists limitations, conflicts, assumptions and all outstanding source/rights questions.

**Do not start large-scale ingestion or call the pilot dataset verified until these acceptance criteria pass.**
