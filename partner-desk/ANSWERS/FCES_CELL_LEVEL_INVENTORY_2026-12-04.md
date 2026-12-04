# FCES CELL-LEVEL CAPABILITY INVENTORY — 2026-12-04

**Programme:** FCES-001 — Functional Civilization Engineering
**Requirement:** Guardian HQ examination, 2026-12-04 09:13 CT — expand the accepted row-level inventory (13 candidate rows + 8 FCES packages) into individual capability claims, each with evidence, so a real denominator exists.
**Companions:** `FCES_CAPABILITY_INVENTORY_PLAN_2026-12-04.md` (method + row-level first pass) · `FCES_INVENTORY_ADDENDUM_2026-12-04.md` (row-level corrections). This document does not rewrite either; it is the cell-level pass the plan's §4 step 2 called for.
**Source of record:** `~/workspace/captain/recovered-specs-2026-12-04/PROVADIA_FCES_001_SPECIFICATION_CHAT_EXTRACTION_2026-12-04.md` (24,633 B, sha 2e995459…). The recovered original is NOT edited.
**Method:** the accepted plan's §2 method, unchanged. One capability claim = one cell-level assertion, taken from (a) FCES §1's "Verified Capabilities Present" column (Part A), (b) FCES §2's "Reused Foundation" column for FCES-01…08 (Part B), (c) the missing side — FCES §1's "Missing Functional Layer" column and FCES §2's "Genuinely Missing Delta" column (Part C). Every row below traces to a spec statement; no claim was invented. Where one capability is restated in both §1 and §2 it is counted in both parts and cross-referenced — the denominator counts spec claims, per the accepted method.
**Evidence standard:** EVIDENCED = a house artifact on the captain's bench backs the claim (path + SHA-256 recorded; package contents inspected this pass, not merely the archive's existence). PARTIAL = some backing exists but the standalone artifact, the named module, or the exact printed figure is not on the bench. MISSING = no artifact located; the claim rests on the author's statement alone (existing side) or the absence is confirmed (missing side). For Part C the claim under test is the author's "this is missing": EVIDENCED would mean a banked artifact refutes the absence; PARTIAL means partial house coverage was found; MISSING means the absence stands.

## DENOMINATOR — stated before any count

**156 capability claims were enumerated in total: 74 existing-side claims (Parts A + B) and 82 missing-side claims (Part C).**

| Part | Claims | EVIDENCED | PARTIAL | MISSING |
|---|---|---|---|---|
| A — §1 "Verified Capabilities Present" (13 rows expanded) | 51 | 31 | 17 | 3 |
| B — §2 "Reused Foundation" (FCES-01…08) | 23 | 17 | 6 | 0 |
| C — Missing side (§1 missing layers 36 + §2 deltas 46) | 82 | 0 | 30 | 52 |
| **Total** | **156** | **48** | **53** | **55** |

**The 38% / 62% claim remains UNVERIFIED.** No percentage is computed or validated in this document. The author's "surface area" was never defined (per-system? per-capability? weighted?), so no ratio of the counts above is the author's metric, and none is offered as one. What now exists — and did not before — is the denominator itself: 156 individually evidenced claims from which any future split must be computed and printed alongside its numbers.

**Package-existence check (separate unit, not in the 156):** the FCES-00 spine (`@provadia/fces-kernel`) and all eight `@provadia/fces-*` delta packages are **9 of 9 MISSING** — no such package exists on any bench (workspace search, 2026-12-04). They are the manufacturing proposal, not existing software. This is consistent with FCES's own posture (manufacturing awaiting Guardian clearance).

---

## PART A — FCES §1 "Verified Capabilities Present", expanded (51 claims)

### Row 1 — Living Architecture Mechanism v1.0.1 · package `captain/WORLD01_CODEX_ARCHIVE/06-mani-projects-source/provadia_living_architecture_mechanism_v1_0_1.zip` · sha fb46149f0436f08f… (Exam 027, 16/16 gates)

| ID | Claim (FCES §1, audit table, row 1) | State | Evidence |
|---|---|---|---|
| A1.1 | 6-strata separation / revelation / reassembly | EVIDENCED | `src/core/LivingArchitectureMechanism.mjs` + strata code across `src/core/` in the package above |
| A1.2 | Nested Matrix4 restore at 0.00e+0 | EVIDENCED | Package `TEST_EVIDENCE.txt` records the 0.00e+0 restore result |
| A1.3 | Möller–Trumbore raycast (occlusion-aware) | EVIDENCED | `src/vendor/offlineRayIntersector.mjs` + mechanism core in the package above |
| A1.4 | SafeDOMRenderer satellites | EVIDENCED | `src/core/SafeDOMRenderer.mjs` + `src/core/SatelliteProjectionEngine.mjs` in the package above |
| A1.5 | Reduced-motion support / restoration | EVIDENCED | `reducedMotion` handling in `src/core/LivingArchitectureMechanism.mjs` |

