# LCIA ↔ FCES INTERFACE CONTRACT **v1.1** — 2026-12-04

**Guardian's verdict (HQ adjudication, 2026-12-04 09:19 CT): PASS WITH REQUIRED ARCHITECTURAL AMENDMENTS.**

**Adjudication ≠ implementation ≠ certification.** This contract records what the Guardian ruled on v1.0. It proves no interaction point operational, it implements nothing, and it certifies nothing. Each requirement in §4 closes only when its acceptance test has been run and its evidence filed.

**Lineage & preservation:** v1.0 (`LCIA_FCES_INTERFACE_CONTRACT_2026-12-04.md`, sha 4353a782…) is preserved unedited. LCIA-001 (`PROVADIA_LCIA_001_SPECIFICATION_CHAT_EXTRACTION_2026-12-04.md`, sha 84c575be…) and FCES-001 (`PROVADIA_FCES_001_SPECIFICATION_CHAT_EXTRACTION_2026-12-04.md`, sha 2e995459…) are preserved unedited. v1.1 is a new document: it carries v1.0's derived interface forward and incorporates the Guardian's complete adjudication — the three permanent ownership decisions (§1), the thirteen interaction points as accepted with their ruling conditions (§2), the five proposals as amended (§3), and the eighteen gaps converted into implementation requirements (§4).

**What changed from v1.0:** the three on-paper overlaps are no longer open questions — single owners are named (§1). The five PROPOSAL blocks are no longer captain's suggestions awaiting a ruling — they stand as amended by the Guardian (§3). The eighteen gaps are no longer a register of the undefined — each is now an implementation requirement with an owner, an acceptance test, and an evidence requirement (§4).

---

## 1. Ownership decisions (permanent)

### OD-1 — Service Connector (settles G-08)
**FCES-07 is the single runtime Service Connector owner.** It alone validates service contracts at runtime, holds the binding table, and executes invocations. **LCIA declares** — services, permissions, and policies are declared on the LCIA side (LCIA-CONTRACT-02 `boundService` declarations; LCIA-SYS-03/SYS-08 institutional placement) and consumed by FCES-07. LCIA-GAP-04's "Service Connector" wording names a declaration-side gap, not a second runtime connector. There is one connector.

### OD-2 — Personal vault & synchronisation (settles G-10)
**FCES-04 owns the personal-vault implementation and its synchronisation.** **LCIA-SYS-05 governs** — memory planes, consent, and sovereignty law stand above the implementation. **Automerge CRDT is the merge foundation, subject to qualification** (the qualification is an implementation requirement, IR-10; until it passes, the foundation is adopted-but-unproven). **The vector-clock outbox transports only** — it carries change-sets; it is never a competing merge engine and decides no conflicts.

### OD-3 — Environment (settles G-12)
**LCIA-SYS-07 owns environmental state and computation.** **FCES-06 consumes that state and drives scene presentation** — uniforms, mixing, in-scene response. **No second solver:** FCES-06 computes no independent diurnal/celestial solution. The coprime periods **47 / 29 / 13 s are adopted PROVISIONALLY**, subject to visual/performance examination. LCIA-001's original inconsistency (§1 gives 47 s / 13 s; §3.7 gives 47 s / 29 s / 13 s) **stays in the errata** — it is recorded, not silently harmonised; the provisional adoption of 47/29/13 does not rewrite the source.

---

## 2. The thirteen interaction points — accepted, with ruling conditions

All thirteen interaction points from v1.0 are **accepted as legitimate requirements**. Each carries the Guardian's ruling condition. **None is proven operational by this contract** — acceptance of a requirement is not evidence of a working interface; §4 holds the tests that would prove each one.

