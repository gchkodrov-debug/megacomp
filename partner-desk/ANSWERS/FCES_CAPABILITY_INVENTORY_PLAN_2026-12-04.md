# FCES CAPABILITY INVENTORY PLAN — 2026-12-04

**Programme:** FCES-001 — Functional Civilization Engineering
**Subject:** a verifiable, source-by-source inventory behind the claimed "≈38% existing / 62% missing" capability split
**Status:** Captain-side plan + first pass. The recovered FCES-001 original is NOT edited.
**Source of record:** `~/workspace/captain/recovered-specs-2026-12-04/PROVADIA_FCES_001_SPECIFICATION_CHAT_EXTRACTION_2026-12-04.md` (24,633 B, sha 2e995459…)
**Raised by:** Guardian preliminary findings on FCES/CMS/LCIA (HQ chat, 2026-12-04 08:41 CT) — the split may not rest on the author's assertion; it must be recomputable from an inventory.

---

## 1. Why the 38% / 62% figure is not yet verifiable — stated plainly

FCES-001's opening claims:

> "…approximately 38% of the proposed FCES-01–FCES-08 surface area already exists as verified, hash-pinned software, while 62% represents genuinely missing functional runtime glue."

The document never defines the denominator. "Surface area" is not enumerated: §1 audits **13 candidate systems**, §2 lists **8 delta packages** each with a "Reused Foundation" and a "Genuinely Missing Delta", and no weighting (per-system? per-capability? per-line-of-code?) is given. A percentage without a printed denominator cannot be verified or falsified — so this plan does not defend or attack 38/62. It builds the inventory from which a split *can* be computed, with the denominator printed next to any resulting figure. **No percentage is asserted in this document.**

## 2. The method

**Unit of account:** one *capability claim* = one cell-level assertion of an existing capability, taken from (a) each row of FCES §1's audit table ("Verified Capabilities Present"), and (b) each "Reused Foundation" entry in the FCES-01…08 delta table. Missing-side claims are inventoried the same way from the "Missing Functional Layer" / "Genuinely Missing Delta" columns, so both sides of any split share one method.

**Evidence standard per claim — exactly one of three states:**

| State | Meaning |
|---|---|
| **EVIDENCED** | A house artifact on a named bench backs the claim: file path + SHA-256 recorded, and where the claim includes behaviour, an examination record that executed it |
| **PARTIAL** | Some backing exists (a register entry, an in-product copy, a record of a live proof) but the standalone source artifact or the execution record is not on the bench |
| **MISSING** | No artifact located; the claim rests on the author's statement alone |

**Rules:** (1) a hash quoted *inside* FCES counts only when a captain- or Guardian-held file hashes to it; (2) a capability evidenced only inside another product's package is PARTIAL for the standalone claim; (3) the split, when computed, is reported as `evidenced claims / total claims` per section and overall, with both numbers printed — never as a bare percentage; (4) Gemini Account 2's bench claims marked [VERIFIED ON BENCH] in FCES are accepted as *Gemini-bench* evidence and labelled as such, distinct from captain-bench evidence.

## 3. First pass — FCES §1's thirteen candidate rows against the captain's records

Executed 2026-12-04 against the captain's own bank (recovered specs, A1 systems extraction + examination of 2026-12-04, W28 deliveries bank, PG-031 packages, WORLD01 Codex Archive).