### Row 2 — Native Architecture Toolkit v0.1.0 · package `captain/WORLD01_CODEX_ARCHIVE/06-mani-projects-source/provadia_native_architecture_toolkit_v0_1_0.zip` · sha 0edd8e5210630e6a… (Exam 028, 17/17 gates)

| ID | Claim (FCES §1, row 2) | State | Evidence |
|---|---|---|---|
| A2.1 | Parametric columns / domes / stairs | EVIDENCED | `src/geometry/ProceduralArchitecture.mjs` (column/dome/stair generators) |
| A2.2 | 6 PBR materials | EVIDENCED | `src/materials/PhysicalMaterialLibrary.mjs` — exactly six named materials (Carved Temple Sandstone · Crystalline Turquoise Water · Iridescent Architectural Crystal · Polished Veined Stone Marble · Reflective Sanctuary Mosaic · Satin Struck Gold) |
| A2.3 | 240 Hz water | EVIDENCED | `src/water/WaterCirculationSystem.mjs` (240 Hz) + `evidence/MEASURED_VS_TARGET_REPORT.json` |
| A2.4 | WalkableInteriorSystem | EVIDENCED | `src/interiors/WalkableInteriorSystem.mjs` (also Part B, B1.2) |
| A2.5 | ComponentIdentityRegistry | EVIDENCED | `src/core/ComponentIdentityRegistry.mjs` |
| A2.6 | Mobile .glb export (printed figure: 75.5%) | PARTIAL | `src/export/EditableGLBExporter.mjs` + `GLBValidator.mjs` + banked mobile example `examples/output/toolkit_reference_pavilion_mobile.glb` — the export capability is evidenced; the exact "75.5%" figure was not reproduced from the measured report this pass |

### Row 3 — Interactive Architecture Engine · package `captain/a1-systems-2026-12-04/PROVADIA_Interactive_Architecture_Engine_v1.0.0.zip` · sha 685a0701df2e18d0… (extracted + bench-examined 2026-12-04)

| ID | Claim (FCES §1, row 3) | State | Evidence |
|---|---|---|---|
| A3.1 | `provadia.world_brick_adapter.v2` snap grids | PARTIAL | Brick placement with `brick_manifest` + a snap-grid reference is present in the #504 package (`newwave/next-build/wave-downloads/PROVADIA_504_COMPLETE_PRODUCT_PACKAGE_v1_0.zip`, sha d5be5fed0d0a…), which FCES cites as this row's product evidence; the named `world_brick_adapter.v2` module is not separately banked, and the IAE package itself contains no brick adapter (its "snap" hits are *snapshots*) |
| A3.2 | OBB placement validation | PARTIAL | Bounding-volume code present in IAE `src/architecture/EditableArchitectureKernel.js`; OBB specifically not confirmed by name in the package |
| A3.3 | Room block assembly | PARTIAL | Block/brick assembly present in the #504 kit (same package as A3.1); not a distinct module inside the IAE package |

### Row 4 — Procedural Architectural Toolkit (G1-01) · package `captain/a1-systems-2026-12-04/provadia-g1-01-architectural-toolkit.zip` · sha 969942c5ec9ae1b5…

| ID | Claim (FCES §1, row 4) | State | Evidence |
|---|---|---|---|
| A4.1 | Parametric architectural mesh generation | EVIDENCED | `src/components/` (Column · Dome · StaircaseAndBalcony · ArchAndVault · InteriorHallAndPalace · FloatingIsland) + `src/geometry/KernelBufferBuilder.js`, with the package's executed verification suite |
| A4.2 | manifold-3d / CSG peer contracts | PARTIAL | manifold/CSG referenced in the package README, tests and `KernelBufferBuilder.js` as peer contracts; the peer-contract artefacts themselves were not separately verified this pass |

### Row 5 — Civilization Visual Library (G1-04) · package `captain/a1-systems-2026-12-04/provadia-g1-04-pbr-lighting-library.zip` · sha 07e4ff0b2786ad0d…

| ID | Claim (FCES §1, row 5) | State | Evidence |
|---|---|---|---|
| A5.1 | Design tokens #141210 / #30251B / #C9A227 | PARTIAL | A palette-token set exists in `assets/presets/material_presets.json` (e.g. #C9A472 · #D9A441 · #14161B), but the three exact hex values FCES prints are not all present as printed |
| A5.2 | GGX microfacet shaders | PARTIAL | A custom GLSL shader set ships (`shaders/`: anisotropic gold · subsurface marble vein · crystal dispersion · godray shaft · contact soft shadow); "GGX" is named nowhere in the package — GGX is the upstream three.js physical-material BRDF, not a house shader artefact |
| A5.3 | 512×512, 16× anisotropic PBR tiles | EVIDENCED | Executed `tests/python_asset_results.json`: 21 textures verified at 512x512, status PASS; anisotropy settings present in `assets/presets/material_presets.json` |

### Row 6 — Cinematic Rendering System (G1-03) · package `captain/a1-systems-2026-12-04/PROVADIA_G1_03_Cinematic_Production_System_v1_0_0.zip` · sha bae7b2a4fc8e40b4… (film defect A1S-4 open — a delivery defect of the film, not of these system capabilities)

