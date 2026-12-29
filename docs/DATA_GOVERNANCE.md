# Munasabat Data Governance & Verification Policy

> **Objective:** Maintain the highest standards of academic integrity, scholarly attribution, and epistemological transparency across all Munasabat datasets and protocol implementations.

---

## 1. Dual-Axis Verification & Dispute Governance

Munasabat strictly separates **Verification Status** (procedural evidence auditing) from **Dispute Status** (*Ikhtilāf* / classical divergence). An assertion can be fully source-checked and scholar-reviewed while remaining classical contested scholarship.

```
VERIFICATION AXIS (Procedural Audit)
[ PROPOSED ] --------> [ SOURCE_CHECKED ] --------> [ SCHOLAR_REVIEWED ]
      |                        |                            |
      +------------------------+----------------------------+--------> [ SUPERSEDED ]

DISPUTE AXIS (Scholarly Ikhtilāf)
[ UNDISPUTED ] <===================================> [ CONTESTED_IKHTILAF ]
      ^                                                     ^
      |                                                     |
[ OPEN_INQUIRY ]                                    [ RESOLVED_WITH_POSITIONS ]
```

### 1.1 Verification Lifecycle Stages
1. **`PROPOSED`:** Ingested draft generated via automated extraction or community submission; pending source verification. Zero independent authority.
2. **`SOURCE_CHECKED`:** Citation coordinates, volume/page numbers, and edition identifiers verified against a physical printed volume or verified manuscript facsimile.
3. **`SCHOLAR_REVIEWED`:** A qualified domain specialist (academic researcher or recognized traditional scholar) confirms that the attributed semantic relationship accurately represents the cited authority.
4. **`SUPERSEDED`:** Replaced by a more granular, corrected, or comprehensive assertion record. Superseded records are immutable and preserved in the audit log.

### 1.2 Dispute Lifecycle Stages
1. **`UNDISPUTED`:** The relationship represents a classical consensus or uncontested attribution.
2. **`OPEN_INQUIRY`:** A researcher or contributor has questioned the attribution; currently undergoing review.
3. **`CONTESTED_IKHTILAF`:** Competing classical positions documented. The assertion is linked to conflicting assertions via the `DISPUTES` predicate and shares a common `dispute_group_id`.
4. **`RESOLVED_WITH_POSITIONS`:** Multiple classical viewpoints formalized side-by-side with independent primary citations and tradition contexts.

---

## 2. Policy on Scholarly Disagreement (*Ikhtilaf*)

1. **Non-Erasure Rule:** No contributor, reviewer, or administrator may delete or overwrite a valid classical scholarly opinion simply because another school of thought or authority disagrees with it.
2. **Side-by-Side Coexistence:** Contradictory assertions share identical subject and object entities but carry different predicates, citations, and tradition contexts (e.g. Sunni / Shia / Ibadi, or Hanafi / Shafi'i).
3. **Sectarian Neutrality:** Munasabat documents what classical sources state; it does not issue religious edicts (*fatwas*) or arbitrate theological disputes.

---

## 3. Machine Learning & Automation Policy

1. **Zero AI in the Foundational Canon:** Canonical primary texts, isnād transmission paths, and narrator reliability verdicts cannot have an AI model as their basis or author. No canonical assertion may be established by machine learning alone.
2. **AI as Consumer and Query Interface:** Language models, small local models (SLMs), and autonomous agents are first-class consumers of Munasabat via GraphRAG and public APIs. They query Munasabat as an immutable ground truth to eliminate hallucinations.
3. **Quarantine of Automated Candidate Leads:** If computational models or automated parsers surface candidate relationship hypotheses:
   - They must be badged with `lead: true` (rendered as dashed lines in the UI).
   - They enter the system strictly as `verification_status: PROPOSED`.
   - They can never self-promote to `SCHOLAR_REVIEWED` or enter the canonical curated layer without human scholarly verification against a physical printed volume.
4. **Persistent Researcher Filter:** Any user interface or API client implementing the Munasabat Protocol must provide a one-click toggle enabling researchers to hide all unreviewed machine-suggested leads and inspect only verified classical citations.

---

## 4. Contributor Signatures & Tamper-Evident Hashing

1. Every assertion carries an immutable SHA-256 checksum calculated over its semantic core.
2. Workflow transitions (approvals, disputes, supersessions) are logged as immutable `ReviewEvent` records containing:
   - Timestamp (UTC ISO 8601)
   - Contributor / Reviewer CURIE
   - Transition (`from_status` $\rightarrow$ `to_status`)
   - Cryptographic signature or commit hash
