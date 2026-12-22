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

1. **No Self-Promotion:** Automated pipelines, rule-based parsers, and LLMs may submit assertions with `derivation_method: LLM_SEMANTIC_INFERENCE` or `RULE_BASED_PARSER`. They are **strictly forbidden from setting `verification_status: SCHOLAR_REVIEWED`**.
2. **Auditable Provenance:** If a human reviewer reviews and approves an AI-proposed relationship:
   - `verification_status` transitions to `SCHOLAR_REVIEWED`.
   - `derivation_method` **remains `LLM_SEMANTIC_INFERENCE`** so future researchers know the historical origin of the claim.
   - The reviewer's CURIE is appended to `reviewed_by`.
3. **Researcher Filterability:** Any interface implementing the Munasabat Protocol must provide a persistent toggle allowing researchers to filter out all unreviewed machine-inferred assertions.

---

## 4. Contributor Signatures & Tamper-Evident Hashing

1. Every assertion carries an immutable SHA-256 checksum calculated over its semantic core.
2. Workflow transitions (approvals, disputes, supersessions) are logged as immutable `ReviewEvent` records containing:
   - Timestamp (UTC ISO 8601)
   - Contributor / Reviewer CURIE
   - Transition (`from_status` $\rightarrow$ `to_status`)
   - Cryptographic signature or commit hash