| ID | Claim (FCES §1, row 6) | State | Evidence |
|---|---|---|---|
| A6.1 | Spline camera flights | EVIDENCED | `src/provadia-cinematic-director.js` (CentripetalCatmullRomSpline flight paths) |
| A6.2 | Bloom / tone-mapping | EVIDENCED | Director + `src/provadia-webgl2-world-renderer.js` post-processing; also exercised in the package's verification gate |
| A6.3 | WA02 dual-buffered video acts | PARTIAL | A "dual" reference exists in `provadia-webgl2-world-renderer.js`, and the WA02 v0.3.0 bench run is banked (see B6.2); the dual-buffered video-act mechanism as such was not isolated this pass |
| A6.4 | −30 dB Sound Gate | EVIDENCED | `renders/film/sound_gate_report.json` — measured, passed (peak −7.221 dBFS, 42.000 s, 48 kHz) |

### Row 7 — Deterministic 3D Cinematic Studio · **no artifact on any bench**

| ID | Claim (FCES §1, row 7) | State | Evidence |
|---|---|---|---|
| A7.1 | Integer 240 Hz micro-tick (0.000000 FPS drift) | MISSING | No studio artifact located (workspace search for the studio / shot-register artefacts, 2026-12-04) → **needs Gemini's source** |
| A7.2 | Shot Register (F0 + S1–S3) | MISSING | As A7.1 |
| A7.3 | Frame-exact 4K capture (as this studio's harness) | MISSING | As A7.1. Note: 4K capture exists elsewhere (G1-03 plates, row 6) — it is not this studio's claimed harness, so it does not evidence this claim |

### Row 8 — Environmental Rendering Toolkit (G1-02) · package `captain/a1-systems-2026-12-04/MANI_Environment_Rendering_Toolkit_G1_02.zip` · sha a46722a00e5101e4…

| ID | Claim (FCES §1, row 8) | State | Evidence |
|---|---|---|---|
| A8.1 | EWA 2D covariance Gaussian splat shader | EVIDENCED | `src/shaders/EnvShaders.js` + `src/math/PhysicsAndOptics.js` (EWA implementation) in the package above |
| A8.2 | @sparkjsdev/spark@2.4.0 (printed figure: 75.8–93.3 dB PSNR) | PARTIAL | Spark source is vendored inside Specimen v0.1.1's `SpecimenWeb/spz-bundle/vendor-src/spark-src/`, and WA02 v0.3.0 holds `captured_spark_evidence/`; but spark is **not** a dependency of the G1-02 toolkit (its `package.json` has empty dependencies and `maniEngineConstraints.gaussianSplats: false`), and the PSNR figure was not reproduced captain-side |
| A8.3 | Waterfalls | EVIDENCED | `src/shaders/EnvShaders.js` + `src/scenes/DemoSceneBuilder.js` (waterfall shader + scene) |
| A8.4 | Fog | PARTIAL | An atmospheric "Mist" shader is present in `EnvShaders.js`; a distinct fog system is not separately identified in the package |

### Row 9 — Living Heart (WA14)

| ID | Claim (FCES §1, row 9) | State | Evidence |
|---|---|---|---|
| A9.1 | Registered under W26 Spec v1.5 §4 as sacred excluded heartbeat infrastructure (WA14) | EVIDENCED | `provadia-register.js` inside Specimen v0.1.1 (`pwa/provadia-register.js`, sha 359e536013489563…): WA14 "Living Heart", `deedStatus: 'excluded'`, "sacred infrastructure". The row was PARTIAL at row level because of its missing side (standalone spec, C9.2) — the registration claim itself is evidenced |

### Row 10 — Solnik Infrastructure (MCR-0150 + PCN-0141) · source set `newwave/next-build/foundation-integrated-2026-11-29/shared-intelligence/` (`provadia_providers.js` sha bc393d72a654dfb0… · gateway · shim · shared_boot · interfaces/ · tests/ · own SHA256SUMS.txt · EXECUTED_TEST_RESULTS.txt) + canonical component `captain/canonical-solnik-component/`

| ID | Claim (FCES §1, row 10) | State | Evidence |
|---|---|---|---|
| A10.1 | 8-provider BYOK transport | PARTIAL | The BYOK provider transport is banked and executed-tested in the source set above (provider registry with apiKey/baseUrl entries throughout `provadia_providers.js`); the exact count of 8 is the author's figure and was not independently recounted this pass (same treatment as A2.6's printed figure) |
| A10.2 | 100% offline Built-In Mind | EVIDENCED | Offline operation in `provadia_providers.js` + the set's offline regression artefacts and executed test results |
| A10.3 | ZERO-COST LOCK | EVIDENCED | "Zero-Cost" lock present in `provadia_gateway.js`, `provadia_providers.js`, `provadia_shim.js` |
| A10.4 | SHOW / PURGE / TEST (config command set) | PARTIAL | PURGE located in `provadia_gateway.js`; TEST located in gateway + shim; SHOW not located by name this pass |
| A10.5 | W28-08 key firewall | PARTIAL | "Firewall" is referenced in W28-08's palace dashboard (`w28_08_palace_dashboard.html`, Line A package, Part A row 11) and the W28-06 security chamber is banked; a distinct key-firewall module is not separately identified |

