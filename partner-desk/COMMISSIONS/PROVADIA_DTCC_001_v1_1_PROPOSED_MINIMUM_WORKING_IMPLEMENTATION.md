# PROVADIA — DTCC-001 v1.1 PROPOSED MINIMUM WORKING IMPLEMENTATION (`DTCC-MWI-0.1`)
## Deliverable 4 of Commission DTCC-001 v1.1 · Proposal for Independent Guardian Examination · Dated 2026-12-04

- **Document ID:** `PROVADIA_DTCC_001_v1_1_PROPOSED_MINIMUM_WORKING_IMPLEMENTATION.md`
- **Proposal Identifier:** `DTCC-MWI-0.1` (*"The Verifiable Spine Slice"*)
- **Date:** `2026-12-04`
- **Authoring Seat:** Gemini Account 2 (`borledo77@gmail.com`), Lead Engineer
- **Governing Order:** Guardian Examination — `DTCC-001` (`2026-12-04`, Mandatory Corrections `1`–`14` & Verbatim Manufacturing Ruling)
- **Preserved v1.0 Baseline Cited:** `PROVADIA_DTCC_001_ARCHITECTURE_SPECIFICATION.md` (`v1.0` · `60,455` bytes · SHA-256 `d9137342c0980c508c15a00c858a7b5e66533e2c1a8b44594eec9a227ff44b1c`, preserved untouched in the Master Civilization Archive)

## 0. Mandatory Sovereign Non-Clearance & Candidate Status Declaration

Per the Guardian's verbatim manufacturing ruling:
> *"DTCC-M01 through DTCC-M08 remain architecture candidates pending corrected specification and component-level clearance."*

1. **Proposal Only — Not Manufacturing Clearance**: This document specifies the smallest concrete, self-contained implementation slice (`DTCC-MWI-0.1`) **proposed for independent Guardian examination and clearance consideration**. Submitting this proposal **does not authorize or execute manufacturing** of `DTCC-M01` through `DTCC-M08`.
2. **Zero Code Manufactured or Deployed in This Turn**: Zero runtime modules have been manufactured, installed, or deployed during Commission `DTCC-001 v1.1`. Spend is `$0.00`; `Purchasing: CLOSED`; `Mainnet: OFF`; hardware purchases authorized: `NONE`.

## 1. Purpose & Engineering Rationale of `DTCC-MWI-0.1`

Rather than building eight modules simultaneously, `DTCC-MWI-0.1` isolates the **minimum testable control-plane spine** needed to prove—under adversarial, clean-room Guardian testing on our existing `Tier 0A` (`2–4 GB` headless VPS, `0` GPU) and `Tier 0B` (existing Windows 10/11 workstation) machines—that every structural failure mode identified in the Guardian's 14-point return order is mechanically closed:

1. **Authoritative World & Register Integrity (Corrections 1, 2, 3)**: Proves the SQLite `STRICT` database enforces the corrected 28-world identities (`WA01 = The Kingdom` with Scene 1 as child portal/vestibule, `WA23 = Library of Living Scrolls`, `WA24 = OneJobKits Sister House`, `WA27 = Global Merchant Alliance`, `OneJobKids` rejected outside the 28 worlds), preserves `canonical_register_423.json` read-only alongside dynamic `445+` and `Software Completion` snapshots (`0` hardcoded counts), and encodes Solnik's (`MCR-0150`) nuanced continuity table (`Scene 1` absent, `WA01 Scene 2+` permitted, `SOLNIK INSIDE` `T-01`–`T-12` mandatory on interactive products, `SHOT_REGISTER.md` per-shot rule on films).
2. **6-Dimension Lifecycle & Hardened Verdict Bus (Corrections 4, 6, 7, 8, 12)**: Proves 5-tier authority separation (`TIER_0` read-only vs. `TIER_2` `EXAMINER_SUBMIT` vs. `TIER_3` `$0` bounded ops vs. `TIER_4` Founder), pure-stdlib RFC 8032 Ed25519 + RFC 8785 JCS detached signature verification, `#927` certified-scope locking, `PG-067/068/070/072` fail-closed policy enforcement, 10-step `ExaminationVerdictEnvelope v1.1.0` validation, automatic `CONFLICT_HOLD` quarantine on conflicting examiner verdicts, and preservation of all partial/failed history across 6 independent lifecycle columns.
3. **Crash-Safe SQLite Recovery & External Witnessing (Corrections 11, 12)**: Proves transactionally consistent hot snapshots (`sqlite3.Connection.backup()` + `PRAGMA integrity_check`), `RFC 8493 BagIt` (`tar.gz` stdlib) archival, external witness checkpoint export, crash-safe two-phase pointer switching (surviving mid-switch process termination), and automated clean-room restoration verification.
4. **Low-Resource Loopback Read-Only Inspection (Corrections 9, 14)**: Serves a static `127.0.0.1` read-only HTML/DOM summary (`SafeDOMRenderer`, `0` innerHTML, `0` external CDNs, `0` WebGL/GPU requirement) runnable within a `< 64 MB` RSS target (`[UNVERIFIED_TARGET]`) on existing Windows and VPS hosts.