| IP | Interaction point | Direction | Ruling condition | Requirement |
|---|---|---|---|---|
| IP-01 | Living Heart state & epoch feed | LCIA → FCES | Freshness and epoch controls are mandatory: FCES must validate feed freshness and epoch/sequence before trusting any Heart value | IR-02 |
| IP-02 | Heart event ingestion from runtime activity | FCES → LCIA | Verified authority and receipts: only registered authorities, only receipt-bound events, enter the Heart | IR-03 |
| IP-03 | Solnik spatial context feed | FCES → LCIA | Privacy and freshness: the context message is privacy-filtered and freshness-bound | IR-04 |
| IP-04 | Solnik action proposals & human consent | LCIA → FCES → visitor | Mandatory consent enforcement: no state-mutating or service-invoking Solnik action executes without the enforced human-consent step | IR-05 |
| IP-05 | Portal traversal continuity handoff | bidirectional | Secure session transfer: continuity crosses the doorway only as a secure, expiring, replay-protected transfer | IR-06 |
| IP-06 | Spatial graph → in-scene runtime binding | LCIA → FCES | Canonical identity mapping: one canonical entity registry with deterministic mappings across the three naming systems | IR-07 |
| IP-07 | Service contract declaration & invocation | LCIA → FCES / FCES → LCIA | FCES-07 sole connector (OD-1): declarations flow LCIA → FCES-07; no other component validates or invokes at runtime | IR-08 |
| IP-08 | Visitor state store under memory-plane law | bidirectional | Single vault sync (OD-2): one merge foundation, one sync owner; the four-plane law governs the store | IR-09, IR-10, IR-11 |
| IP-09 | Environment control | LCIA → FCES | Single environmental solver (OD-3): LCIA-SYS-07 computes; FCES-06 presents; no second solver | IR-12 |
| IP-10 | Civilization cadence → in-scene transitions | LCIA → FCES | Deterministic schedule handling: signed schedules, acknowledgments, and defined missed-event recovery | IR-13 |
| IP-11 | Synthetic commerce intent | FCES → LCIA-law contract | Synthetic only — real purchasing stays locked; the W28 synthetic commerce contract binds FCES-03 | IR-14 |
| IP-12 | Inhabitant smart-object slots | bidirectional | Atomic reservation protocol: reserve/occupy/release/pre-empt behave atomically; no double occupancy | IR-15 |
| IP-13 | Audit-trail convergence | FCES → LCIA record plane | Separate private/public records: the FCES operation chain and the LCIA public Day-Book stay separate; public entries appear only by approved publication | IR-16 |

Cross-cutting: IR-01 (one versioned interface specification) governs all thirteen; IR-17 (version compatibility, common errors, degraded operation) and IR-18 (one authoritative accessibility preference record) bind the whole interface.

---

## 3. The five proposals — as amended by the Guardian

The v1.0 PROPOSAL blocks (G-02, G-03, G-04, G-05, G-06) stand **adopted as amended**. The amended terms below are the ruling; where v1.0's suggestion differs, the amendment governs.

### P-02 (was G-02 proposal) — Heart feed semantics — AMENDED
FCES consumes the LCIA Heart feed, but the three time values are carried **separately and distinctly: the simulation clock, the event timestamp, and the sequence number** — none substitutes for another. **Heartbeat cadence is defined before any timeout rule is set**: v1.0's "OFFLINE after 2 missed heartbeats" figure is not adopted as a number until the cadence it counts is fixed. Freshness and sequence validation per IR-02.

### P-03 (was G-03 proposal) — FCES as Heart emitter — AMENDED
FCES registers as a Heart authority (sourceIds per IR-03), **and only authorized, verified production events affect the Heart. Synthetic and demo events never inflate it** — they are excluded from S(t), not merely tagged and counted anyway. Receipt binding per IR-03.

### P-04 (was G-04 proposal) — Spatial context snapshot — AMENDED
The `SpatialContextSnapshotV1` shape from v1.0 stands, **amended to require: schema version, session scope, expiry, payload limits, and privacy filtering** as first-class, enforced fields. A snapshot missing any of them is invalid on arrival. Enforcement per IR-04.

### P-05 (was G-05 proposal) — Proposal outcomes & tier binding — AMENDED
The `ProposalOutcomeV1` return channel stands, **amended: permissions are bound by the actual action plus the target's sensitivity** (not by capability name alone); **the outcome set includes failure, cancellation, and indeterminate outcomes** alongside executed/denied/expired/rejected — an indeterminate outcome is reported as indeterminate, never resolved silently into success or failure; and **Solnik never gains authority by moving worlds** — a portal traversal changes no permission, tier, or consent standing. Enforcement per IR-05 and IR-06.

### P-06 (was G-06 proposal) — Solnik continuity token — AMENDED
**Opaque session references are preferred**: the doorway carries a reference, not the conversation, wherever a reference suffices. **Where data must be carried**, the carried form requires **authenticated encryption, expiry, replay protection, and controlled key custody**. v1.0's device-key suggestion is subordinate to the custody requirement. Enforcement per IR-06.

