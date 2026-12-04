# FCES MANUFACTURING REQUIREMENTS REGISTER — 2026-12-04

**Programme:** FCES-001 — Functional Civilization Engineering
**Authority for this register:** Guardian's production instructions, HQ reply 2026-12-04 09:30 CT.
**Baseline:** `FCES_CELL_LEVEL_INVENTORY_2026-12-04.md` (156 claims; desk commit 24cad7ae), itself traced cell-by-cell to the recovered FCES-001 specification (`~/workspace/captain/recovered-specs-2026-12-04/PROVADIA_FCES_001_SPECIFICATION_CHAT_EXTRACTION_2026-12-04.md`, sha 2e995459…). The inventory is the baseline of record; this register does not re-adjudicate any claim in it.

**STATUS OF THIS DOCUMENT — read first.** This register is a **manufacturing preparation document**. It is **NOT manufacturing authorization** and it is **NOT a build**. No FMR below is cleared for manufacture by the existence of this register. FCES manufacturing remains subject to Guardian clearance, exactly as the FCES-001 specification's own posture states (all nine `@provadia/fces-*` packages, kernel included, are unbuilt). What this register does is convert the inventory's confirmed absences into individually traceable requirements so that, when clearance comes, manufacture can proceed requirement-by-requirement against named acceptance tests — and so that nothing in the missing list is lost, merged silently, or double-built.

**Contents:**
- §1 — Manufacturing requirements FMR-001…FMR-052: the 52 absence-confirmed (MISSING) missing-side claims from inventory Part C, in dependency order.
- §2 — Partials investigation list: the 23 PARTIAL existing-side claims (Parts A + B), each with the evidence that would close it.
- §3 — Declaration corrections: NOMOS-HYPERVISOR and VERITAS-PROVER wording that must be carried, specified here and applied at manufacturing. **No package is edited by this register.**
- §4 — Recovery items carried: the two items whose source must come from Gemini before any requirement touching them can close.

**Ordering rule (§1):** foundations before dependents. Tier P0 (kernel) precedes P1 (state), which precedes P2 (interaction), P3 (navigation), P4 (services), P5 (commerce), P6 (Solnik binding), P7 (environment), P8 (streaming/performance). Within a tier, requirements are ordered so that a named component precedes the claims that converge on it.

**Convergence rule:** several inventory claims — stated by FCES against different host systems (§1) and as package deltas (§2) — converge on a single manufactured component. Each claim keeps its own FMR and its own acceptance trace (the inventory counts spec claims, and traceability is per claim), but convergent FMRs are satisfied by **one** build, named in the row. No convergent FMR authorizes a second implementation.