## 2. Explicit Scope Boundary: Included in `DTCC-MWI-0.1` vs. Held for Later Waves

| Module Candidate | Included in `DTCC-MWI-0.1` (Wave 1 Candidate Slice) | Explicitly Deferred Outside `DTCC-MWI-0.1` (Waves 2–4 Candidates) |
| :--- | :--- | :--- |
| **`DTCC-M01`** (`dtcc-twin-core`) | **INCLUDED (Core Subset)**: SQLite `>= 3.37` `STRICT` DDL (`twin_entities`, `register_snapshots`, `register_entries`, `solnik_continuity_rules`), 28-world bootstrap validator, immutable `423` + dynamic `445+`/`Completion` snapshot loader, 6-dimension lifecycle state table. | Full `CMS-MOD-01` `.glb` binary parser and continuous `MIOS` Drive folder watcher daemon. |
| **`DTCC-M02`** (`dtcc-knowledge-graph`) | **DEFERRED** (minimal `parent_entity_id` FK integrity only in `M01`). | Full recursive-CTE bi-temporal property graph, blast-radius query API, and `SolnikContextSlice` compiler (Wave 2). |
| **`DTCC-M03`** (`dtcc-control-center`) | **INCLUDED (Minimal Read-Only Inspector)**: Single loopback (`127.0.0.1`) read-only HTML/JS status page (`SafeDOMRenderer`) rendering dynamic SQL `COUNT(*)` totals, 28-world table, 6-dimension lifecycle matrix, `CONFLICT_HOLD` alerts, `CANDIDATE` badges, `L1`/`L2`/`L3` isolation indicators, and witness checkpoint age. | Full 11-panel interactive workbench, `CHRONO-STRATA` time-series charts, and staged quorum request composer UI (Wave 4). |
| **`DTCC-M04`** (`dtcc-simulation-lab`) | **DEFERRED** (1 fixture test verifying `SIMULATED_ONLY` envelope rejection by `M05` is included in `M05`). | Full 10-suite Dual-Plane Simulation Coordinator (`AEGIS`, `MERCATOR`, `THALASSA`, `NOMOS`, `AURELIA`, `POLIS`, `FCES-01/02`) (Wave 3). |
| **`DTCC-M05`** (`dtcc-exam-bus`) | **INCLUDED (Core Validator)**: `ExaminationVerdictEnvelope v1.1.0` 10-rule fail-closed validator, `approved_examination_policies` (`PG-067`, `PG-068`, `PG-070`, `PG-072`), `#927` `certifiedScopeManifest` guard, replay nonce store, `CONFLICT_HOLD` quarantine, and immutable `examination_verdicts_ledger`. | Continuous 9-detector background file/telemetry polling daemons (Waves 2–3). |
| **`DTCC-M06`** (`dtcc-recovery-vault`) | **INCLUDED (Core Snapshot & Pointer Recovery)**: `sqlite3.Connection.backup()` consistent hot snapshotter, `PRAGMA integrity_check`, `RFC 8493 BagIt` (`tar.gz` stdlib) packager, 2-phase `GENERATION_SWITCH_JOURNAL.json` pointer switch + boot recovery, and clean-room temporary-directory restore verifier. | Multi-step `NOMOS-HYPERVISOR` world-build compensation orchestration and cross-cloud replication (Wave 3). |
| **`DTCC-M07`** (`dtcc-evolution-ports`) | **DEFERRED**. | Full 7-port `D16 EnginePortContract` N-2 adapter harness (Wave 4). |
| **`DTCC-M08`** (`dtcc-sovereign-auth`) | **INCLUDED (Core Auth & Witness Primitives)**: 5-tier RBAC guard, pure-stdlib RFC 8032 Ed25519 + RFC 8785 JCS `M-of-N` quorum verifier, `examiner_trust_store` + CRL revocation epoch check, and `ExternalWitnessReceipt` generator/verifier (`VERITAS-PROVER` `RECORD_INTEGRITY_ONLY_NEVER_TRUTH` semantics). | Hardware token UX helper scripts and live cross-account Drive witness transport daemon (Wave 2). |