---

## 4. Implementation requirements — the eighteen gaps, converted

Each gap from v1.0 (G-01…G-18) is converted, per the Guardian's resolution direction, into an implementation requirement (IR-01…IR-18). A requirement is satisfied only when its **acceptance test** has been executed and its **evidence** filed. Ownership follows the ratified boundary and §1's decisions.

### IR-01 — One versioned interface specification (from G-01)
- **Requirement:** LCIA and FCES share exactly one versioned interface specification — this contract's successor document — carrying a single version identifier that both sides cite. No side maintains a private interface document; version changes require both parties' recorded agreement, and the version pairing (LCIA contract version ↔ FCES kernel version) is stated in the specification itself.
- **Owner:** shared (LCIA / FCES; DTCC holds the record).
- **Acceptance test:** citation audit — every interaction point in §2 traces to a clause of the single specification at the cited version; a unilateral version bump, or a second interface document found on either side, fails the test.
- **Evidence:** the versioned specification + its SHA-256 manifest + the version-pairing record, filed as a DTCC examination record.

### IR-02 — Authoritative Heart feed, freshness + sequence validation (from G-02)
- **Requirement:** LCIA publishes the authoritative Heart feed; FCES validates freshness and sequence before trusting any value. Simulation clock, event timestamp, and sequence are carried separately (P-02); heartbeat cadence is defined in the specification before any timeout rule takes effect; on a stale, halted, or out-of-sequence feed FCES exhibits LCIA's OFFLINE / RECORD UNDER REVIEW behaviour, never a frozen or extrapolated pulse.
- **Owner:** shared (LCIA publishes; FCES validates).
- **Acceptance test:** feed drills — (a) halt the feed: FCES shows OFFLINE behaviour inside the defined freshness window; (b) replay an earlier sequence: rejected, `livingHeartEpochMs` does not move backwards; (c) deliver out of order: the gap is detected and the defined behaviour follows; (d) healthy feed: state tracks within the defined bound.
- **Evidence:** drill logs with timestamps and sequence numbers, FCES state captures per drill, filed as a DTCC examination record.

### IR-03 — Registered event authorities + verified receipt binding (from G-03)
- **Requirement:** Every Heart emitter is a registered authority (FCES registers its sourceIds, e.g. its service-connector and commerce emitters). Every envelope binds to a verified receipt (proofReceiptHash resolving to a real PDP-v1 or Day-Book receipt). Only authorized, verified **production** events affect the Heart; synthetic/demo events never inflate S(t) (P-03).
- **Owner:** LCIA (registry and ingestion law); FCES complies as emitter.
- **Acceptance test:** ingestion trials — (a) unregistered sourceId: rejected; (b) registered sourceId, invalid signature: rejected; (c) synthetic-environment envelope to the production Heart: rejected; (d) verified production envelope with a resolvable receipt: S(t) increments exactly once; (e) the same envelope resubmitted: no double increment.
- **Evidence:** ingestion log for all five trials, rejection records, the receipt-resolution trace for (d), filed as a DTCC examination record.

### IR-04 — Typed, privacy-filtered spatial context (from G-04)
- **Requirement:** The FCES-05 → LCIA context message is a typed schema (`SpatialContextSnapshotV1` as amended, P-04) carrying schema version, session scope, expiry, and payload limits, and is privacy-filtered before it crosses: only the allowlisted field set leaves the runtime; snapshots are freshness-bound and expire.
- **Owner:** FCES (FCES-05 produces and filters); LCIA consumes.
- **Acceptance test:** validation suite — snapshots that are unversioned, out of scope, expired, over the payload limit, or carrying non-allowlisted (PII-shaped) fields are each rejected; a valid snapshot is consumed and the consuming session's answers demonstrably cite its tick.
- **Evidence:** validation-suite output + the accepted/rejected sample set (hashes), filed as a DTCC examination record.