### Row 11 — World 28 Financial Infrastructure (W28-01–08) · Line A package `newwave/next-build/world-assembly/w28/deliveries-2026-12-03/PROVADIA_WORLD28_SOVEREIGN_FINANCE_PCN-20261204-0002_FOUNDER_CHAT.zip` · sha 3314ecc1b451ba7d… · Line B package sha bd85d8fad10cecbe… (both banked). *Caveat: Guardian examinations PG-042–PG-045 record behavioural defects in Line A; those findings stand separately — this row evidences that the claimed modules exist, not that they are defect-free.*

| ID | Claim (FCES §1, row 11) | State | Evidence |
|---|---|---|---|
| A11.1 | Non-custodial Ed25519 / AES-GCM vault | EVIDENCED | `src/w28_01_wallet_engine.mjs` (Ed25519 + AES-GCM) in Line A |
| A11.2 | SHA-256 receipts | EVIDENCED | `src/w28_02_balance_history.mjs` in Line A |
| A11.3 | Solana Pay QR | EVIDENCED | `src/w28_03_transfer_prep.mjs` in Line A |
| A11.4 | DEX router | EVIDENCED | `src/w28_04_dex_router.mjs` + `src/w28_05_defi_gateway.mjs` in Line A |
| A11.5 | SetAuthority blocker | EVIDENCED | `src/w28_06_security_chamber.mjs` in Line A |
| A11.6 | Kora fee simulator | EVIDENCED | `src/w28_07_fee_abstraction.mjs` in Line A |

### Row 12 — MANI Engine Native Capabilities · record-level by design (the capability runs on the founder's workstation; no shippable artifact exists)

| ID | Claim (FCES §1, row 12) | State | Evidence |
|---|---|---|---|
| A12.1 | Single-scene Three.js HTML authoring (17 MCP tools) | PARTIAL | `captain/MANI_CODEX_HANDOVER_2026-12-03.md` (sha d8cfd97e84a368…) + live MCP proof 2026-12-02 |
| A12.2 | Walkable WASD / look / run / jump | PARTIAL | Same record as A12.1 |
| A12.3 | Lighting / bloom pipeline | PARTIAL | Same record as A12.1 |
| A12.4 | Scene & playback validators | PARTIAL | Same record as A12.1 |

### Row 13 — Universal Platform & Gen-I Engines · Specimen `your_files/PROVADIA_Universal_Platform_Specimen_v0.1.1_CAPTAIN_FIX.zip` · sha d56e6c7ee524b9ed… · PG-031 packages `captain/pg031-corrections/packages/`

| ID | Claim (FCES §1, row 13) | State | Evidence |
|---|---|---|---|
| A13.1 | WA01–WA26 register | EVIDENCED | `pwa/provadia-register.js` inside the Specimen (sha 359e536013489563…) |
| A13.2 | GN-078 cache guard | EVIDENCED | Specimen `pwa/sw.js` + `pwa/index.html` cache-guard code; also B4.1 |
| A13.3 | VERITAS-PROVER audit chain | EVIDENCED | `veritas_prover.py` (prev_hash chain) in `PG031_VERITAS-PROVER_CORRECTED_v1_0_0.zip` (sha c395bb8734df016f…); also B4.2 |
| A13.4 | CRUCIBLE-ADVERSARY ACLs | EVIDENCED | `crucible_adversary.py` (ACL / permission code) in `PG031_CRUCIBLE-ADVERSARY_CORRECTED_v1_0_0.zip` (sha 03f88ebef02fae97…); also B7.1 |
| A13.5 | NOMOS-HYPERVISOR journal | EVIDENCED | `nomos_hypervisor.py` (journal) in `PG031_NOMOS-HYPERVISOR_CORRECTED_v1_0_0.zip` (sha 0efdace96f74c45e…) |

---

## PART B — FCES §2 "Reused Foundation" per package, expanded (23 claims)

Source: FCES §2, delta table, "Reused Foundation" column. "Dup of" = the same capability already counted in Part A; it is counted here too because FCES states it again as this package's foundation (accepted method, §2 of the plan).