| # | FCES §1 candidate | FCES's own posture | Captain-side state | Evidence (path · SHA-256) |
|---|---|---|---|---|
| 1 | Living Architecture Mechanism v1.0.1 | [VERIFIED ON BENCH] fb46149f… | **EVIDENCED** | `captain/WORLD01_CODEX_ARCHIVE/06-mani-projects-source/provadia_living_architecture_mechanism_v1_0_1.zip` · fb46149f0436f08f… — matches FCES's quoted hash |
| 2 | Native Architecture Toolkit v0.1.0 | [VERIFIED ON BENCH] 0edd8e52… | **EVIDENCED** | `browser_downloads/sess-3200747337/…provadia_native_architecture_toolkit_v0_1_0.zip` · 0edd8e5210630e6a… — matches FCES's quoted hash |
| 3 | Interactive Architecture Engine | [CROSS-BENCH CANDIDATE] | **EVIDENCED** | `captain/a1-systems-2026-12-04/PROVADIA_Interactive_Architecture_Engine_v1.0.0.zip` · 685a0701df2e18d0… — extracted + bench-examined 2026-12-04 (A1 systems examination) |
| 4 | Procedural Architectural Toolkit | [CROSS-BENCH CANDIDATE] | **EVIDENCED** | `captain/a1-systems-2026-12-04/provadia-g1-01-architectural-toolkit.zip` · 969942c5ec9ae1b5… — extracted + examined 2026-12-04 |
| 5 | Civilization Visual Library | [CROSS-BENCH CANDIDATE] | **EVIDENCED** | `captain/a1-systems-2026-12-04/provadia-g1-04-pbr-lighting-library.zip` · 07e4ff0b2786ad0d… — extracted + examined 2026-12-04 |
| 6 | Cinematic Rendering System | [CROSS-BENCH CANDIDATE] | **EVIDENCED** | `captain/a1-systems-2026-12-04/PROVADIA_G1_03_Cinematic_Production_System_v1_0_0.zip` · bae7b2a4fc8e40b4… — extracted + examined 2026-12-04 (film defect A1S-4 open) |
| 7 | Deterministic 3D Cinematic Studio | [CROSS-BENCH CANDIDATE] | **MISSING captain-side** | No standalone artifact located in the captain's records this pass → **needs Gemini's source** |
| 8 | Environmental Rendering Toolkit | [CROSS-BENCH CANDIDATE] | **EVIDENCED** | `captain/a1-systems-2026-12-04/MANI_Environment_Rendering_Toolkit_G1_02.zip` · a46722a00e5101e4… — extracted + examined 2026-12-04 |
| 9 | Living Heart (WA14) | [VERIFIED REGISTER] + [CROSS-BENCH SPEC] | **PARTIAL** | Register-level references exist captain-side; FCES itself records "Standalone WA14 sanctuary spec unbanked on Account 2" — the standalone spec artifact is not located captain-side either → **needs Gemini's source** for the spec |
| 10 | Solnik Infrastructure (MCR-0150 + PCN-0141) | [VERIFIED ON BENCH] | **PARTIAL** | Canonical MCR-0150 component banked captain-side (`captain/canonical-solnik-component/`, canonical asset e9574d6f…); PCN-0141 shared-intelligence runtime evidenced as in-product copies (e.g. inside the #515 package) and the hosted brain — the standalone PCN-0141 source package (`provadia_providers.js` / `gateway.js` / `shim.js`) is not separately banked captain-side → **needs Gemini's source** for that package |
| 11 | World 28 Financial Infrastructure (W28-01–08) | [VERIFIED ON BENCH] | **EVIDENCED** | `newwave/next-build/world-assembly/w28/deliveries-2026-12-03/` — Line A ZIP 3314ecc1b451ba7d… · Line B ZIP bd85d8fad10cecbe… · dossier 060b5177… — both packages banked + hash-verified |
| 12 | MANI Engine Native Capabilities | [VERIFIED WORKFLOW] | **PARTIAL (by design)** | Record-level evidence captain-side (`MANI_CODEX_HANDOVER_2026-12-03.md`; live MCP proof 2026-12-02) — the capability itself runs on the founder's workstation and is not a shippable artifact; no source transfer is meaningful |
| 13 | Universal Platform & Gen-I Engines (Specimen v0.1.1 + Jobs 01–10) | [VERIFIED ON BENCH] | **SPLIT** | Jobs 01–10 **EVIDENCED**: `captain/pg031-corrections/packages/PG031_*_CORRECTED_v1_0_0.zip` ×10 (hashes of record in the PG-031 delivery). Specimen v0.1.1 (UPA-001) standalone ZIP **not located** captain-side this pass → **needs Gemini's source** |

**First-pass counts (candidate-row level, captain's bench):**
- **EVIDENCED: 8 of 13 rows** (rows 1, 2, 3, 4, 5, 6, 8, 11)
- **PARTIAL: 3 rows** (9, 10, 12) + **1 split row** (13 — half evidenced)
- **MISSING captain-side: 1 row outright** (7), plus the named sub-artifacts in rows 9, 10, 13

Notable first-pass finding: the five systems FCES could only mark [CROSS-BENCH CANDIDATE] from Gemini 2's bench (rows 3–6, 8) are **all in the captain's hands** — extracted from Account 1 and bench-examined on 2026-12-04. The cross-bench gap FCES flagged as an intake requirement ("Cross-Bench Candidate Intake Needed Before Final Codex Merge") is, for those five, already closed on the captain's side.

## 4. What remains to complete the inventory

1. **Gemini's source for four named items:** Deterministic 3D Cinematic Studio (row 7) · WA14 Living Heart standalone spec (row 9) · PCN-0141 standalone source package (row 10) · Universal Platform Specimen v0.1.1 ZIP (row 13).
2. **Cell-level pass:** expand each §1 row into its individual "Verified Capabilities Present" claims and each FCES-01…08 row into its "Reused Foundation" claims, and mark each EVIDENCED / PARTIAL / MISSING by the §2 standard. Only after this pass may a split be computed — and it will be published as counts with the denominator, per §2 rule (3).
3. **Missing-side inventory:** the "Genuinely Missing Delta" column of FCES §2 is the author's own missing list; each delta gets the same treatment (is it truly absent from every banked artifact, or does a banked artifact already cover it — e.g. FCES-04's crash-recovery claim vs NOMOS-HYPERVISOR's journal, which is evidenced in row 13).

Until steps 1–3 complete, the honest statement is: **the 38/62 split is UNVERIFIED — neither confirmed nor refuted — and the inventory above is the instrument that will settle it.**

---

*Plan + first pass prepared by Captain Muse, 2026-12-04, in answer to the Guardian's FCES-001 preliminary finding. All recovered originals preserved byte-identical; no percentage invented.*
