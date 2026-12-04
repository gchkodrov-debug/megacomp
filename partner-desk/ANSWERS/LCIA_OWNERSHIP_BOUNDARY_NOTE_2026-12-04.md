# LCIA OWNERSHIP BOUNDARY NOTE — 2026-12-04

**Purpose:** state, from the three recovered specifications' own scope statements, where ownership sits among **LCIA-001** (event-sourced civilization intelligence), **FCES-001** (functional runtime), and **DTCC-001 v1.1** (read-only twin & evidence) — so no programme rebuilds another's layer.
**Status:** Captain-side note. No recovered original is edited.
**Sources of record (captain's recovered-specs bank, 2026-12-04):**
- LCIA-001 — `PROVADIA_LCIA_001_SPECIFICATION_CHAT_EXTRACTION_2026-12-04.md` (59,203 B, sha 84c575be…)
- FCES-001 — `PROVADIA_FCES_001_SPECIFICATION_CHAT_EXTRACTION_2026-12-04.md` (24,633 B, sha 2e995459…)
- CMS-001 — `PROVADIA_CMS_001_SPECIFICATION_CHAT_EXTRACTION_2026-12-04.md` (43,999 B, sha 68c13e20…)
- DTCC-001 v1.1 — `PROVADIA_DTCC_001_v1_1_ARCHITECTURE_SPECIFICATION.md` (87,150 B, sha cacb2b59…)
**Raised by:** Guardian preliminary findings on FCES/CMS/LCIA (HQ chat, 2026-12-04 08:41 CT)

---

## 1. Each document's own scope statement

**LCIA-001 — the civilization's intelligence & institution layer (event-sourced).**

> "LCIA-001 establishes a hexagonal, event-sourced, local-first civilization kernel where spatial geometry, institutional logic, companion guidance, environmental physics, and non-custodial digital ownership operate on one shared set of deterministic contracts—reusing every verified PROVADIA foundation without duplicating existing engineering work."

Its thirteen systems (SYS-01…SYS-13) own: population & inhabitant law, civilization activity/cadence, the Spatial Knowledge Graph, the Solnik Continuity Kernel (identity, Three-Tier Mind, continuity token), the four memory planes M1–M4, the Living Heart event spine (signed envelopes, S(t) reducer law, state thresholds), the Living Environment Controller, institutional operations, communication, the economy constitution, protection, continuity/recovery, and evolution ports. Its contracts (LCIA-CONTRACT-01…06) are the civilization's event and entity law — e.g. the Living Heart signed event envelope and the rule that an empty log renders zero beats forever.

**FCES-001 — the in-scene functional runtime layer (the missing glue).**

> "PROVADIA requires one lightweight Functional Civilization Spine (@provadia/fces-kernel) coordinating eight strictly scoped delta packages that mount non-destructively onto MANI Engine Three.js scenes across all 28 worlds."

FCES-01…08 own the visitor-facing runtime mechanics inside scenes: ObjectFSM interaction (doors, locks, switches, machines), the portal/transport graph and Safe Arrival Resolver, merchant-counter commerce and SIMULATED checkout, the partitioned visitor state store, the Solnik spatial bridge, the living-environment uniform driver, the service connector, and world streaming/LOD governance. Its own four hard non-duplication rulings bound it: no second separation engine, no second Solnik stack, no geometry/shader re-manufacturing, no custodial or live-payment duplication.

**DTCC-001 v1.1 — the read-only twin & evidence layer (owns no runtime).**

> "**`DTCC-001` (`DTCC-M01`–`M08`, Architecture Candidates)**: Owns **strictly** the read-only Digital Twin Index (`M01`), Unified Property-Graph Store & Query API (`M02`, serving `LCIA-001 §3` & `Solnik`), Operator Console (`M03`), Multi-Kernel Fault/Simulation Orchestrator (`M04`, delegating math to Founding Ten + `FCES`), Independent Examination Verdict Ingestion Ledger (`M05`), Consistent Twin Backup / Pointer-Switch / Witness Coordinator (`M06`), Shared `D16` Evolution Contract Registry (`M07`), and Five-Tier Operator RBAC + Detached Threshold Signature Verifier (`M08`)."

Its authority tiers make the boundary mechanical: TIER_0 read-only means "Zero writes, zero examination verdict submissions, zero simulation runs, zero queue dispatches"; the console is a "127.0.0.1 Read-Only Default" surface; and of its sister programme SCET-001 it says DTCC "ingests `SCET-001` component/tool manifests read-only once deposited… `DTCC` never duplicates `SCET-001` execution engines." Its epistemic bound is stated in the VERITAS note it adopts: hashes prove "only that an execution log has not been modified relative to a witnessed checkpoint—**never** that the worker's claims are true or that an artifact passed independent examination."

## 2. The boundary lines

**Line 1 — Runtime vs mirror (FCES + LCIA run; DTCC observes).**
FCES and LCIA define and execute live behaviour. DTCC executes none of it: it indexes the civilization into the Twin, serves read-only graph queries and visitor-safe slices (the `SolnikContextSlice` is "Compiled per world/product… signed by `DTCC-M02`" — a read-only export *from* the twin *to* LCIA's Solnik, with "100% of internal file paths, operator IDs, defect notes, and security findings" stripped), orchestrates fault *simulations* by "delegating math to Founding Ten + `FCES`", and keeps the verdict/evidence ledger. A DTCC record is evidence about a runtime, never the runtime.

**Line 2 — Constitution & intelligence vs in-scene mechanics (LCIA vs FCES).**
Where both touch the same subject, LCIA owns the law and the kernel; FCES owns the scene-level mechanism that implements it:

| Subject | LCIA-001 owns (law / kernel) | FCES-001 owns (in-scene runtime delta) |
|---|---|---|
| Solnik | SYS-04 Solnik Continuity Kernel — canonical identity MCR-0150, Three-Tier Mind, continuity token, six visitor rights | FCES-05 — "strictly a spatial context, escort, and permissioned action adapter over window.ProvadiaSharedEngine"; "Zero new companion identity" |
| Environment | SYS-06 Living Heart event law (envelope, S(t), QUIET/ACTIVE/FLOURISHING); SYS-07 Living Environment Controller | FCES-06 — subscribes to the WA14 epoch/pulse and "drives shader uniforms without re-authoring sky/water/splat shaders" |
| State & memory | SYS-05 four memory planes M1–M4 and the sovereignty law ("Local save files are never trusted as authoritative ownership or balance records") | FCES-04 — the partitioned Personal/Ephemeral/Shared store, snapshots, migrations, crash recovery |
| Commerce & economy | SYS-10 economy constitution — shared non-custodial wallet foundation (W28), SIMULATED/ZERO REAL FUNDS law, two-object separation | FCES-03 — merchant counter FSM, basket, demo orchestrator, synthetic order prep on the WA02/WA07 counters |
| Space | SYS-03 Spatial Knowledge Graph (four-layer semantic graph; zero-hallucination queries) | FCES-01/02 — ObjectFSMs, BVH proximity zones, portal graph and arrival resolution inside scenes |
| Services | SYS-08 institutional operations (which engines sit behind which rooms) | FCES-07 — the versioned service-contract validator and objectId → serviceId binding table |

**Line 3 — Evidence vs truth (DTCC vs both).**
DTCC-M05 ingests verdicts; it does not issue the underlying facts. Verdicts bind to "evidence bytes, artifact revision, manifest digest, examiner ID, policy, environment, scope, timestamp, signature & revocation"; conflicting verdicts lock the dimension to `CONFLICT_HOLD`. LCIA and FCES artifacts enter the Twin as `UNEXAMINED`/`CANDIDATE` until a signed Guardian PASS exists — a functional test pass inside FCES or LCIA "never implies artistic approval, live MANI compatibility, commercial certification, or release clearance" (DTCC §3).

**Line 4 — Shared foundations are consumed, never re-owned.**
All three programmes bind to the same verified foundations without claiming them: Living Architecture Mechanism v1.0.1 (separation), Native Architecture Toolkit v0.1.0 (geometry/walkability), W28-01…08 (non-custodial finance primitives), Platinum Genesis Jobs 01–10 kernels (VERITAS hash chain, CRUCIBLE policy, NOMOS journal), and the canonical 28-world register. CMS-001 sits orthogonally as the manufacturing studio that *builds* artifacts; DTCC's own diagram records the flow: "28-World Assets (CMS-001 + Codex MANI + FCES)" feed the Twin.

## 3. Honest caveat — the LCIA↔FCES line is drawn by role, not by cross-reference

The two specifications were authored in parallel (both Gemini Account 2, 2026-12-04). FCES-001 never cites LCIA-001; LCIA-001 §1 lists "Functional Civilization Engineering" among the verified foundations it consolidates. The constitution-vs-mechanism split in §2 above is therefore the boundary *the two documents' own scope statements support*, stated here for the Guardian's ratification — it is not a quotation of an agreed interface. The one hard textual anchor is on the DTCC side: DTCC-M02 is specified as "serving `LCIA-001 §3` & `Solnik`", which confirms LCIA as the intelligence layer DTCC serves, and M04 "delegating math to Founding Ten + `FCES`", which confirms FCES as a runtime/math layer DTCC consumes but does not own.

---

*Boundary note prepared by Captain Muse, 2026-12-04, in answer to the Guardian's LCIA-001 preliminary finding. All recovered originals preserved byte-identical.*