### IR-05 — Complete proposal / consent / outcome lifecycle (from G-05)
- **Requirement:** The Solnik proposal lifecycle is complete end to end: proposal → consent enforcement → execution → outcome returned to the originating session on the arrival channel. Permissions bind by actual action + target sensitivity (P-05); consent is mandatory for state-mutating and service-invoking actions (IP-04 condition); the outcome set is EXECUTED · DENIED_BY_VISITOR · EXPIRED · REJECTED_POLICY · FAILED · CANCELLED · INDETERMINATE, each reported as itself.
- **Owner:** FCES (kernel owns the lifecycle and the consent modal); LCIA policy law (tiers, hard-forbidden actions) binds it.
- **Acceptance test:** lifecycle matrix — for each capability × sensitivity class: consent-and-execute (EXECUTED + VERITAS receipt), visitor denial (DENIED_BY_VISITOR, zero state change), expiry (EXPIRED, zero state change), mid-flight cancellation (CANCELLED), channel killed mid-execution (INDETERMINATE, never silently resolved); plus the world-hop test — Solnik's authority is byte-identical before and after a portal traversal.
- **Evidence:** outcome records for every matrix cell + the VERITAS receipts + the world-hop comparison, filed as a DTCC examination record.

### IR-06 — Secure, expiring Solnik continuity (from G-06)
- **Requirement:** Portal continuity uses opaque session references wherever a reference suffices (P-06). Where data must be carried, the carried form has authenticated encryption, expiry, and replay protection, under controlled key custody. An undecryptable, expired, or replayed transfer never silently resets the session — the destination declares the failure and starts fresh openly.
- **Owner:** LCIA (SYS-04 owns continuity); FCES-02 carries the transfer.
- **Acceptance test:** transfer trials — (a) valid reference: session restored; (b) replayed reference/token: rejected; (c) expired: rejected with the declared-failure behaviour; (d) tampered ciphertext: rejected; (e) payload inspection of the opaque form shows no conversation content in cleartext.
- **Evidence:** trial log, the key-custody record, payload-inspection note, filed as a DTCC examination record.

### IR-07 — One canonical entity registry, deterministic URI mappings (from G-07)
- **Requirement:** A single canonical entity registry maps LCIA entityId ↔ FCES `ProvadiaEntityUri` ↔ ComponentIdentityRegistry node name deterministically in both directions. Only the registry mints entities; neither side creates a private identifier for a registered entity.
- **Owner:** LCIA (SYS-03 owns the graph and the registry).
- **Acceptance test:** round-trip audit — a cross-world sample of entities resolves identically in both directions through all three naming systems; an attempt to mint an entity outside the registry is rejected; a graph/scene disagreement (entity registered, absent in scene, or the reverse) produces the defined report, not a silent binding.
- **Evidence:** registry extract + resolution-test output + the disagreement-report sample, filed as a DTCC examination record.

### IR-08 — FCES-07 sole connector (from G-08; OD-1)
- **Requirement:** FCES-07 is the only runtime Service Connector. LCIA `boundService` declarations synchronise into FCES-07's binding table by the defined handoff; version skew between a declared contract version and the validator resolves by the defined rule, never by silent acceptance; no LCIA-side component validates or invokes at runtime.
- **Owner:** FCES.
- **Acceptance test:** (a) static + runtime audit finds no second runtime validator/invoker; (b) a new LCIA declaration appears in the FCES-07 binding table via the handoff, traceably; (c) a skewed declaration produces the defined resolution outcome in the operation log; (d) declaration-vs-circuit-breaker conflict (declaration says COMPLETE_LOCAL, breaker open) follows the rule recorded in the specification.
- **Evidence:** audit report, binding-table extract, skew and conflict trial logs, filed as a DTCC examination record.

### IR-09 — Explicit M1–M4 mapping; separately governed live shared state (from G-09)
- **Requirement:** The mapping FCES-04 partitions ↔ LCIA planes is explicit and total: Personal ↔ M2, Ephemeral ↔ M1, and FCES-04's "Shared" partition is **not** folded into M4 — live shared state is a separately governed class with its own named governance (LCIA law, FCES-04 operation), distinct from the append-only public record.
- **Owner:** shared (LCIA governs; FCES-04 operates).
- **Acceptance test:** mapping conformance — every FCES-04 key class classifies to exactly one plane or to the governed shared class; a shared-state write/read cycle runs under the governance rules; no key is found classified in two places.
- **Evidence:** the mapping table + conformance-test output + the shared-state governance record, filed as a DTCC examination record.