**Non-duplication rule:** where the inventory evidences an existing foundation (e.g. the `provadia-register.js` register B2.1, #528 graph math B2.2, the NOMOS journal A13.5, the VERITAS hash chain A13.3, CRUCIBLE ACLs A13.4, GN-078 cache guard A13.2), the requirement builds **on** that foundation. Re-manufacturing an evidenced foundation is a defect against this register.

**Evidence standard for every FMR:** closure requires (a) the manufactured artifact banked as a package with SHA-256 recorded, (b) the acceptance test executed against that exact artifact with output banked, and (c) the closure recorded against the FMR id and its inventory claim id. A claim of completion without (a)–(c) does not close an FMR.

---

## §1 — MANUFACTURING REQUIREMENTS (52)

### Tier P0 — FCES-00 Kernel (`@provadia/fces-kernel`) — the spine everything else mounts on

| FMR | Inventory claim | Package | Acceptance test | Evidence required |
|---|---|---|---|---|
| FMR-001 | **C7.1** — "Cinematic Studio is not an interactive multi-world visitor operating layer" (that layer is FCES itself — unbuilt) | FCES-00 | Kernel boots a visitor session spanning two registered worlds (WA01 + one other from the register) with a single continuous visitor identity, no reload of the host page between worlds | Banked kernel package + executed two-world session test output + session log showing one identity across both worlds |
| FMR-002 | **C9.1** — "Living Heart: no cross-world telemetry / epoch pub-sub bus wired" | FCES-00 | A publisher in world A emits an epoch event; a subscriber in world B receives it in order, with epoch sequence intact, across a scripted 3-world fan-out | Banked bus module + executed fan-out test output + event log with epoch sequence numbers |

### Tier P1 — FCES-04 State foundations (persistence underpins every later tier)

| FMR | Inventory claim | Package | Acceptance test | Evidence required |
|---|---|---|---|---|
| FMR-003 | **D4.1** — "Partitioned Personal vs. Ephemeral vs. Shared state store" | FCES-04 | Scripted writes to all three partitions; a Personal record is unreadable from a Shared-partition handle, an Ephemeral record is gone after session end, a Shared record persists across sessions | Banked store module + executed partition-isolation test output |
| FMR-004 | **D4.5** — "Vector-clock outbox sync" | FCES-04 | Two offline replicas diverge, reconnect, and converge via the outbox with vector-clock ordering preserved and no lost writes in the scripted conflict case | Banked sync module + executed divergence/convergence test output + resulting vector clocks |
| FMR-005 | **C2.2** — "NAT: no persistent object state" | FCES-04 | Satisfied by FMR-003's store: a NAT-placed object's state is written, the session restarts, and the state is read back unchanged | Executed restart-persistence test against the FMR-003 store, traced to this claim |
| FMR-006 | **C4.1** — "Procedural Toolkit: zero runtime visitor state" | FCES-04 | Satisfied by FMR-003's store: a toolkit-generated scene carries a live visitor-state record that mutates during a scripted visit and persists per FMR-005 | Executed visitor-state test output |
| FMR-007 | **C5.2** — "Visual Library: zero state persistence" | FCES-04 | Satisfied by FMR-003's store: a G1-04 library selection/view state persists across a session restart | Executed persistence test output |
| FMR-008 | **C12.2** — "MANI: zero persistent state" | FCES-04 | Satisfied by FMR-003's store exposed to MANI-authored scenes: a MANI scene's object state persists across host restarts via the FCES-04 store (MANI itself is a host capability and is not re-manufactured) | Executed cross-host persistence test output |

### Tier P2 — FCES-01 Interaction (the ObjectFSM is the dependency of commerce, navigation cues and Solnik action)

| FMR | Inventory claim | Package | Acceptance test | Evidence required |
|---|---|---|---|---|
| FMR-009 | **D1.2** — "Hierarchical ObjectFSM (doors, locks, switches, multi-stage machines, seating/workstations)" | FCES-01 | A scripted scene exercises one of each named object class through its full state graph (incl. a locked door blocking, then unlocking; a multi-stage machine completing its stages in order; an illegal transition rejected) | Banked ObjectFSM module + executed state-graph test output covering all five named classes |
| FMR-010 | **C1.1** — "LAM does not manage doors, switches, multi-state machines, furniture" | FCES-01 | Converges on FMR-009: the FMR-009 FSM is mounted on a Living Architecture Mechanism scene and drives a door, a switch and a multi-state machine in that scene | Executed LAM-mounted FSM test output, traced to this claim |
| FMR-011 | **C3.1** — "IAE: no unified visitor ObjectFSM" | FCES-01 | Converges on FMR-009: the same FSM instance governs visitor-interactable objects inside an IAE scene (no second FSM implementation) | Executed IAE-mounted FSM test output, traced to this claim |
| FMR-012 | **D1.5** — "Diegetic light/audio cues" | FCES-01 | FSM state changes (per FMR-009) emit in-world light and audio cues — no overlay/UI-channel cues — verified by scripted state transitions with cue events logged against world objects | Banked cue module + executed cue-emission test output |

### Tier P3 — FCES-02 Navigation & portals (depends on the register B2.1 and #528 graph math B2.2 — both EVIDENCED; build on them, do not re-manufacture)

| FMR | Inventory claim | Package | Acceptance test | Evidence required |
|---|---|---|---|---|
| FMR-013 | **D2.5** — "`provadia://` deep-link router" | FCES-02 | A `provadia://` link naming a world + room resolves through the register (B2.1) and lands the visitor in the named room; an unregistered target is rejected with a named error, not a silent fallthrough | Banked router module + executed resolve/reject test output |
| FMR-014 | **D2.3** — "Threshold-first volumetric seam transitions" | FCES-02 | A portal crossing renders the threshold volume before the destination cell, with no frame in the recorded crossing showing unpopulated destination geometry | Banked transition module + executed crossing test with frame capture log |
| FMR-015 | **D2.4** — "Orientation compass / breadcrumbs" | FCES-02 | After a scripted 3-portal route, the compass points to origin and the breadcrumb trail replays the route in order | Banked module + executed route test output |
| FMR-016 | **C4.2** — "Procedural Toolkit: zero transit" | FCES-02 | A toolkit-generated world is reachable and leavable via the FCES-02 portal graph (transit is provided by FCES-02, not built into the toolkit) | Executed transit test output, traced to this claim |
| FMR-017 | **C6.1** — "Cinematic Rendering: no portal transaction safety" | FCES-02 | A portal crossing interrupted mid-transaction (scripted failure injection) leaves the visitor in exactly one world — origin or destination — never in a torn state; the transaction record shows commit or rollback | Banked transaction module + executed failure-injection test output |
| FMR-018 | **C12.1** — "MANI: zero cross-world routing" | FCES-02 | A MANI-authored scene participates in the FCES-02 portal graph as origin and as destination in a scripted crossing | Executed cross-host routing test output, traced to this claim |

### Tier P4 — FCES-07 Services (depends on CRUCIBLE ACLs A13.4 and the VERITAS hash chain A13.3 — both EVIDENCED foundations)

| FMR | Inventory claim | Package | Acceptance test | Evidence required |
|---|---|---|---|---|
| FMR-019 | **D7.1** — "Versioned service contract validator" | FCES-07 | A conforming contract passes; three scripted non-conforming contracts (wrong version, missing field, undeclared capability) are each rejected with the violated clause named | Banked validator module + executed accept/reject test output |
| FMR-020 | **D7.2** — "Declarative objectId → serviceId binding table" | FCES-07 | A declarative binding file maps a scripted object set to services; an unbound objectId invocation fails closed; a duplicate binding is rejected at load | Banked binding module + executed binding test output |
| FMR-021 | **D7.3** — "Pluggable SyntheticAdapter / RESTAdapter / MCPBridgeAdapter" | FCES-07 | The same service contract (per FMR-019) is invoked through all three adapters in turn against test endpoints; swapping adapters requires no change to the calling code | Banked adapter set + executed three-adapter test output |
| FMR-022 | **D7.5** — "Health / circuit-breaker probe" | FCES-07 | A test service is driven to failure; the breaker opens at the declared threshold, calls fail fast while open, and a half-open probe restores service on recovery | Banked probe module + executed breaker test output |
| FMR-023 | **C3.3** — "IAE: no service bindings" | FCES-07 | Satisfied by FMR-020: an IAE scene object's invocation resolves through the binding table to a validated service | Executed IAE binding test output, traced to this claim |
| FMR-024 | **C12.4** — "MANI: zero service APIs" | FCES-07 | Satisfied by FMR-021's MCPBridgeAdapter: a MANI-hosted scene invokes an FCES-07 service through the bridge adapter | Executed bridge invocation test output, traced to this claim |

### Tier P5 — FCES-03 Commerce & exhibition (depends on the FMR-009 ObjectFSM, the FMR-003 state store, and FCES-07 bindings; commerce stays synthetic/simulated — real purchasing is locked)

| FMR | Inventory claim | Package | Acceptance test | Evidence required |
|---|---|---|---|---|
| FMR-025 | **D3.1** — "Merchant counter FSM" | FCES-03 | A scripted counter session walks the full counter state graph (greet → present → transact-simulated → close) on the FMR-009 FSM; an out-of-order transition is rejected | Banked counter module + executed FSM session test output |
| FMR-026 | **D3.4** — "Persistent cross-world basket" | FCES-03 | Items added in world A are present in the basket in world B and after a session restart, on the FMR-003 store | Banked basket module + executed cross-world persistence test output |
| FMR-027 | **C11.2** — "W28: no baskets" | FCES-03 | Converges on FMR-026: the basket operates over W28-catalogued items in the simulated environment (W28 fences unchanged — no real funds, no mainnet) | Executed W28-item basket test output, traced to this claim |
| FMR-028 | **D3.5** — "PG-010 single-price display" | FCES-03 | A product surface rendered by FCES-03 shows exactly one price — the price of record — with no second price string anywhere in the rendered output (automated scan) | Banked display component + executed single-price scan output |
| FMR-029 | **D3.3** — "Chamber demo orchestrator" | FCES-03 | A scripted exhibition demo starts, sequences its stations in declared order, and ends cleanly; a station failure is reported, not silently skipped | Banked orchestrator module + executed demo-run test output |
| FMR-030 | **D3.7** — "Spatial Delivery & Support Desk" | FCES-03 | A simulated delivery completes end-to-end (order → dispatch → delivered state) and a support-desk ticket opens, is answered in-world, and closes, all as spatial interactions | Banked desk module + executed delivery + ticket test output |
| FMR-031 | **C11.1** — "W28: no general merchant counters" | FCES-03 | Converges on FMR-025: a general (non-W28-specific) merchant counter session runs in the simulated environment | Executed counter test output, traced to this claim |
| FMR-032 | **C11.4** — "W28: no support desks" | FCES-03 | Converges on FMR-030: the support desk serves a W28-context ticket in the simulated environment | Executed ticket test output, traced to this claim |
| FMR-033 | **C12.3** — "MANI: zero commerce" | FCES-03 | A MANI-authored scene hosts an FCES-03 counter + basket session (commerce is provided by the FCES-03 layer, not built into MANI) | Executed cross-host commerce test output, traced to this claim |

### Tier P6 — FCES-05 Solnik binding (depends on FCES-02 navigation for escort; MCR-0150 B5.1 and PCN-0141 B5.2 are EVIDENCED foundations)

| FMR | Inventory claim | Package | Acceptance test | Evidence required |
|---|---|---|---|---|
| FMR-034 | **D5.3** — "FCES-02 escort navigation binding" | FCES-05 | Solnik escorts a scripted visitor across a portal via the FCES-02 graph, remaining present and oriented on both sides of the crossing | Banked binding module + executed escort crossing test output |
| FMR-035 | **C10.2** — "Solnik infra: no FCES-02 escort" | FCES-05 | Converges on FMR-034: the escort binding is exercised from the PCN-0141 shared-intelligence side (not only from an IAE scene) | Executed escort test output, traced to this claim |
| FMR-036 | **D5.2** — "WA01 Scene 1 hard-mute" | FCES-05 | In WA01 Scene 1, the FCES-05 runtime binding enforces the hard-mute: a scripted attempt to unmute at runtime fails and the attempt is logged | Banked binding + executed mute-enforcement test output |

### Tier P7 — FCES-06 Environment (depends on the FMR-002 epoch bus; the WA14 subscriber additionally depends on recovery item §4.2)

| FMR | Inventory claim | Package | Acceptance test | Evidence required |
|---|---|---|---|---|
| FMR-037 | **D6.1** — "WA14 Living Heart master epoch/pulse subscriber" | FCES-06 | The subscriber consumes the FMR-002 epoch bus and tracks the Living Heart pulse across a scripted epoch sequence with no missed or reordered epochs. **Blocked until §4.2 (WA14 standalone spec) is recovered** — the subscriber's contract is defined by that spec | Banked subscriber module + executed epoch-tracking test output |
| FMR-038 | **C9.2** — "Living Heart: standalone WA14 sanctuary spec unbanked" | FCES-06 | **RECOVERY-GATED — see §4.2.** Closure is the banking of the standalone WA14 spec document itself (the :8793 shell is banked and is not the spec); no manufacture substitutes for the source document | The recovered spec document banked with SHA-256, provenance recorded (Gemini source) |
| FMR-039 | **D6.2** — "Per-world diurnal/celestial curve solver" | FCES-06 | Two worlds with different declared curves show different sun positions at the same epoch; curve output is deterministic across repeated runs at fixed epochs | Banked solver module + executed two-world determinism test output |
| FMR-040 | **C8.1** — "Environmental Toolkit: no 28-world diurnal clock" | FCES-06 | Converges on FMR-039: the solver drives a single shared clock across a scripted 28-world sweep, all worlds reading the same epoch with their own curve offsets | Executed 28-world sweep test output, traced to this claim |
| FMR-041 | **D6.4** — "Spatial Web Audio room-acoustics mixer" | FCES-06 | A scripted source moved through two acoustically distinct rooms produces measurably different mixes (logged channel parameters differ per room model); a source outside the room is attenuated per the model | Banked mixer module + executed two-room test output with parameter logs |
| FMR-042 | **C8.2** — "Environmental Toolkit: no spatial audio bus" | FCES-06 | Converges on FMR-041: environment soundscape sources from the G1-02 toolkit route through the mixer bus | Executed bus-routing test output, traced to this claim |
| FMR-043 | **D6.5** — "Scheduled installations" | FCES-06 | An installation scheduled for a declared epoch appears at that epoch (not before), in two scripted runs with identical results | Banked scheduler module + executed schedule test output |
| FMR-044 | **D6.7** — "Persistent event hooks" | FCES-06 | A hook registered on a world event survives a session restart and fires on the event in the new session | Banked hooks module + executed restart-persistence test output |
| FMR-045 | **C8.3** — "Environmental Toolkit: no world-event scheduler" | FCES-06 | Converges on FMR-043 + FMR-044: a toolkit world event is scheduled and its hook fires at the scheduled epoch | Executed scheduler test output, traced to this claim |

### Tier P8 — FCES-08 Streaming & performance (the preloader depends on the FCES-02 portal graph; the scaffold carries the `provadia-asset://` scheme)

| FMR | Inventory claim | Package | Acceptance test | Evidence required |
|---|---|---|---|---|
| FMR-046 | **C13.1** — "Unbuilt `provadia-asset://` streaming scaffold (UPA-G16)" | FCES-08 | An asset addressed by a `provadia-asset://` URI streams progressively into a running scene (first render before full download, verified by staged-transfer log) | Banked scaffold module + executed progressive-stream test output |
| FMR-047 | **D8.1** — "Priority portal-cell preloader (≤2 neighbor cells resident)" | FCES-08 | Standing at a portal, the preloader holds at most the 2 declared neighbour cells resident (residency log), prioritised by portal proximity; crossing into a preloaded cell shows no load stall in the frame log | Banked preloader module + executed residency/frame test output |
| FMR-048 | **D8.4** — "HTML5 video decoder pool" | FCES-08 | A scripted set of concurrent video surfaces is served from the pool with a declared decoder cap; exceeding the cap queues rather than spawning unbounded decoders (pool log) | Banked pool module + executed concurrency test output |
| FMR-049 | **C6.3** — "Cinematic Rendering: no video VRAM pooling" | FCES-08 | Converges on FMR-048: the G1-03 cinematic renderer's video acts draw decoders from the pool under its cap | Executed pooled-render test output, traced to this claim |
| FMR-050 | **C2.3** — "NAT: no dynamic streaming" | FCES-08 | Satisfied by FMR-046: a NAT-built scene's assets load via the `provadia-asset://` scaffold dynamically during a scripted visit | Executed dynamic-stream test output, traced to this claim |
| FMR-051 | **C5.3** — "Visual Library: zero streaming governance" | FCES-08 | Satisfied by FMR-046 + FMR-047 under a governance policy: a scripted session's streaming obeys declared residency/bandwidth policy, and a policy violation attempt is refused and logged | Executed governance test output, traced to this claim |
| FMR-052 | **C12.5** — "MANI: zero streaming" | FCES-08 | A MANI-authored scene's assets stream via the FMR-046 scaffold (streaming is provided by the FCES-08 layer, not built into MANI) | Executed cross-host streaming test output, traced to this claim |

**§1 count check:** P0: 2 · P1: 6 · P2: 4 · P3: 6 · P4: 6 · P5: 9 · P6: 3 · P7: 9 · P8: 7 — **total 52 FMRs**, one per absence-confirmed claim in inventory Part C (27 from C-§1 + 25 from C-§2). The 30 PARTIAL missing-side claims are deliberately **not** FMRs: partial house coverage exists for them, and they are worked through §2-style evidence closure and the convergent builds above, not through new manufacture. If a partial missing-side claim's coverage is later shown illusory, it is promoted to an FMR by amendment to this register, with the inventory amended alongside.

---

## §2 — PARTIALS INVESTIGATION LIST (23 existing-side claims)

The 23 PARTIAL claims on the existing side (Part A: 17 · Part B: 6) are **not** manufacturing requirements — capability exists in part. Each closes by evidence, not by building. For each: what exists now (per the inventory) and the exact evidence that would close it. A partial that cannot be closed by evidence is closed by a declaration correction of the §3 kind (the claim is withdrawn or re-scoped to what exists) — a printed claim that nothing backs must not stand.

| # | Claim | What exists now | Evidence that closes it |
|---|---|---|---|
| 1 | **A2.6** — Mobile .glb export (printed figure: 75.5%) | Exporter + validator + banked mobile .glb example in the NAT package; the 75.5% figure not reproduced | The measured report (or a fresh executed export run) from which 75.5% is computed, banked with the exporter's hash — or the figure withdrawn from the claim |
| 2 | **A3.1** — `provadia.world_brick_adapter.v2` snap grids | Brick placement + snap-grid reference in the #504 package; the named module not separately banked; absent from the IAE package | The `world_brick_adapter.v2` module banked as a standalone artifact with SHA-256, or a module-level extraction from #504 proving the adapter under that exact name |
| 3 | **A3.2** — OBB placement validation | Bounding-volume code in IAE's EditableArchitectureKernel; OBB not confirmed by name | Code-level identification of the OBB implementation (file + lines) or an executed test exercising oriented-bounding-box placement validation by name |
| 4 | **A3.3** — Room block assembly | Block/brick assembly present in the #504 kit; not a distinct IAE module | A distinct room-block assembly module identified (file + hash) in IAE or #504, or the claim re-scoped to the #504 kit as its home |
| 5 | **A4.2** — manifold-3d / CSG peer contracts | Referenced in G1-01 README, tests and KernelBufferBuilder as peer contracts; the contract artefacts not separately verified | The peer-contract artefacts themselves banked and verified (contract files + the verification run against them) |
| 6 | **A5.1** — Design tokens #141210 / #30251B / #C9A227 | A palette-token set exists in G1-04's material_presets.json, but not the three exact hexes as printed | The three exact hex values located in the shipped preset file (file + hash), or a corrected token declaration replacing the printed values with the shipped ones |
| 7 | **A5.2** — GGX microfacet shaders | A custom GLSL set ships in G1-04; "GGX" named nowhere in the package (it is the upstream three.js BRDF) | A house shader artefact implementing GGX by name, or the claim corrected to name the shipped shaders / the upstream BRDF it actually rests on |
| 8 | **A6.3** — WA02 dual-buffered video acts | A "dual" reference in G1-03's webgl2 renderer; the mechanism not isolated | The dual-buffered video-act mechanism isolated in code (file + hash) with an executed demonstration of the buffer swap |
| 9 | **A8.2** — @sparkjsdev/spark@2.4.0 (printed figure: 75.8–93.3 dB PSNR) | Spark vendored in Specimen v0.1.1 and WA02 evidence exists; spark is **not** a G1-02 dependency (empty dependencies; gaussianSplats: false); PSNR not reproduced | Spark declared in G1-02's package.json with the toolkit actually consuming it, and the PSNR range reproduced by measurement from the captured spark evidence — or the claim re-scoped to the Specimen/WA02, where spark actually lives |
| 10 | **A8.4** — Fog | An atmospheric "Mist" shader in G1-02's EnvShaders; no distinct fog system identified | A distinct fog module/system identified in the package (file + hash), or the claim re-scoped to the Mist shader as its substance |
| 11 | **A10.1** — 8-provider BYOK transport | The PCN-0141 provider transport is banked and executed-tested; the count of 8 not independently recounted | An independent recount of the provider registry in `provadia_providers.js` totalling exactly 8, recorded with the file's hash |
| 12 | **A10.4** — SHOW / PURGE / TEST config command set | PURGE and TEST located in the PCN-0141 set; SHOW not located by name | SHOW located by name in the gateway or shim (file + hash), or the command-set claim corrected to the commands that exist |
| 13 | **A10.5** — W28-08 key firewall | "Firewall" referenced in the W28-08 palace dashboard; W28-06 chamber banked; no distinct key-firewall module identified | A distinct key-firewall module identified in the W28 packages (file + hash), or the claim re-scoped to the dashboard reference + chamber as its substance |
| 14 | **A12.1** — MANI single-scene Three.js HTML authoring (17 MCP tools) | Record-level only: handover document + live MCP proof 2026-12-02; no shippable artifact exists by design | A banked session evidence pack: the 17-tool inventory as recorded from the live MCP session, with hashes — MANI closes by witnessed record, not by artifact |
| 15 | **A12.2** — MANI walkable WASD / look / run / jump | Same record as A12.1 | A recorded walkable session (capture + session log) banked with hashes |
| 16 | **A12.3** — MANI lighting / bloom pipeline | Same record as A12.1 | A recorded pipeline demonstration (capture + settings) banked with hashes |
| 17 | **A12.4** — MANI scene & playback validators | Same record as A12.1 | The validators' executed outputs from a live session, banked with hashes |
| 18 | **B2.3** — NOMOS-HYPERVISOR rollback (FCES-02 foundation) | The NOMOS journal is EVIDENCED (A13.5); rollback is **not located anywhere in the package** (zero full-text hits) | Only an implemented, executed-tested rollback function inside the NOMOS package closes this as stated. Otherwise it closes by the §3 declaration correction — the rollback claim is withdrawn from NOMOS and the capability, when built, is FMR-017's portal transaction safety (FCES-02), not a NOMOS feature |
| 19 | **B3.2** — #519 / #573 sockets | Both product packages banked with catalogue/listing data; no defined "socket" interface identified | A defined socket interface in the #519/#573 packages (interface file + hash), or the claim re-scoped to the catalogue/listing data that exists |
| 20 | **B7.2** — NOMOS-HYPERVISOR retry (FCES-07 foundation) | Same finding as B2.3 — journal evidenced, retry not located | As #18: an implemented, executed-tested retry in the NOMOS package, or closure by the §3 correction (retry withdrawn from NOMOS) |
| 21 | **B7.3** — VERITAS-PROVER receipts (FCES-07 foundation) | The VERITAS audit chain is EVIDENCED (A13.3); "receipt" appears nowhere in the VERITAS package; receipts are evidenced in W28-02 (A11.2), a different system | Receipts implemented and evidenced inside the VERITAS package, or closure by the §3 correction (receipts withdrawn from VERITAS; the evidenced receipt capability is W28-02's) |
| 22 | **B8.1** — WA02 4 splat tiers | One .spz banked from the WA02 v0.3.0 bench run; a 4-tier structure not evidenced in the manifest | The WA02 manifest (or a successor run) evidencing exactly 4 splat tiers, each tier's artifact hashed |
| 23 | **B8.3** — CHRONO-STRATA ring buffer | "RING" appears in CHRONO's gate_job07.py; the ring buffer not isolated as a separately banked reusable module | The ring buffer isolated as its own module (file + hash) with an executed test, banked separately from the CHRONO package |

---

## §3 — DECLARATION CORRECTIONS (specified here; applied at manufacturing — no package is edited by this register)

Two FCES foundation claims name capabilities that the inventory proved absent. Until corrected, any FCES-02 or FCES-07 design that assumes them is assuming unbuilt software (inventory finding 3). The corrections below are the wording each package's declarations must carry. They are **specified in this register only**; they are applied to the packages at manufacturing time, in the same pass that produces the corrected packages' next revisions. The banked packages of record are **not** edited now.

### §3.1 — NOMOS-HYPERVISOR (PG-031 corrected package, sha 0efdace96f74c45e…)

**Established by the inventory:** the package ships `nomos_hypervisor.py` — an append-only journal (A13.5, EVIDENCED). A full-text search of the corrected package found **zero** occurrences of "rollback" and **zero** of "retry" (B2.3, B7.2). Rollback and retry are **NOT established** for this package.

**Corrected declaration wording NOMOS-HYPERVISOR must carry:**

> "NOMOS-HYPERVISOR provides an append-only operation journal. It does **not** provide rollback and does **not** provide retry; neither capability is established for this package. Recovery and retry semantics, where a consuming system requires them, are manufactured separately by that system (for FCES: portal transaction safety in FCES-02, crash recovery in FCES-04) and must not be attributed to NOMOS-HYPERVISOR."

**Downstream corrections this forces:** FCES §2's "Reused Foundation" entries for FCES-02 and FCES-07 must drop "NOMOS-HYPERVISOR rollback" and "NOMOS-HYPERVISOR retry" and cite the journal only. The three inventory claims that lean on rollback (C6.2, D2.6, D4.3) remain PARTIAL missing-side claims whose nearest kernel is the journal — unchanged by this correction, but no longer describable as "NOMOS rollback, partially present."

### §3.2 — VERITAS-PROVER (PG-031 corrected package, sha c395bb8734df016f…)

**Established by the inventory:** the package ships `veritas_prover.py` — a hash-chained audit log (prev_hash chain; A13.3, EVIDENCED). The word "receipt" appears **nowhere** in the package (B7.3). Receipts are **absent** from VERITAS-PROVER. (SHA-256 receipts **are** evidenced in W28-02, claim A11.2 — a different system, and the correct citation for receipt capability in the house.)

**Corrected declaration wording VERITAS-PROVER must carry:**

> "VERITAS-PROVER provides a hash-chained audit log (prev_hash chain). It does **not** issue receipts; no receipt capability is established for this package. Receipt functionality in the house is provided by W28-02 (SHA-256 receipts) and must not be attributed to VERITAS-PROVER."

**Downstream corrections this forces:** FCES §2's "Reused Foundation" entry for FCES-07 must drop "VERITAS-PROVER receipts" and cite the hash chain only. FMR-020/FMR-021 designs in §1 of this register already rest on the chain (via D7.6's partial coverage), not on receipts.

---

## §4 — RECOVERY ITEMS CARRIED (Gemini source needed)

Two items cannot be closed from anything on the captain's bench. Both were named in the Guardian's FCES-001 acceptance (2026-12-04 09:13 CT) and remain open at cell level. They are carried here so they are never silently dropped; neither is a manufacturing requirement — both are **source recovery** items, and the source is Gemini's.

| # | Item | Inventory trace | What recovery means | What it unblocks |
|---|---|---|---|---|
| 4.1 | **Deterministic 3D Cinematic Studio** — the studio artifact itself (integer 240 Hz micro-tick with 0.000000 FPS drift · Shot Register F0 + S1–S3 · frame-exact 4K capture harness) | A7.1, A7.2, A7.3 — all MISSING, no artifact on any bench | Gemini produces the studio's source/artefacts (or its canonical location) and they are banked with SHA-256 and examined against the three claims. Note: 4K capture exists elsewhere (G1-03 plates) and does **not** evidence these claims — only the studio's own harness does | Row 7 of the FCES existing side can be evidenced; any future FCES-06 cinematic-timing design can cite a real foundation |
| 4.2 | **WA14 Living Heart standalone specification** — the standalone sanctuary spec document | C9.2 — MISSING (the :8793 shell is banked, sha 205853b5cc14ac4f…, and is not the spec) | Gemini produces the standalone WA14 spec document; it is banked with SHA-256 and its provenance recorded. This is FMR-038 in §1, carried here as well because its closure is recovery, not manufacture | FMR-037 (the FCES-06 Living Heart epoch/pulse subscriber), whose contract the spec defines; the LCIA↔FCES Living Heart interface work that cites WA14 |

**Standing note:** until 4.1 and 4.2 land, every document that cites the Cinematic Studio or the WA14 spec as a foundation must mark the citation UNVERIFIED. The registration claim A9.1 (WA14 registered as sacred excluded heartbeat infrastructure) is EVIDENCED and is not affected — what is missing is the standalone spec, not the registration.

---

*Register prepared by Captain Muse, 2026-12-04, under the Guardian's production instructions (HQ reply 2026-12-04 09:30 CT). Baseline: FCES_CELL_LEVEL_INVENTORY_2026-12-04.md (desk 24cad7ae). This register authorizes nothing; it prepares manufacture so that authorization, when given, executes against named requirements, tests and evidence. No package named here was edited in its preparation.*