| ID | Package | Claim (FCES §2, Reused Foundation) | State | Evidence |
|---|---|---|---|---|
| B1.1 | FCES-01 | LivingArchitectureMechanism v1.0.1 | EVIDENCED | Dup of A1.1–A1.5; package sha fb46149f0436f08f… |
| B1.2 | FCES-01 | WalkableInteriorSystem | EVIDENCED | Dup of A2.4; `src/interiors/WalkableInteriorSystem.mjs` in the NAT package |
| B2.1 | FCES-02 | provadia-register.js | EVIDENCED | Specimen `pwa/provadia-register.js`, sha 359e536013489563… (also A13.1) |
| B2.2 | FCES-02 | #528 graph math | EVIDENCED | `newwave/next-build/wave-downloads/PROVADIA_528_INTERACTIVE_WORLD_MAP_CANDIDATE.zip` (sha 0b5343e6d0261789…) — graph/node/edge content throughout + `EXECUTED_VERIFICATION_RUN_528.txt` |
| B2.3 | FCES-02 | NOMOS-HYPERVISOR rollback | PARTIAL | The NOMOS journal is evidenced (A13.5); **rollback is not located anywhere in the NOMOS package** — a full-text search of the corrected package found zero "rollback" / "retry" hits. Journal-based recovery is the nearest capability; the rollback function as named is not on the bench |
| B3.1 | FCES-03 | WA02 423-station shelf index | EVIDENCED | WA02 v0.3.0 bench run `newwave/next-build/gemini2-v030-bench-run/` — `ASSET_MANIFEST.json` (sha 58f630fe97cb78ed…) wires `05_CATALOGUE.json` "(423 canonical entries #501–#923…)"; `VERIFICATION_RESULTS_v0_3_0.json` G-05: "All 423 product stations placed in strict ID…" |
| B3.2 | FCES-03 | #519 / #573 sockets | PARTIAL | Both product packages are banked (`PROVADIA_519_COMPLETE_PRODUCT_PACKAGE_v1_0.zip` sha 50c011573a151d99… · `PROVADIA_573_COMPLETE_PRODUCT_PACKAGE_v1_0.zip` sha 6b5629c8f293a35c8…), each with catalogue/listing data; a defined "socket" interface in them is not separately identified |
| B3.3 | FCES-03 | AURELIA-CLEARING (synthetic ledger) | EVIDENCED | `aurelia_clearing.py` (ledger + SIMULATED mode throughout) in `PG031_AURELIA-CLEARING_CORRECTED_v1_0_0.zip` (sha dfd9ff858525d114…) |
| B3.4 | FCES-03 | W28-02 / W28-07 | EVIDENCED | `w28_02_balance_history.mjs` + `w28_07_fee_abstraction.mjs` in the Line A package (A11.2 / A11.6) |
| B4.1 | FCES-04 | GN-078 cache guard | EVIDENCED | Dup of A13.2 |
| B4.2 | FCES-04 | VERITAS-PROVER hash chain | EVIDENCED | Dup of A13.3 |
| B5.1 | FCES-05 | MCR-0150 avatar | EVIDENCED | Canonical asset `captain/canonical-solnik-component/assets/MCR0150_CANONICAL_SOLNIK.jpg`, sha e9574d6f274f5f78… |
| B5.2 | FCES-05 | PCN-0141 shared-intelligence/ | EVIDENCED | Dup of A10 set — full source set banked (see Part A row 10) |
| B5.3 | FCES-05 | Template 501 | EVIDENCED | The #501 template package set is banked, e.g. `newwave/next-build/wave-downloads/PROVADIA_501_INTELLIGENCE_INTEGRATION_PACKAGE.zip` (sha 58261e75587845c8…) |
| B6.1 | FCES-06 | Exam 028 240 Hz water / reflections | EVIDENCED | Dup of A2.3 (WaterCirculationSystem) + NAT `src/lighting/CinematicLightingSystem.mjs` |
| B6.2 | FCES-06 | WA02 video / splat hooks | EVIDENCED | WA02 v0.3.0 bench run (same folder as B3.1): walkthrough film, `splats/01-splats-1.spz` (sha d0ad5915651e1c8c…), `captured_spark_evidence/` |
| B6.3 | FCES-06 | STUDIO_BIBLE Sound Gate | EVIDENCED | `newwave/next-build/studio/STUDIO_BIBLE.md` (sha 25cf1c53e1a665ec…); the gate itself measured in A6.4 |
| B7.1 | FCES-07 | CRUCIBLE-ADVERSARY ACLs | EVIDENCED | Dup of A13.4 |
| B7.2 | FCES-07 | NOMOS-HYPERVISOR retry | PARTIAL | Same finding as B2.3 — journal evidenced, retry not located in the package |
| B7.3 | FCES-07 | VERITAS-PROVER receipts | PARTIAL | The VERITAS audit chain is evidenced (A13.3), but "receipt" appears nowhere in the VERITAS package; receipts as such are evidenced in W28-02 (A11.2), a different system |
| B8.1 | FCES-08 | WA02 4 splat tiers | PARTIAL | `01-splats-1.spz` is banked (sha d0ad5915651e1c8c…, WA02 v0.3.0 bench run + marble-atlas intake copy); a 4-tier splat structure is not evidenced in the v0.3.0 manifest |
| B8.2 | FCES-08 | Exam 028 .glb LODs | EVIDENCED | NAT package: `GLBValidator.mjs` + `EditableGLBExporter.mjs`, LOD tier in `MEASURED_VS_TARGET_REPORT.json`, desktop + mobile .glb example outputs |
| B8.3 | FCES-08 | CHRONO-STRATA ring buffer | PARTIAL | "RING" appears in `gate_job07.py` inside `PG031_CHRONO-STRATA_CORRECTED_v1_0_0.zip` (sha b412ee39c5441859…); the ring is not isolated as a separately banked reusable module |