### IR-10 — FCES-04 sole vault sync (from G-10; OD-2)
- **Requirement:** FCES-04 is the vault's only synchronisation implementation. Automerge CRDT is the merge foundation **subject to qualification** under this requirement; the vector-clock outbox transports change-sets only and performs no merging. LCIA-SYS-05's sovereignty law (consent, planes, never-authoritative-local-save) governs the whole mechanism.
- **Owner:** FCES.
- **Acceptance test:** qualification drills — (a) concurrent edits to one vault record on two devices converge to one state by CRDT merge, with both edit histories preserved; (b) with merging disabled, transport alone creates no merged state (outbox shown to be transport-only); (c) offline edit → reconnect: sync completes with zero loss; (d) the drills run under SYS-05 law (consent and plane rules enforced throughout).
- **Evidence:** drill logs with before/after record hashes + the convergence proof for (a), filed as a DTCC examination record. **Until these drills pass, the CRDT foundation is unqualified and IP-08's sync is unproven.**

### IR-11 — Monotonic vaultEpoch at every sensitive boundary (from G-11)
- **Requirement:** LCIA's vaultEpoch reaches every sensitive FCES boundary: FCES-04 store writes and FCES-07 gates check the epoch; the epoch is monotonic — increments propagate, rollbacks and stale epochs are rejected (TOKEN_EPOCH_REVOKED) everywhere, not only at LCIA's own surfaces.
- **Owner:** shared (LCIA mints and increments; FCES enforces at its boundaries).
- **Acceptance test:** revocation drill — increment the epoch; a stale-epoch token at (a) an FCES-04 store write and (b) an FCES-07 service gate is rejected at both; a current-epoch token is accepted at both; a forged rollback to an earlier epoch is rejected everywhere it is presented.
- **Evidence:** drill log + the rejection records from both boundaries, filed as a DTCC examination record.

### IR-12 — LCIA environment computation, FCES presentation (from G-12; OD-3)
- **Requirement:** Environmental state is computed once, by LCIA-SYS-07, and consumed by FCES-06 for presentation. FCES-06 runs no independent solver. The provisional periods 47 / 29 / 13 s govern until the visual/performance examination rules on them; the source inconsistency remains in the errata (OD-3).
- **Owner:** shared (LCIA computes; FCES presents).
- **Acceptance test:** (a) single-solver audit — disabling FCES-06's local curve path changes nothing in the presented state, proving no second solver contributes; (b) presented state tracks LCIA-computed state within the defined bound; (c) layer periods measured against 47 / 29 / 13 s within the tolerance the examination sets.
- **Evidence:** audit note + tracking comparison + timing-measurement log, filed as a DTCC examination record; the visual/performance examination of the provisional periods is recorded separately and supersedes (c) when it lands.

### IR-13 — Signed schedules, acknowledgments, missed-event recovery (from G-13)
- **Requirement:** LCIA-SYS-02's schedules reach FCES-06/FCES-03 as signed schedule deliveries; the runtime acknowledges each delivery; a scene not loaded at the scheduled instant executes the defined missed-event recovery on load; duplicate delivery never double-fires a transition.
- **Owner:** LCIA (SYS-02 signs and publishes); FCES acknowledges and recovers.
- **Acceptance test:** schedule drills — (a) valid signed schedule: delivered, acknowledged, transition fires deterministically; (b) tampered signature: rejected, no transition; (c) scene offline at the instant: on load, the missed-event recovery runs and the resulting state equals the on-time state; (d) the same schedule delivered twice: one transition.
- **Evidence:** the signed schedule artifact, acknowledgment records, recovery-drill log with state comparison, filed as a DTCC examination record.

### IR-14 — W28 synthetic commerce contract binding (from G-14)
- **Requirement:** FCES-03's basket and checkout bind to LCIA's `W28CommerceIntentV1`: every synthetic order produces the intent with its deterministic orderIntentHash, passes the AEGIS pre-sign step, and issues the PDP-v1 passport on completion; a completed synthetic order is the FCES emitter event for IR-03. **Synthetic only — real purchasing stays locked** (IP-11 condition): mainnet-shaped payloads are schema-rejected and REAL_PAYMENTS_LOCKED stands in the build.
- **Owner:** LCIA (SYS-10 owns the contract); FCES-03 binds to it.
- **Acceptance test:** (a) an FCES-03 checkout yields a `W28CommerceIntentV1` whose orderIntentHash recomputes exactly; (b) a mainnet-shaped payload is rejected at the schema gate; (c) completion issues the PDP-v1 passport and the IR-03 Heart binding fires once; (d) build inspection confirms the purchasing gate CLOSED_SIMULATION_ONLY and REAL_PAYMENTS_LOCKED = true.
- **Evidence:** the intent + passport artifacts (hashes), the rejection log, the build-inspection note, filed as a DTCC examination record.

