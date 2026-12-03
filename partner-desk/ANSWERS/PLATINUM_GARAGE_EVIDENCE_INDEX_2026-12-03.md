# OPERATION PLATINUM GARAGE — EVIDENCE INDEX (Packages A–G)

**Compiled:** 2026-12-03, from disk records only, under the founder's order
`~/workspace/newwave/next-build/platform-mastery/FOUNDER_ORDER_OPERATION_PLATINUM_GARAGE_2026-12-03.md` (§2, §3, §13).
**Rule applied:** nothing in this index is reconstructed or summarised as if it were original research.
Every entry below is a real file observed on disk, with its exact path, byte size and modification time (UTC, as reported by the filesystem).
Anything not found is marked MISSING / UNVERIFIED / NOT BUILT / ORIGIN UNRESOLVED and listed again in Package G.
OneJobKits material is excluded throughout.

## HEADLINE NUMBERS — DISK-VERIFIED THIS PASS

| Figure | Reported (house records) | Disk-verified this pass | Verdict |
|---|---|---|---|
| Catalogue entries | 445 (#501–#945) | **445 entries counted in catalogue.json; IDs 501–945, contiguous, zero gaps** | MATCHES |
| Manufactured products (packages banked) | 119 | **115 distinct product IDs have ZIPs in wave-downloads** | CONTRADICTION → G-01 |
| Not yet built | 326 | **303 catalogue products have no artefact of any kind on disk; 330 have no ZIP package** | CONTRADICTION → G-02 |
| Stage-1 software builds | 26 (#629–#654) | **26 product folders in stage1-bank-2026-12-03** | MATCHES |
| Live on Grand Library shelf | 53 | Stated only inside PRODUCT_COUNTS_REPORT_2026-12-03.md ("verified 2026-12-01"); no disk record in this sweep independently lists the 53 | UNVERIFIED from disk → G-05 |
| Certified finished at full standard | 0 | 0 — no product passport or full-standard certification record exists on disk for any product | MATCHES |

Total distinct products with any manufactured artefact on disk: **115 (wave ZIPs) + 26 (stage-1 bank) + 1 (#927, held in ~/workspace/captain/) = 142.**

---

## PACKAGE A — ORIGINAL RESEARCH ARCHIVE (what exists on disk)

### A.1 The catalogue itself and its sources

| File | Bytes | Modified (UTC) | Notes |
|---|---|---|---|
| `~/workspace/newwave/next-build/foundation-integrated-2026-11-29/catalogue.json` | 201,974 | 2026-12-03 01:53 | THE catalogue. Counted this pass: **445 entries** under key `catalogue_entries`; IDs "501"–"945", all unique, no gaps. `counts` key inside the file itself states `{full_listings: 2, catalogue_entries: 445}`. `generated: 2026-11-29`; `canonical_source: https://provadiacoin.com/grand-library/` |
| `~/workspace/newwave/next-build/foundation-integrated-2026-11-29/catalogue.json.bak-2026-12-02` | 179,472 | 2026-12-02 22:47 | Backup. Counted this pass: **423 entries, IDs 501–923** |
| `~/workspace/newwave/next-build/foundation-integrated-2026-11-29/catalogue.json.bak-2026-12-02-eye` | 199,033 | 2026-12-03 01:53 | Backup (Eye of Eternity revision). Counted this pass: **443 entries, IDs 501–943** |
| `~/workspace/newwave/next-build/foundation-integrated-2026-11-29/grand-library-discovery/catalogue-data.js` | 85,238 | 2026-11-29 17:17 | Upstream source data from which catalogue.json is generated (window.CATALOGUE array) |
| `~/workspace/newwave/next-build/foundation-integrated-2026-11-29/grand-library-listing/listing-data.js` | 8,363 | 2026-11-29 17:11 | Upstream source data for the 2 full listings (#501, #502) |
| `~/workspace/newwave/next-build/build_catalogue.py` | 4,142 | 2026-11-29 17:11 | The generator script: catalogue.json is GENERATED from the two .js data files above — it is not a hand-kept research original |
| `~/workspace/newwave/next-build/foundation-integrated-2026-11-29/INTEGRATION_REPORT_2026-11-29.md` | 17,992 | 2026-11-29 14:14 | Integration report for the foundation tree |
| `~/workspace/newwave/next-build/foundation-integrated-2026-11-29/BUILD_REPORT.md` | 2,935 | 2026-11-28 23:27 | Build report for the foundation tree |
| `~/workspace/newwave/next-build/foundation-integrated-2026-11-29/MEDIA_MANIFEST.md` | 3,151 | 2026-11-29 07:41 | Media manifest for the foundation tree |

**What a catalogue entry actually contains** (fields observed in the file): `id · name · one_line · capabilities · built · catalogue · group · state` (+ availability/catalogue_url on pool entries).
There is **no field** for demand evidence, competitor analysis, commercial justification, price justification, or assigned world.
Entry states across the 445: RESEARCHED 396 · RESEARCHED·LISTING PAGE (purchase disabled) 21 · DESIGNED·LISTING PAGE 15 · DESIGNED 11 · Living Software — chamber open 2.
The `built` flag inside catalogue.json reads **true for only 2 entries (#501, #502)** and false for 443 — see G-03.

**Catalogue composition by `catalogue` key:** Grand Library — Living Software 2 · A1 100 · A2 100 · A3 30 · A4 100 · A5 50 · B1 10 · B2 1 · B3 11 · B4 12 · B5 1 · B6 6 · LAMBORGHINI COLLECTION 22.
**Composition by `group` includes non-software lines**, e.g.: "The town's own service offers" 12 · "The NFT line" 1 · "Named bundles & flagships" 6 · character tiers (Tier 1 — Ready Bodies 2 · Tier 2 — Your Character, Built 7 · Tier 3 — Body + Resident 2) · "Lamborghini Collection — high-ticket professional software" 20 · "Eye of Eternity — spatial observatory line" 2.
**Consequence:** catalogue.json carries no type field separating standalone software from services, mechanisms, bundles, character products and assets. The exact standalone-software count required by §2/§14 of the order **cannot be derived from the catalogue file** → G-06.

### A.2 Supplementary research documents that exist

| File | Bytes | Modified (UTC) | Covers |
|---|---|---|---|
| `~/workspace/newwave/next-build/platform-mastery/HIGH_TICKET_RESEARCH_GUARDIAN_2026-12-02.md` | 4,313 | 2026-12-02 22:47 | The Lamborghini Collection #924–#943 (Guardian/ChatGPT research return) — the ONLY competitor/pricing research document for a named product line found on disk |
| `~/workspace/captain/PROMPT_FOR_CHATGPT_HIGH_TICKET_RESEARCH_2026-12-02.txt` | 3,774 | 2026-12-02 22:34 | The commission that produced the research above |
| `~/workspace/newwave/next-build/platform-mastery/EYE_OF_ETERNITY_MASTER_2026-12-02.md` | 5,503 | 2026-12-03 01:53 | Founding master for #944/#945 (Eye of Eternity line) |
| `~/workspace/newwave/next-build/comms-engine/RESEARCH_DISCUSSION_REGISTER.md` | 5,855 | 2026-11-29 16:50 | Research Discussion Register (created 2026-11-29, PCN-20261129-0019 §9) — discussion/decisions register, not per-product commercial research |
| `~/workspace/newwave/next-build/platform-mastery/RESEARCH_REPORT_MANI_VIVERSE_2026-12-02.md` | 47,221 | 2026-12-02 06:08 | Platform research report (MANI/VIVERSE) — platform research, not product research |
| `~/workspace/newwave/next-build/SOLNIK_INSIDE_RESEARCH_2026-12-01.md` | 7,056 | 2026-12-01 20:25 | Solnik-inside research underlying the 501 template |
| `~/workspace/newwave/next-build/FABLE_JARVIS_RESEARCH_2026-11-27.md` | 16,529 | 2026-11-27 07:59 | Early research document (Fable/Jarvis) |
| `~/workspace/newwave/next-build/FOUNDED_ASSETS_REGISTER.md` | 70,747 | 2026-11-24 17:23 | Founded assets register |
| `~/workspace/newwave/next-build/AI_SURFER_PERMANENT_SIGNATURE_REGISTER_2026-12-01.md` | 3,407 | 2026-12-01 22:58 | AI Surfer signature register |

### A.3 What Package A does NOT contain (see Package G)

- No per-product original research document exists on disk for the general catalogue (A1–B6 lines, #501–#923): no demand evidence, no competitor analysis, no commercial justification per product. The catalogue entries themselves are the only record, and they carry name + one-line + capabilities only. → G-07, G-08
- No pricing-justification research exists on disk except the Lamborghini Collection document in A.2. Prices live inside builds/listings/prompts, not in the catalogue file. → G-09

---

## PACKAGE B — CURRENT MANUFACTURING REGISTER

| File | Bytes | Modified (UTC) | Role |
|---|---|---|---|
| `~/workspace/newwave/next-build/fifty-prompts-2026-12-01/WAVE_LOG.md` | 149,252 (697 lines) | 2026-12-03 20:20 | The manufacturing register of record for the wave: fires, deliveries, sweeps, bench verdicts |
| `~/workspace/captain/PRODUCT_COUNTS_REPORT_2026-12-03.md` | 2,216 | 2026-12-03 16:25 | The counts report (445 / 119 / 326 / 53 live / 0 certified) — its figures are reconciled below |
| `~/workspace/captain/INVENTORY_142_PACKAGES_2026-12-03.md` | 20,182 | 2026-12-03 15:20 | Package inventory document for the 142 ZIPs |
| `~/workspace/captain/INVENTORY_142_ZIPS_SHA256_2026-12-03.txt` | 16,279 (142 lines) | 2026-12-03 15:05 | sha256 register for every ZIP in wave-downloads |
| `~/workspace/captain/FULL_STATE_REPORT_TO_GUARDIAN_2026-12-03.md` | 12,788 | 2026-12-03 14:44 | Full state report delivered to the Guardian 2026-12-03 |
| `~/workspace/captain/MASTER_RECOVERY_INDEX_2026-12-03.md` | 7,586 | 2026-12-03 15:00 | Recovery index delivered with the state report |
| `~/workspace/newwave/next-build/stage1-bank-2026-12-03/` | 275 files total | 2026-12-03 | Stage-1 bank: **26 product folders (#629–#654)** + `_evidence/` (evidence folders for 20 products: 629–653 as observed) |

### B.1 Reconciliation — reported figures vs disk, counted this pass

- **Catalogue total:** reported 445 → disk **445**. MATCHES.
- **ZIP files in `~/workspace/newwave/next-build/wave-downloads/` right now:** **142 files**, directory total **5,084,267,820 bytes**. MATCHES the inventory file's 142 lines.
- **Distinct product IDs with a ZIP:** reported 119 (counts report: "118 numbered products + #529") → disk **115 distinct product IDs** (501–511, 513–525, 527–532, 542, 545–628, incl. #529 and #530). **CONTRADICTION → G-01.**
- **Non-product ZIPs inside the 142:** 3 — `GEMINI_MUSE_AUTONOMOUS_BRIDGE_v1_0_0.zip` · `PROVADIA_P0_AUTONOMOUS_GEMINI_WORKER_v1_0_0.zip` · `PROVADIA_Universal_Platform_Specimen_v0.1.0_Source.zip`. The remaining 139 ZIPs map onto the 115 product IDs (version variants included).
- **Catalogue products in the built range with NO ZIP on disk:** #512, #526, #533, #534, #535, #536, #537, #538, #539, #540, #541, #543, #544 → NOT BUILT (no package) → G-10.
- **Not-yet-built count:** reported 326 (= 445 − 119) → disk: 445 − 142 distinct products with any artefact = **303 with nothing at all**; 445 − 115 = **330 with no ZIP package**. Neither disk figure equals 326. **CONTRADICTION → G-02.** (Arithmetic: 115 wave + 26 stage-1 + 1 #927 = 142 distinct; 445 − 142 = 303.)
- **Stage-1 bank:** reported 26 products → disk **26 folders**. MATCHES.
- **Live shelf (53):** the only disk source is the counts report's own sentence. No shelf manifest listing the 53 was found in this sweep. UNVERIFIED from disk → G-05.

---

## PACKAGE C — MANUFACTURED PACKAGES + EXAMINATION RECORDS

### C.1 Manufactured packages

- **Location:** `~/workspace/newwave/next-build/wave-downloads/` — **142 ZIPs, 5,084,267,820 bytes total**, 115 distinct product IDs (#501–#628 range; full ID list counted in B.1).
- **Hash register:** `~/workspace/captain/INVENTORY_142_ZIPS_SHA256_2026-12-03.txt` (142 lines) — cited, not re-derived (the 4.8 GB was not re-hashed wholesale).
- **Spot verification this pass (3 ZIPs hashed fresh and compared against the register):**
  - `PROVADIA_501_CINEMATIC_RECONSTRUCTION_PACKAGE.zip` — fresh sha256 `1c175ae4c834655c1a3909f58f6210f5b140e9e09e13ff4e557dff4778926324` — **matches register**.
  - `PROVADIA_528_INTERACTIVE_WORLD_MAP_CANDIDATE.zip` — fresh sha256 `0b5343e6d02617892cac9d62057cd978ebfc49a28152a135b00333b3f12f60ee` — **matches register**.
  - `PROVADIA_553_COMPLETE_PRODUCT_PACKAGE_v1_0.zip` — fresh sha256 `ca9e89ce46e40ec7ea8cf452861df5de9e770bccd7c893f76398b32aa60890a0` — **matches register**.
- **Stage-1 source bank (software, not ZIP packages):** `~/workspace/newwave/next-build/stage1-bank-2026-12-03/` — 26 product folders, 275 files total including `_evidence/`.
- **Packages held outside wave-downloads:**
  - `~/workspace/captain/PROVADIA_927_SOFTWARE_RELEASE_EXAMINER_v1_0_0.zip` — 71,871 B — sha256 `30ce42692df36c65d813c3db6ec699803ecd4cba2e945772d6d601634885ccd6`
  - `~/workspace/captain/PROVADIA_927_PRESENTATION_v0.2.zip` — 281,707 B — sha256 `99822927d00cc476e9b3c93417c3238c643f375defd0c146708644e00ee16a31`
  - Accepted verifier tools (Guardian-built, captain-accepted): `~/workspace/captain/accepted-tools/two-verifiers/PROVADIA_TWO_VERIFIERS_v1.0.zip` sha256 `75dfa1645a438a07435dd2c5a0ccba38ffbbe256c88451ce5ca1511f68efb9f3` · `…/PROVADIA_TWO_VERIFIERS_v1.0.1.zip` sha256 `dae8ea1ac7befe901966a2df12423edb3ff9013758ee2c227ea44bc93c3ce463` · `~/workspace/captain/accepted-tools/two-verifiers-v102/PROVADIA_TWO_VERIFIERS_v1.0.2.zip` sha256 `ba6cce4ad0d33ca27e9988132fe18d9e95f24eba6cc7553888f3a7de41a0513b` · `~/workspace/captain/accepted-tools/two-verifiers-v103/PROVADIA_TWO_VERIFIERS_v1.0.3.zip` sha256 `19f87476107566ba2043dba03eb368d1e7a6b8f5ff9e3903ab476fb4b70a7058`

### C.2 Examination records on disk

| File | Bytes | Modified (UTC) | Scope |
|---|---|---|---|
| `~/workspace/newwave/next-build/exam-wave-2026-12-02/EXAM_SIX_594_595_597_598_600_615.md` | 2,595 | 2026-12-03 00:53 | Bench examination of 6 packages (#594 #595 #597 #598 #600 #615) — mechanical/text layers only; NO PASS issued |
| `~/workspace/captain/EVIDENCE_528_PACKAGE_2026-12-03.md` | 4,073 | 2026-12-03 15:20 | #528 evidence package incl. defect ledger D1–D6 |
| `~/workspace/captain/CAPTAIN_ACCEPTANCE_927_PRESENTATION_V02_2026-12-03.md` | 1,639 | 2026-12-03 20:13 | #927 presentation v0.2 acceptance (candidate scope) |
| `~/workspace/captain/CAPTAIN_ACCEPTANCE_VERIFIER_PROTOTYPE_2026-12-03.md` | 1,915 | 2026-12-03 16:40 | Verifier prototype acceptance |
| `~/workspace/captain/CAPTAIN_ACCEPTANCE_TWO_VERIFIERS_V1_2026-12-03.md` | 3,605 | 2026-12-03 17:51 | Two Verifiers v1.0 acceptance |
| `~/workspace/captain/CAPTAIN_ACCEPTANCE_TWO_VERIFIERS_V101_ADDENDUM_2026-12-03.md` | 1,339 | 2026-12-03 18:03 | v1.0.1 addendum |
| `~/workspace/captain/CAPTAIN_ACCEPTANCE_TWO_VERIFIERS_V102_2026-12-03.md` | 1,691 | 2026-12-03 18:59 | v1.0.2 acceptance |
| `~/workspace/captain/CAPTAIN_ACCEPTANCE_TWO_VERIFIERS_V103_2026-12-03.md` | 2,385 | 2026-12-03 19:23 | v1.0.3 acceptance |
| `~/workspace/captain/W27_SPEC_CAPTAIN_EXAMINATION_2026-12-03.md` | 2,070 | 2026-12-03 19:34 | Captain's examination of the W27 Guardian spec |

**Examination coverage gap:** beyond the six benched packages, #528, #927 and the verifier tools, **no individual examination record exists on disk for the other ~109 packaged products**. The counts report itself records them as UNEXAMINED. → G-11

---

## PACKAGE D — 27-WORLD REGISTER SOURCES

| File / folder | Bytes | Modified (UTC) | Notes |
|---|---|---|---|
| `~/workspace/newwave/next-build/FOUNDATIONAL_VISION_REGISTER.md` | 121,838 | 2026-12-03 01:53 | The founding register (FVR entries; 74 "FVR-" references counted in file) |
| `~/workspace/newwave/next-build/platform-mastery/DIGITAL_CITY_BUILD_REGISTER.md` | 9,234 | 2026-12-03 03:47 | Digital City build register |
| `~/workspace/newwave/next-build/world-assembly/PLACEMENT_MAP_W01-W08.md` | — | — | Placement map, Worlds 01–08 only |
| `~/workspace/newwave/next-build/world-assembly/w01/` … `w08/` | — | 2026-11-30 → 2026-12-01 | Each holds an assembly record (e.g. `W01_ASSEMBLY_RECORD_2026-11-30.md`, `W02_ASSEMBLY_RECORD_2026-12-01.md`) + section HTML + posters |
| `~/workspace/newwave/next-build/world-assembly/w26/` | — | 2026-11-30 → 2026-12-01 | Sovereign Estates: spec examinations v1.2–v1.5, founder amendment, build plan, captain reviews (14+ files) |
| `~/workspace/newwave/next-build/world-assembly/w27/` | — | 2026-12-02 → 2026-12-03 | 2 files: `W27_GLOBAL_MERCHANT_ALLIANCE_MASTER_2026-12-02.md` · `W27_GUARDIAN_CONSOLIDATED_MASTER_SPECIFICATION_v0.1.0_2026-12-03.md` |
| Captain's world prompt/map files | — | — | `~/workspace/captain/W01_KINGDOM_SCENES_3_TO_6_PROMPTS_2026-11-30.md` (3,586 B) · `W05_UMBRELLA_GALAXY_MAP_AND_PROMPTS_2026-12-01.md` (6,706 B) · `W09_SOFTWARE_FACTORY_MAP_AND_PROMPTS_2026-12-01.md` (7,656 B) · `W15_INTELLIGENCE_UNIVERSE_PROMPT_2026-11-30.md` (1,519 B) · `W22_CAPTAINS_OUTPOST_PROMPT_2026-11-30.md` (1,521 B) · `W26_LOST_WONDERS_PRODUCTION_BANK_2026-12-01.md` (8,218 B) |

**Worlds with NO folder in world-assembly/:** W09, W10, W11, W12, W13, W14, W15, W16, W17, W18, W19, W20, W21, W22, W23, W24, W25 — **17 worlds have no assembly folder or inventory** (W09/W15/W22 exist only as captain prompt files above).
**Product→world mapping:** no file on disk maps the 445 catalogue products to the 27 worlds. The catalogue's `group` field is a sector label, not a world assignment. → G-12, G-13

---

## PACKAGE E — GEMINI PRODUCTION EVIDENCE (the actual manufacturing instructions)

| File / folder | Bytes | Modified (UTC) | Notes |
|---|---|---|---|
| `~/workspace/newwave/next-build/fillup-2026-12-01-acct2/` | 106 files | 2026-12-01 → 2026-12-03 | The commission library: **102 PROMPT_*.txt** files, of which **40 are *_NEWLINE.txt** full commissions and **26 are *_STAGE1.txt** stage-1 commissions |
| `~/workspace/newwave/next-build/fillup-2026-12-01-acct2/FILLUP_PROMPTS_595_602.txt` | 74,393 | 2026-12-01 23:36 | Combined fill-up prompt file (#595–#602) |
| `~/workspace/newwave/next-build/fillup-2026-12-01-acct2/build_fillup_prompts.py` | 9,124 | 2026-12-01 23:36 | The script that generates the prompt files |
| `~/workspace/newwave/next-build/fillup-2026-12-01-acct2/STAGE2_BLOCK_TEMPLATE.txt` | 2,490 | 2026-12-03 20:20 | Stage-2 presentation block template (written, never fired — founder gate) |
| `~/workspace/newwave/next-build/fillup-2026-12-01-acct2/STAGE2_RIDERS.txt` | 1,514 | 2026-12-03 20:20 | Stage-2 correction riders for #631, #635, #640 |
| `~/workspace/newwave/next-build/fifty-prompts-2026-12-01/build_prompts.py` | 43,311 | 2026-12-01 15:38 | Generator for the original fifty-prompts wave |
| `~/workspace/newwave/next-build/fifty-prompts-2026-12-01/EXAMINATION_CHECKLIST_FULL_STACK.md` | 1,903 | 2026-12-02 21:10 | The full-stack examination checklist (the PASS standard) |
| `~/workspace/newwave/next-build/fifty-prompts-2026-12-01/WAVE_LOG.md` | 149,252 | 2026-12-03 20:20 | Production evidence log: app/task IDs per product (e.g. #653 app/f6391b36cdc7aa86), sweep verdicts, bench results |
| `~/workspace/newwave/next-build/wave-downloads/SHA256SUMS_extraction_2026-12-02_acct1.txt` | — | 2026-12-02 | Per-account extraction hash record — Account 1 |
| `~/workspace/newwave/next-build/wave-downloads/SHA256SUMS_extraction_2026-12-02_acct2.txt` | — | 2026-12-02 | Per-account extraction hash record — Account 2 |

### E.1 What the prompts actually contain — two samples read this pass

**Sample 1 — full commission:** `PROMPT_653_NEWLINE.txt` (53 lines, 10,671 B). Section headers, verbatim, in order:
"PROVADIA — NEW LINE COMMISSION — THIS PRODUCT IS BUILT UNDER THE NEW DESIGN LAW" · "1. THE FORM LAW" · "2. ONE DESIGN, THREE LIVES" · "3. SOLNIK INSIDE" · "4. QUALITY + MOTION" · "5. FUNCTION BEFORE DECORATION (Guardian condition G01)" · "=== THE COMMISSION ===" · "PROVADIA — SINGLE-PRODUCT COMMISSION — 653 · Multi-Wallet Monitoring Workspace" · "FOUNDER'S QUALIFICATION — READ FIRST" (items 1–6: 4K quality · no visual = no pass · build your own gate · nothing claimed that is not there · the presentation · price) · "THE STANDING ENGINEERING LAWS" (frame-rate · input · validation · randomness · text safety · exports · zero external requests · default view · architecture · acceptance discipline · visual bar) · "DELIVERY FORM:" · "THE PRODUCT:" · "SOLNIK INSIDE — THE 501 TEMPLATE PILLARS".

**Sample 2 — stage-1 commission:** `PROMPT_653_STAGE1.txt` (35 lines, 6,029 B). Same design-law head and commission head, then: "=== STAGE 1 OF 7 — SOFTWARE CONSTRUCTION ONLY (founder/Guardian stage discipline, 2026-12-03) ===" + the standing engineering laws.

**Plain finding (§9 of the order):** the prompts are **complete, self-contained engineering commissions — not title-only generation.** They carry the full design law, engineering laws, delivery form and acceptance discipline. However, the product-specific content inside the sampled commission is limited to: product number, name, catalogue line ("Catalogue A2 · Sector F · state RESEARCHED"), the named house form, and **one paragraph** under "THE PRODUCT:". **No competitor analysis, no demand evidence and no commercial justification is included in the prompt** — because none exists on disk to include (see G-07/G-08). Per-account separation of job evidence is partial: WAVE_LOG records app IDs per product for the stage-1 line, and per-account extraction hash files exist for the December 2 wave; a complete per-account job register for all 142 ZIPs does not exist on disk. → G-14

---

## PACKAGE F — PLATINUM-PRISTINE + ONE DESIGN, THREE LIVES SPECIFICATIONS

| File | Bytes | Modified (UTC) | Notes |
|---|---|---|---|
| `~/workspace/newwave/next-build/platform-mastery/FOUNDER_DIRECTIVE_NEW_PRODUCTION_STANDARD_2026-12-02.md` | 6,673 | 2026-12-02 06:18 | The Platinum-Pristine founder directive (10-point examination) |
| `~/workspace/newwave/next-build/TEMPLATE_501_SIGNATURE.md` | 29,600 | 2026-12-01 20:19 | The #501 signature template (Solnik inside pattern) |
| `~/workspace/newwave/next-build/platform-mastery/FORM_REGISTER.md` | 3,207 | 2026-12-03 01:53 | The Form Register — contains **Entry 001 only** (The Eye of Eternity); its own text states the full build-out "remains the captain's owed work" → G-15 |
| `~/workspace/newwave/next-build/platform-mastery/GUARDIAN_DESIGN_LAW_EXAMINATION_2026-12-02.md` | 2,903 | 2026-12-02 23:50 | The Guardian's design-law examination (G01–G08) |
| `~/workspace/newwave/next-build/platform-mastery/FOUNDER_DIRECTIVE_ENTERING_THE_LIVING_CIVILIZATION_2026-12-02.md` | 5,278 | 2026-12-02 19:33 | Living Civilization directive (Three Lives context) |
| `~/workspace/newwave/next-build/platform-mastery/COMPLETE_HOUSE_BRIEF_FOR_BUILDING_SEATS_2026-12-02.md` | 6,113 | 2026-12-03 02:23 | The complete house brief for building seats |
| `~/workspace/newwave/next-build/platform-mastery/FOUNDER_ORDER_OPERATION_PLATINUM_GARAGE_2026-12-03.md` | 17,021 | 2026-12-03 21:29 | This order itself |

---

## PACKAGE G — CONSOLIDATED GAP LIST (missing · unverified · not built · origin unresolved · contradictions)

- **G-01 CONTRADICTION:** Counts report claims 119 distinct manufactured products (118 numbered + #529); disk count of distinct product IDs with ZIPs in wave-downloads is **115**. Four claimed products have no corresponding ZIP identity on disk.
- **G-02 CONTRADICTION:** Counts report claims 326 not-yet-built; disk gives **303** products with no artefact of any kind and **330** with no ZIP package. The figure 326 reconciles with neither.
- **G-03 CONTRADICTION:** catalogue.json's own `built` flag is true for only **2 of 445** entries (#501, #502) while 142 distinct products hold artefacts on disk. The catalogue (generated 2026-11-29, predating the wave) does not reflect manufacturing state.
- **G-04 CONTRADICTION (historical):** The catalogue's own backups disagree with the current file and each other — 423 entries (#501–#923, 2026-12-02) → 443 entries (#501–#943) → 445 entries (#501–#945). Any earlier statement of "445 products" dated before the Eye revision is not supported by the file of its date.
- **G-05 UNVERIFIED:** "53 products live on the Grand Library shelf" — asserted in PRODUCT_COUNTS_REPORT_2026-12-03.md as verified 2026-12-01; no disk record found in this sweep independently lists which 53.
- **G-06 UNVERIFIED:** The exact number of standalone software products (vs services, mechanisms, bundles, character products, assets) cannot be determined from catalogue.json — the file has no type field. Group counts show at minimum 12 service offers, 1 NFT line entry, 6 named bundles/flagships and 11 character-tier entries inside the 445.
- **G-07 MISSING:** Per-product original research documents for the general catalogue (#501–#923, lines A1–B6) — none found on disk in newwave/, captain/ or goals/. The only research-grade documents found cover #924–#943 (HIGH_TICKET_RESEARCH_GUARDIAN_2026-12-02.md) and #944–#945 (EYE_OF_ETERNITY_MASTER_2026-12-02.md).
- **G-08 MISSING:** Per-product commercial justification and competitor analysis — none exists on disk for any product outside the Lamborghini Collection document. Catalogue entries carry name, one-line and capabilities only.
- **G-09 UNVERIFIED:** Pricing justification — no pricing research on disk except the Lamborghini Collection document. Prices for the general catalogue exist only inside builds, listings and prompts.
- **G-10 NOT BUILT:** #512, #526, #533–#541, #543, #544 — catalogue products inside the otherwise-built 501–628 range with no package on disk.
- **G-11 UNEXAMINED:** ~109 of the 115 packaged products have no individual examination record on disk. Examination records exist only for #594/#595/#597/#598/#600/#615 (mechanical layers, no PASS), #528 (evidence package), #927 and the verifier tools.
- **G-12 MISSING:** Individual world registers/inventories for Worlds 09–25 — no folders exist in world-assembly/ for W09–W25 (17 worlds). W26 and W27 hold master/spec documents but no product-mapping inventory.
- **G-13 MISSING:** The product→27-world mapping required by §2/§8 of the order — no file on disk assigns the 445 products to worlds.
- **G-14 PARTIAL:** Per-account (Gemini Account 1 vs Account 2) production evidence — WAVE_LOG app IDs cover the stage-1 line; per-account extraction hash files cover the Dec 2 wave; no complete per-account job register for all 142 ZIPs exists on disk.
- **G-15 INCOMPLETE (per its own text):** FORM_REGISTER.md contains one entry (001 — Eye of Eternity). The forms of the 38 new-design products (#617–#654) are not yet harvested into the register; the register itself records this as owed work.
- **G-16 NOT BUILT:** Stage-2 (presentation layer) for all 26 stage-1 products — template and riders exist on disk; zero stage-2 deliveries exist. (Held by the founder's visual-approval gate of 2026-12-03 — recorded as state, not as a defect claim.)
- **G-17 ORIGIN UNRESOLVED:** The upstream origin documents for the catalogue pool data (catalogue-data.js, generated 2026-11-29) — the research sessions that produced the 445 names/one-lines/capabilities are not preserved as documents on disk; the .js data file is the earliest surviving record.
- **G-18 UNVERIFIED:** Certified-finished count is 0 by the full standard — consistent everywhere it is stated, but no per-product passport (§12 of the order) exists on disk for ANY product, so no product's full-standard status is documented field-by-field.
- **G-19 MISSING (searched for directly, not found):** Research documents referenced by name in house records — the "CATALOGUE OF EVERYTHING" series, COMMERCIAL_RESEARCH_REPORT, MARKET_RESEARCH_2026-11-23, RESEARCH_REPORT_COMPETITIVE_INTEL_2026-11-23, THE_MASTER_RESEARCH_PLAN_2026-11-28, GRAND_LIBRARY_CATALOGUE_MASTER, FOUNDER_CATALOGUE_MASTER / _MASTER2, LAMBORGHINI_RESEARCH_PACKET_FROM_GEMINI_2026-11-25, THE_WHOLE_STORY_RESEARCH_BIBLE_2026-11-27 — a direct filename search across `~/workspace/newwave` on 2026-12-03 located **none of them** on disk. If they exist, they exist outside the searched trees; on the evidence available here they are MISSING, and nothing in this index relies on them.

— End of index. Compiled from disk observation only; no record in this index was created, recreated or completed by inference.