---

## PART C — The missing side, inventoried the same way (82 claims)

The claim under test in every row is FCES's own statement that the capability is absent / must be manufactured. State semantics: **MISSING** = the absence stands (nothing located on the captain's bench); **PARTIAL** = partial house coverage found (a neighbouring capability exists, but the claimed item as specified does not); **EVIDENCED** = a banked artifact refutes the absence (none found in this pass).

### C-§1 — FCES §1 "Missing Functional Layer" column (36 claims)

| ID | Absence claimed (FCES §1) | State | Bench check |
|---|---|---|---|
| C1.1 | LAM does not manage doors, switches, multi-state machines, furniture | MISSING | No ObjectFSM or object-state machine located in any extracted package (full-text search) |
| C1.2 | LAM: no continuous collision sliding | PARTIAL | Capsule collision exists in IAE `CinematicCameraAndCollision.js`; sliding not located by name |
| C2.1 | NAT: no multi-world portal routing | PARTIAL | #528 graph math / world map evidenced (B2.2); a portal routing system does not exist |
| C2.2 | NAT: no persistent object state | MISSING | No persistent object-state store located |
| C2.3 | NAT: no dynamic streaming | MISSING | No dynamic streaming located (see also C13.1) |
| C3.1 | IAE: no unified visitor ObjectFSM | MISSING | As C1.1 |
| C3.2 | IAE: no multi-modal input map | PARTIAL | Inputs exist (MANI host WASD/look, IAE navigation); a unified multi-modal input map does not |
| C3.3 | IAE: no service bindings | MISSING | FCES-07 is unbuilt (Part C-§2, D7.x) |
| C4.1 | Procedural Toolkit: zero runtime visitor state | MISSING | Nothing located |
| C4.2 | Procedural Toolkit: zero transit | MISSING | Nothing located (#528 is a map, not transit) |
| C4.3 | Procedural Toolkit: zero commerce | PARTIAL | Absent in the toolkit as claimed; house-wide, commerce primitives are evidenced in W28 (A11.x) + AURELIA (B3.3) |
| C5.1 | Visual Library: zero interaction | PARTIAL | Absent in G1-04 as claimed (read-only visual library); interaction capability is evidenced house-wide in IAE (row 3) |
| C5.2 | Visual Library: zero state persistence | MISSING | Nothing located |
| C5.3 | Visual Library: zero streaming governance | MISSING | Nothing located |
| C6.1 | Cinematic Rendering: no portal transaction safety | MISSING | Nothing located |
| C6.2 | Cinematic Rendering: no state rollback | PARTIAL | Same finding as B2.3 — NOMOS journal evidenced, rollback function not located |
| C6.3 | Cinematic Rendering: no video VRAM pooling | MISSING | Nothing located |
| C7.1 | Cinematic Studio is not an interactive multi-world visitor operating layer | MISSING | That layer is FCES itself — unbuilt (package check, 9 of 9 MISSING) |
| C8.1 | Environmental Toolkit: no 28-world diurnal clock | MISSING | Nothing located |
| C8.2 | Environmental Toolkit: no spatial audio bus | MISSING | Nothing located (the Sound Gate, A6.4, is measurement, not an audio bus) |
| C8.3 | Environmental Toolkit: no world-event scheduler | MISSING | Nothing located |
| C9.1 | Living Heart: no cross-world telemetry / epoch pub-sub bus wired | MISSING | Nothing located |
| C9.2 | Living Heart: standalone WA14 sanctuary spec unbanked | MISSING | Still unlocated captain-side → **needs Gemini's source**. (The :8793 shell *is* banked — `newwave/next-build/living-heart-prototype/demo/index.html`, sha 205853b5cc14ac4f… — but the shell is not the spec document) |
| C10.1 | Solnik infra: no spatial scene context | PARTIAL | IAE's `SolnikCompanionIntegration.js` carries scene Context; the FCES-05 serializer (D5.1) is unbuilt |
| C10.2 | Solnik infra: no FCES-02 escort | MISSING | No escort/follow binding located in the IAE companion code or elsewhere |
| C10.3 | Solnik infra: no permissioned tool broker | PARTIAL | Consent handling exists in IAE's companion code and command gating in PCN-0141 (A10.4); a tool broker as such is unbuilt |
| C11.1 | W28: no general merchant counters | MISSING | Nothing located |
| C11.2 | W28: no baskets | MISSING | No basket code in the Line A source (full-text search) |
| C11.3 | W28: no Grand Library demos | PARTIAL | Grand Library demonstration material exists (WA02 v0.3.0 walkthrough + prototype); exhibition demo chambers as FCES-03 components are unbuilt |
| C11.4 | W28: no support desks | MISSING | Nothing located |
| C12.1 | MANI: zero cross-world routing | MISSING | True of MANI as claimed; nearest house asset is #528 graph math (B2.2), which is not a MANI capability |
| C12.2 | MANI: zero persistent state | MISSING | Nothing located |
| C12.3 | MANI: zero commerce | MISSING | True of MANI as claimed (house commerce primitives: C4.3 note) |
| C12.4 | MANI: zero service APIs | MISSING | Nothing located |
| C12.5 | MANI: zero streaming | MISSING | Nothing located |
| C13.1 | Unbuilt `provadia-asset://` streaming scaffold (UPA-G16) | MISSING | FCES itself calls it unbuilt; nothing located |

### C-§2 — FCES §2 "Genuinely Missing Delta to Manufacture" column (46 claims)

| ID | Package | Delta claimed (FCES §2) | State | Bench check |
|---|---|---|---|---|
| D1.1 | FCES-01 | Spatial BVH proximity / focus zones | PARTIAL | IAE `src/interaction/ProximityAndSatelliteSystem.js` evidences proximity/focus; BVH acceleration not located |
| D1.2 | FCES-01 | Hierarchical ObjectFSM (doors, locks, switches, multi-stage machines, seating/workstations) | MISSING | As C1.1 |
| D1.3 | FCES-01 | Dynamic collider sliding | PARTIAL | As C1.2 |
| D1.4 | FCES-01 | Unified mouse/WASD/touch/ARIA action router | PARTIAL | As C3.2 — inputs exist in pieces; the unified router is unbuilt |
| D1.5 | FCES-01 | Diegetic light/audio cues | MISSING | Nothing located |
| D2.1 | FCES-02 | 28-world + room portal graph | PARTIAL | #528 graph math evidenced (B2.2); the portal graph as an FCES-02 artefact is unbuilt |
| D2.2 | FCES-02 | Safe Arrival Resolver (capsule clearance + .spz undercroft occlusion avoidance) | PARTIAL | Capsule collision (IAE) + occlusion raycast (LAM, A1.3) are the nearest kernels; the resolver is unbuilt |
| D2.3 | FCES-02 | Threshold-first volumetric seam transitions | MISSING | Nothing located |
| D2.4 | FCES-02 | Orientation compass / breadcrumbs | MISSING | Nothing located |
| D2.5 | FCES-02 | `provadia://` deep-link router | MISSING | The register exists (B2.1); no router located |
| D2.6 | FCES-02 | 2-phase failed-transition rollback | PARTIAL | As B2.3 / C6.2 |
| D3.1 | FCES-03 | Merchant counter FSM | MISSING | Nothing located |
| D3.2 | FCES-03 | Canonical catalogue.json search/filter (HELD/CANDIDATE honesty) | PARTIAL | The WA02 423-entry catalogue is banked (B3.1); a canonical catalogue.json search/filter component as specified is unbuilt |
| D3.3 | FCES-03 | Chamber demo orchestrator | MISSING | Nothing located |
| D3.4 | FCES-03 | Persistent cross-world basket | MISSING | As C11.2 |
| D3.5 | FCES-03 | PG-010 single-price display | MISSING | As an FCES-03 component, unbuilt. (Product-level price display exists across banked products; that is not this component) |
| D3.6 | FCES-03 | Synthetic order prep & SIMULATED checkout | PARTIAL | W28 transfer prep (A11.3) + AURELIA SIMULATED ledger (B3.3) evidenced; a checkout flow is unbuilt |
| D3.7 | FCES-03 | Spatial Delivery & Support Desk | MISSING | Nothing located |
| D4.1 | FCES-04 | Partitioned Personal vs. Ephemeral vs. Shared state store | MISSING | Nothing located |
| D4.2 | FCES-04 | Schema-versioned snapshots + deterministic vN → vN+1 migrations | PARTIAL | A snapshot mechanism exists in IAE (`SNAPSHOT` in `src/index.js` + docs); a versioned migration chain is not located |
| D4.3 | FCES-04 | <400 ms WebGL/WebGPU crash recovery | PARTIAL | The plan's own flagged test case (§4 step 3): NOMOS's journal (A13.5) is the nearest kernel, but it contains no rollback/recovery function (B2.3), and no <400 ms context-recovery artefact was located anywhere |
| D4.4 | FCES-04 | GDPR / 5.1.1(v) purge/export & incognito mode | PARTIAL | PURGE exists in the PCN-0141 gateway (A10.4) for the intelligence config; visitor-state GDPR export / incognito is unbuilt |
| D4.5 | FCES-04 | Vector-clock outbox sync | MISSING | Nothing located |
| D5.1 | FCES-05 | Structured spatial context serializer | PARTIAL | As C10.1 |
| D5.2 | FCES-05 | WA01 Scene 1 hard-mute | MISSING | The FCES-05 runtime binding is unbuilt (neighbouring evidence: the register's WA01/WA14 exclusions, A9.1/A13.1, and LAM's sanctuary integration candidate) |
| D5.3 | FCES-05 | FCES-02 escort navigation binding | MISSING | As C10.2 |
| D5.4 | FCES-05 | Capability-scoped action proposal & human consent card | PARTIAL | Consent handling in IAE's companion code (C10.3); the proposal/consent-card system is unbuilt |
| D6.1 | FCES-06 | WA14 Living Heart master epoch/pulse subscriber | MISSING | The subscriber is unbuilt; the pulse source itself is partial (shell banked, spec missing — C9.2) |
| D6.2 | FCES-06 | Per-world diurnal/celestial curve solver | MISSING | Nothing located |
| D6.3 | FCES-06 | Weather/wind/water/foliage uniform driver | PARTIAL | Water (A2.3) and environment shaders (row 8) are evidenced in pieces; a unified driver is unbuilt |
| D6.4 | FCES-06 | Spatial Web Audio room-acoustics mixer | MISSING | Nothing located |
| D6.5 | FCES-06 | Scheduled installations | MISSING | Nothing located |
| D6.6 | FCES-06 | Visitor proximity response | PARTIAL | IAE proximity system (D1.1) is the nearest capability; the FCES-06 binding is unbuilt |
| D6.7 | FCES-06 | Persistent event hooks | MISSING | Nothing located |
| D7.1 | FCES-07 | Versioned service contract validator | MISSING | Nothing located |
| D7.2 | FCES-07 | Declarative objectId → serviceId binding table | MISSING | Nothing located |
| D7.3 | FCES-07 | Pluggable SyntheticAdapter / RESTAdapter / MCPBridgeAdapter | MISSING | Nothing located as FCES-07 artefacts (MANI's own MCP is a host capability, A12.1, not this adapter set) |
| D7.4 | FCES-07 | Permission + rate-limit gate | PARTIAL | CRUCIBLE ACLs (A13.4) are the permission foundation; the FCES-07 gate is unbuilt |
| D7.5 | FCES-07 | Health / circuit-breaker probe | MISSING | Nothing located |
| D7.6 | FCES-07 | Auditable hash-chained operation log | PARTIAL | VERITAS hash chain evidenced (A13.3); the FCES-07 operation log is unbuilt |
| D8.1 | FCES-08 | Priority portal-cell preloader (≤2 neighbor cells resident) | MISSING | Nothing located |
| D8.2 | FCES-08 | Closed-loop p95 frame-time Auto-LOD Governor (.glb + .spz/.sog) | PARTIAL | NAT `AdaptivePerformanceGovernor.mjs` + G1-04 `QualityTierManager.js` are the nearest kernels; the governor as specified is unbuilt |
| D8.3 | FCES-08 | SHA-256 LRU asset cache (≤220 MB mobile / ≤350 MB desktop) | PARTIAL | GN-078 cache guard + Specimen service worker (A13.2); LRU eviction with the printed size caps was not verified |
| D8.4 | FCES-08 | HTML5 video decoder pool | MISSING | Nothing located (WA02 video playback exists, B6.2; a decoder pool does not) |
| D8.5 | FCES-08 | Hardware tier detector | PARTIAL | G1-04 `QualityTierManager.js` · G1-02 `PerformanceTiers.js` · NAT governor — tiering exists in pieces |
| D8.6 | FCES-08 | 3-tier graceful fallback | PARTIAL | G1-04's executed results record exactly 3 quality tiers; NAT's adaptive governor is the second neighbour; the FCES-08 fallback as specified is unbuilt |

---

## Findings that matter beyond the counts

1. **No missing-side claim was refuted.** Of 82 absence claims, zero are contradicted by a banked artifact (0 EVIDENCED in Part C). 30 have partial house coverage — neighbouring kernels exist — and 52 stand exactly as FCES states them. The author's missing list is, at cell level, honest.
2. **The existing side is real but thinner than its row labels.** At row level the count was 10 EVIDENCED of 13; at cell level the existing side is 48 EVIDENCED of 74 claims, with 23 PARTIAL — the partials concentrate in printed figures not reproduced (A2.6, A10.1), names that do not match the shipped code (A5.1 tokens, A5.2 "GGX", A3.1's adapter name), and foundations that are journals or chains rather than the rollback/retry/receipts FCES names (B2.3, B7.2, B7.3).
3. **Two named foundations do not exist under their FCES names at all:** NOMOS-HYPERVISOR *rollback* and *retry* (B2.3, B7.2) — the package ships a journal and nothing else under those words. Any FCES-02/07 design that assumes them is assuming unbuilt software.
4. **Gemini's source is still needed for exactly the same named items** the addendum left open, now at cell level: the Deterministic 3D Cinematic Studio (A7.1–A7.3) and the WA14 standalone spec (C9.2).
5. **The denominator now exists: 156 claims** (74 existing-side · 82 missing-side), each with a state and an evidence pointer. **The 38%/62% split remains UNVERIFIED** — this inventory neither confirms nor refutes it, because the author's unit ("surface area") was never defined; any future split must be computed from these 156 claims and printed with its denominator.

---

*Cell-level pass prepared by Captain Muse, 2026-12-04, under the Guardian's HQ examination requirement of 09:13 CT. Method: the accepted FCES_CAPABILITY_INVENTORY_PLAN §2. All packages inspected were read-only extractions in a scratch directory; every banked original is preserved byte-identical. No percentage invented or validated.*