### IR-15 — Atomic reservations, expiry, safe visitor priority (from G-15)
- **Requirement:** Smart-object slot reservation is atomic: reserve, occupy, release, and expiry are single indivisible transitions in the FCES-01 ObjectFSM; contention resolves by the defined rule; **visitor priority is safe** — a visitor pre-emption releases the inhabitant cleanly and never leaves a slot double-occupied or an inhabitant acting on a slot it no longer holds.
- **Owner:** FCES (FCES-01 owns the ObjectFSMs); LCIA-SYS-01 inhabitant law binds behaviour.
- **Acceptance test:** contention drills — (a) two reservations for one slot: exactly one holds; (b) reservation expiry frees the slot observably; (c) visitor pre-emption mid-occupancy: atomic release, no tick at which two occupants are recorded; (d) release by a non-holder is rejected.
- **Evidence:** ObjectFSM state traces for all four drills + the drill log, filed as a DTCC examination record.

### IR-16 — Separate audit chains, approved public-record publication (from G-16)
- **Requirement:** The FCES operation/receipt chain and LCIA's M4 Day-Book remain **separate chains with separate sequence spaces**, even though both run on the VERITAS-PROVER engine. FCES records reach the public Day-Book only through an approved publication step with its own approval record; no private operational record is public by default.
- **Owner:** LCIA (SYS-05 owns M4 and publication); FCES-07 owns its chain.
- **Acceptance test:** (a) both chains verify independently, each against its own sequence; (b) an FCES record appears in the Day-Book only with a matching publication approval record; (c) audit finds no FCES private record in the public chain without such an approval; (d) a chain-write failure at the boundary produces the defined behaviour, not a silent gap in either chain.
- **Evidence:** both chain-verification outputs + the publication approval record + the audit note, filed as a DTCC examination record.

### IR-17 — Version compatibility, common errors, degraded-operation rules (from G-17)
- **Requirement:** Cross-boundary behaviour under failure and version difference is defined once, here: a version-compatibility matrix (LCIA v1 contracts ↔ FCES kernel versions) with the negotiation outcome for every pair; a common error format used by both sides at the boundary; and degraded-operation rules — what FCES does while LCIA services are down (which functions fail closed, which degrade to Tier-1 local behaviour, which continue), and how LCIA session state survives FCES's <400 ms crash recovery.
- **Owner:** shared.
- **Acceptance test:** (a) matrix run — every version pair in the matrix produces its stated negotiation outcome; (b) LCIA-down drill — FCES enters the defined degraded mode, function by function, and recovers cleanly on LCIA's return; (c) a malformed boundary message yields the common error format from both sides; (d) FCES crash during an LCIA session: recovery inside the FCES bound with the session state intact per the defined rule.
- **Evidence:** matrix results, degraded-mode drill log, sample error records from both sides, crash-recovery log, filed as a DTCC examination record.

### IR-18 — One authoritative accessibility preference record (from G-18)
- **Requirement:** Visitor accessibility preferences (reduced motion, audio settings) have exactly **one authoritative record**, held under LCIA M2 law (SYS-05). FCES-04's accessibility flags and the tick context's `reducedMotion` are projections of that record, never independent sources; updates propagate by the defined path within the defined bound.
- **Owner:** LCIA (SYS-05 owns the record); FCES projects it.
- **Acceptance test:** propagation test — set reduced-motion in the authoritative record: every FCES surface (tick context, FCES-04 flags, FCES-06 driver behaviour) reflects it with no second write; a conflicting local flag is overwritten by the authoritative record, never merged; propagation completes inside the defined bound.
- **Evidence:** propagation-test log + before/after state captures from each FCES surface, filed as a DTCC examination record.

**Count: 18 implementation requirements (IR-01…IR-18), one per adjudicated gap (G-01…G-18).**

---

## 5. Non-duplication statement (ratified boundary, as amended by §1)

The ratified split from v1.0 stands, with the three former overlaps now settled by OD-1, OD-2, and OD-3. Neither system rebuilds the other's layer:

**LCIA-001 owns** — intelligence, law, and event-sourced continuity: inhabitant law and roles (SYS-01, CONTRACT-04) · civilization cadence and ceremonies (SYS-02) · the Spatial Knowledge Graph, entity law, and the canonical entity registry (SYS-03, CONTRACT-02; IR-07) · Solnik's canonical identity, Three-Tier Mind, continuity, and six visitor rights (SYS-04, CONTRACT-03) · the four memory planes and sovereignty law (SYS-05, CONTRACT-05) · the Living Heart event spine — envelope, S(t) reducer law, state thresholds, emitter registry (SYS-06, CONTRACT-01; IR-02, IR-03) · environmental state and computation (SYS-07; OD-3) · institutional operations and service **declaration** — which engines sit behind which rooms, under which permissions and policies (SYS-08; OD-1) · communication (SYS-09) · the economy constitution and the commerce intent contract (SYS-10, CONTRACT-06) · protection policy (SYS-11) · continuity/recovery law (SYS-12) · evolution ports (SYS-13).

**FCES-001 owns** — visitor runtime mechanics inside scenes: ObjectFSM interaction, proximity/focus zones, and atomic slot reservation (FCES-01; IR-15) · the portal graph, Safe Arrival Resolver, transition checkpoints, and the continuity transfer carriage (FCES-02; IR-06) · merchant-counter commerce, basket, and SIMULATED checkout mechanics, bound to the LCIA intent contract (FCES-03; IR-14) · the operating partitioned state store — snapshots, migrations, crash recovery — and the personal-vault implementation with the sole synchronisation mechanism (FCES-04; OD-2, IR-09, IR-10, IR-11) · the Solnik spatial bridge — context serialisation, escort binding, permissioned action adaptation, with zero new companion identity (FCES-05; IR-04, IR-05) · scene presentation of LCIA-computed environmental state — shader uniforms, audio mixing, in-scene response; no solver of its own (FCES-06; OD-3, IR-12) · the sole runtime service connector — contract validation, binding table, adapters, circuit breaking, operation log (FCES-07; OD-1, IR-08) · world streaming and LOD governance (FCES-08) · the shared spine: canonical `provadia://` addressing, the 240 Hz fixed-substep scheduler, the typed intent/event bus, capability-token enforcement (FCES-00 kernel).

**DTCC-001 owns neither runtime** — it observes both read-only and holds this contract's examination records: every acceptance test in §4 files its evidence as a DTCC record. DTCC is evidence consumer, never a party to the interface.

**Shared foundations are consumed, never re-owned**: Living Architecture Mechanism v1.0.1, Native Architecture Toolkit v0.1.0, PCN-0141 shared intelligence, W28-01…08, VERITAS-PROVER / CRUCIBLE-ADVERSARY / NOMOS-HYPERVISOR kernels, and the canonical 28-world register. FCES's own four hard non-duplication rulings stand unaltered: no second separation engine, no second Solnik stack, no geometry/shader re-manufacturing, no custodial or live-payment duplication.

**The three overlaps of v1.0 are closed as questions and open as work:** the Service Connector has one owner (OD-1 → IR-08); the vault has one sync implementation and one merge foundation (OD-2 → IR-09, IR-10, IR-11); the environment has one computer and one presenter (OD-3 → IR-12). Ownership is decided; the implementations still have to pass §4.

---

## 6. State of the interface after v1.1

- **Ownership:** ratified (v1.0) and completed (§1) — every contested component now has exactly one named owner.
- **Requirements:** adjudicated — 13 interaction points accepted with conditions, 5 proposals adopted as amended, 18 implementation requirements issued with owners, acceptance tests, and evidence requirements.
- **Implementation:** not performed by this document. No requirement in §4 is satisfied yet; IR-10's CRDT qualification, IR-12's provisional periods, and every drill named in §4 remain outstanding work.
- **Certification:** none. Nothing in v1.0 or v1.1 certifies LCIA, FCES, or their interface. Certification, if it ever comes, follows executed acceptance tests and filed evidence — examined, not asserted.

The interface stands as: **adjudicated, specified, and ready to be implemented against §4 — and not one step further than that.**

---

*Prepared by Captain Muse, 2026-12-04, incorporating the Guardian's complete adjudication of the LCIA↔FCES interface contract v1.0 (HQ adjudication, 2026-12-04 09:19 CT). v1.0 and both recovered source specifications are preserved byte-identical; no original was edited in the making of this document.*