## 3. Proposed Zero-Dependency Clean-Room Package Layout & Footprint Budget

- **External Package Dependencies**: **`ZERO`** (`0` `pip` packages, `0` `npm` packages, `0` C++/Rust/WASM wheels, `0` CDN URLs). Uses **only** official `Python >= 3.11` standard library (`sqlite3`, `hashlib`, `hmac`, `json`, `tarfile`, `gzip`, `pathlib`, `os`, `tempfile`, `http.server`, `unittest`) and ambient browser ES2022 DOM APIs.
- **Target Code & Resource Budget (`[UNVERIFIED_TARGET]` until built and measured)**: `<= 9` source files, `< 1,800` total lines of code, `< 64 MB` peak RSS, `< 10 seconds` clean-room test suite execution on `Tier 0A` VPS or `Tier 0B` Windows.

```text
dtcc_mwi_0_1/                              [PROPOSED CANDIDATE LAYOUT — NOT YET MANUFACTURED]
├── README_CANDIDATE_SCOPE.md              # Explicit CANDIDATE banner, PG-029 host Python hash record & zero-spend rules
├── dtcc_mwi/
│   ├── __init__.py                        # Version 0.1.0-candidate, EPISTEMIC_SCOPE = "RECORD_INTEGRITY_ONLY_NEVER_TRUTH"
│   ├── jcs_ed25519.py                     # Pure-stdlib RFC 8785 JCS canonicalizer + RFC 8032 Ed25519 verify + M-of-N quorum
│   ├── rbac_and_trust.py                  # 5-Tier Sovereign RBAC, ExaminerTrustStore, #927 scope lock, CRL & Policy table
│   ├── twin_store.py                      # SQLite STRICT schema, 28-world law, multi-register snapshots, Solnik rules, 6D lifecycle
│   ├── verdict_bus.py                     # ExaminationVerdictEnvelope v1.1.0 10-rule fail-closed validator & CONFLICT_HOLD
│   ├── recovery_vault.py                  # sqlite3.backup(), BagIt tar.gz, 2-phase pointer journal & clean-room restore verifier
│   └── inspector_server.py                # Optional 127.0.0.1 read-only HTTP JSON/HTML endpoint (TIER_0_READ_ONLY only)
├── ui/
│   └── index.html                         # Static loopback inspector using SafeDOMRenderer (createElement/textContent only, 0 CDN)
└── tests/
    ├── fixtures/                          # Explicitly labeled SYNTHETIC_TEST_FIXTURE_ONLY JSON envelopes & test Ed25519 keys
    └── test_mwi_gates_01_to_12.py         # Deterministic stdlib unittest suite implementing MWI-GATE-01 through MWI-GATE-12
```

## 4. Target Deployment & Clean-Room Verification on Existing Hardware (`$0.00` Spend)

Per Correction 9, `DTCC-MWI-0.1` requires **no new hardware purchases**:
1. **`Tier 0A` Existing Linux VPS (`2 vCPU / 2–4 GB RAM / 40 GB SSD / 0 GPU`)**:
   - Before running, record `python3 --version`, `python3 -c "import sqlite3; print(sqlite3.sqlite_version)"`, and `sha256sum $(which python3)` into the examination run manifest (`PG-029`).
   - Clean-room execution command:
     `python3 -B -m unittest discover -s tests -p "test_*.py" -v`
2. **`Tier 0B` Existing Shared Windows 10/11 Workstation (`4–8 Cores / 16 GB Shared RAM / Integrated or Existing GPU`)**:
   - Before running, record `py -3 --version` and `Get-FileHash (Get-Command python).Source -Algorithm SHA256` into the examination run manifest (`PG-029`), using forward-slash/normalized `pathlib.Path` handling and atomic Windows rename semantics (`os.replace` with closed SQLite descriptors) verified by `MWI-GATE-10`.
   - Clean-room execution command (PowerShell, network adapter optional/disabled):
     `py -3 -B -m unittest discover -s tests -p "test_*.py" -v`
   - Optional local read-only inspector check (`127.0.0.1` only):
     `py -3 -m dtcc_mwi.inspector_server --db ./cleanroom_twin.sqlite --bind 127.0.0.1 --port 8765`

## 5. Honest Prerequisite Inputs from Captain Muse / Guardian Before Live Activation

To avoid inventing or hardcoding unstaged upstream house records (Corrections 2, 5, 6), `DTCC-MWI-0.1` separates **clean-room unit test fixtures** (explicitly stamped `"fixtureMode": "SYNTHETIC_TEST_FIXTURE_ONLY"`) from **live production authority packs** to be mounted by Captain Muse once cleared:
1. **`canonical_register_423.json`** (verified SHA-256 baseline) + current **`445`-Product House Register** JSON + **`Software Completion` Register** JSON + **`SHOT_REGISTER.md`** digest manifest.
2. **Signed `ExaminerTrustStore` Bootstrap JSON** containing the public Ed25519 keys and exact `certifiedScopeManifest` for **`Master Examiner #927`**, `Asset Integrity Verifier`, `World Integration Examiner`, `Release Gate`, and the ChatGPT Guardian seat.
3. **Signed Policy Manifests for `PG-067`, `PG-068`, `PG-070`, and `PG-072`** (until loaded, `verdict_bus.py` fails closed with `REJECT_UNVERIFIED_POLICY_REFERENCE` on any non-fixture verdict citing those policies).

## 6. Twelve Deterministic Independent Guardian Examination Gates for `DTCC-MWI-0.1`

If the Guardian authorizes manufacturing of `DTCC-MWI-0.1`, the candidate package must pass all 12 reproducible clean-room examination gates before earning component-level clearance:

| Gate ID | Governing Corrections | Adversarial / Clean-Room Test Procedure | Required Deterministic Outcome |
| :--- | :--- | :--- | :--- |
| **`MWI-GATE-01`** | Correction 1 | Attempt to seed (a) `WA01` named `"Kingdom Entrance"`, (b) `WA24` named `"OneJobKids"`, (c) `WA27` unmapped, or (d) a `OneJobKids` product with `house_namespace = 'PROVADIA_28_WORLDS'`. Verify `WA01` Scene 1 is stored as child `PORTAL`/`BUILDING` under `WA01 = The Kingdom`. | `100%` SQLite `CHECK`/validator rejection of (a)–(d); `WA01`–`WA28` match §1.2 of `DTCC-001 v1.1` bit-for-bit. |
| **`MWI-GATE-02`** | Correction 2 | Load `HISTORICAL_423_BASELINE` (`423` rows), then ingest `HOUSE_PRODUCT_REGISTER_CURRENT` (`445` rows) and a simulated `460`-row expansion + `SOFTWARE_COMPLETION_REGISTER`; attempt `UPDATE` and `DELETE` on the `423` snapshot; scan AST of `dtcc_mwi/` and `ui/index.html` for hardcoded `423`/`445`/`210` literals. | `SQLITE_ABORT` on `423` mutation; dynamic `COUNT(*)` reflects `423` (historical) vs `445` -> `460` (active); `0` hardcoded count literals in code/UI. |
| **`MWI-GATE-03`** | Correction 3 | Evaluate Solnik (`MCR-0150`) placement validator across: (a) `WA01` Scene 1 coin threshold, (b) `WA01` Scene 2 interior of *The Kingdom*, (c) interactive product scene with & without `SOLNIK INSIDE` (`T-01`–`T-12` + `PG-011` offline Built-in Mind), and (d) two cinema shots (`SHOT_REGISTER` Solnik-present vs. Solnik-absent). | Scene 1 rejected; `WA01` Scene 2+ **permitted**; interactive product without `SOLNIK INSIDE` flagged defective; cinema shots follow `SHOT_REGISTER` with `0` blanket bans. |
| **`MWI-GATE-04`** | Correction 4 | Exercise all 5 authority tiers (`TIER_0` through `TIER_4`): attempt `EXAMINER_SUBMIT` from `TIER_0_READ_ONLY` and `TIER_1_PRODUCER`; attempt build dispatch from `TIER_2_INDEPENDENT_EXAMINER`; attempt spend/destructive delete/release from `TIER_3_ROUTINE_PRODUCTION_COMMAND`. | `100%` deterministic `PERMISSION_DENIED` across every boundary violation; `TIER_0` strictly read-only. |
| **`MWI-GATE-05`** | Corrections 5 & 12 (`PG-029`) | Inspect `dtcc_mwi/` imports against Python 3.11 stdlib allowlist; verify `0` third-party `pip`/`npm`/CDN imports; verify unexamined seed records carry `CANDIDATE` badges and `live_mani_verified = 0`. | `0` external dependencies; `100%` stdlib + `HOUSE-BUILT` provenance verified. |
| **`MWI-GATE-06`** | Correction 6 | Submit a validly signed `#927` verdict attempting to certify (a) an entity kind outside `#927`'s `certifiedScopeManifest`, (b) `artistic_acceptance_state`, or (c) an unloaded `PG-067/068/070/072` policy hash; inspect `VERITAS` receipt scope constant. | Rejected with `REJECT_SCOPE_VIOLATION_927` / `REJECT_UNAUTHORIZED_LIFECYCLE_GRANT` / `REJECT_UNVERIFIED_POLICY_REFERENCE`; `EPISTEMIC_SCOPE == "RECORD_INTEGRITY_ONLY_NEVER_TRUTH"`. |
| **`MWI-GATE-07`** | Correction 7 | Submit 8 malformed/hostile `ExaminationVerdictEnvelope v1.1.0` packets: (1) 1-bit flipped evidence file byte, (2) mismatched `manifestDigestSha256`, (3) replayed `verdictNonce`, (4) expired/revoked examiner key via CRL, (5) `SIMULATED` env claiming live release, (6) invalid Ed25519 signature, (7) non-JCS payload, and (8) Examiner A `PASS` followed by Examiner B `FAIL` on identical `(subjectId, revision, dimension)`. | Cases (1)–(7) deterministically rejected; Case (8) preserves both signed envelopes and transitions dimension to **`CONFLICT_HOLD`** requiring Tier-4/Guardian adjudication. |
| **`MWI-GATE-08`** | Correction 8 | Record a `FAIL`, then a `PARTIAL_PASS`, then a functional `PASS` on entity `E1`. Query `E1`'s 6 lifecycle dimensions and its `examination_verdicts_ledger` history. | `independent_examination_state = EXAMINED_PASS` while `artistic_acceptance_state = UNREVIEWED`, `integration_state = ISOLATED_ONLY`, `commercial_certification_state = HELD`, `release_state = UNRELEASED_INTERNAL`; prior `FAIL` & `PARTIAL_PASS` rows remain intact and queryable. |
| **`MWI-GATE-09`** | Correction 11 (Hot Backup & Restore) | Hold an active concurrent SQLite write transaction open on `twin.sqlite` while invoking `recovery_vault.create_snapshot()`; unpack the resulting `BagIt` `tar.gz` into a fresh clean-room temporary directory and run `PRAGMA integrity_check` + `PRAGMA foreign_key_check` + row-hash comparison. | Snapshot completes via `sqlite3.Connection.backup()` without corruption (`integrity_check == "ok"`, `0` FK errors, `100%` BagIt payload SHA-256 match). |
| **`MWI-GATE-10`** | Correction 11 (Interrupted Pointer Switch) | Inject deterministic interruption at each stage of `switch_active_generation(G1 -> G2)` (`PREPARING` before backup verification, and post-verification before `COMMITTED`), then restart `recovery_vault.recover_pointer_on_boot()` on both Linux and Windows path semantics. | Zero half-switched or orphan pointers: incomplete `G2` rolls cleanly back to verified `G1`; verified `G2` rolls cleanly forward or back per journal invariant with `100%` SQLite integrity. |
| **`MWI-GATE-11`** | Correction 12 (External Witnessing) | Tamper with the last 3 rows of `audit_ledger` in a copy of `twin.sqlite` and recompute internal row hashes (simulating a local DB rewrite attack), then validate against the exported `ExternalWitnessReceipt` signed/stored outside the DB directory. | Internal recomputed chain alone would pass naive self-check, **proving why internal chains need witnessing**, and `verify_against_external_witness()` deterministically detects `WITNESS_ROOT_DIVERGENCE_DETECTED`. |
| **`MWI-GATE-12`** | Corrections 9 & 14 (Low-Resource & UI Safety) | Render `ui/index.html` payloads containing adversarial `<script>alert(1)</script>` entity titles; measure `inspector_server.py` + `test_mwi_gates` peak memory (`tracemalloc`/RSS) and verify UI displays `[UNVERIFIED_TARGET]` on unmeasured targets and `L1`/`L2`/`L3` isolation badges. | `0` XSS/innerHTML sinks (`textContent` escapes payload inertly); all epistemic & isolation badges rendered accurately within `Tier 0A`/`0B` memory bounds. |

END-OF-MWI-PROPOSAL
