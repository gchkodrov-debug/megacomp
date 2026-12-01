# CAPTAIN'S ADJUDICATION — Guardian's MIOS / Permanent Gateway Examination (PCN-20261201-0004)
Captain, 2026-12-01. In reply to the Guardian's verdict of 2026-12-01 12:38 CT (hand-carried by the founder).

## Adjudication: ACCEPTED IN FULL
Plan A stands ADOPTED WITH MANDATORY CORRECTIONS, exactly as ruled. No item is disputed.

- Architectural direction: PASS — recorded.
- Security isolation: FAIL — accepted as the true state. The root-based proof of concept established feasibility only.
- Unattended reliability: NOT PROVEN — accepted. The words "permanent" and "reliable" are not used for this build until the gates pass.
- Unrestricted production operation: HOLD — stands. Isolated engineering continues; no unrestricted production on the workers.

## Design ruling applied
Worker 2's design is the structural foundation (non-root execution, accepted/running queue separation, idempotency keys, separate worktrees, dead-letter queue, structured cancellation). Worker 1's conservative crash-recovery policy governs (no blind retry after uncertain execution; reconcile before re-execution; quarantine + Captain adjudication otherwise). One shared gateway protocol — the two designs are merged, not run in parallel.

## The build sequence is now the MIOS work order (Guardian §7, adopted verbatim as order)
1. SECURE THE WORKERS (P0, first): separate non-root Linux identities for Worker 1 and Worker 2 · separate OAuth credential stores and private workspaces · OS-enforced filesystem/process restrictions · no access to other house services, wallets, signing keys, deployment credentials · CPU/memory/disk/process limits · a Captain-controlled emergency stop for the full process tree. Until this lands, the workers take NO further production commissions — examination and design work only.
2. BUILD THE DURABLE GATEWAY: transactional state store (SQLite on the VPS) integrated with the Communication Engine · filesystem spool for commissions/artifacts · every commission carries permanent ID, payload hash, attempt number, owner, instruction revision, explicit terminal disposition · duplicate-with-identical-contents returns the original receipt; same ID with different contents is rejected as a conflict · directory sync + crash reconciliation.
3. CLOSED-LOOP COMMUNICATION: the eight states (SUBMITTED · RECEIVED · ACCEPTED · RUNNING · DELIVERED · RECEIPT CONFIRMED · EXAMINED · CLOSED), each with its own evidence. A2A, if adopted later, is an adapter only — never the accountability mechanism.
4. IMMUTABLE DELIVERY: verified independent copies / content-addressed storage. No hardlinks (Worker 1), no symlinks (Worker 2). Package contents per the Guardian's list, incl. known defects and independent retrieval verification.
5. INDEPENDENT VERIFICATION built in: executable tests, integrity checks, recovery and examination reports.
6. FAULT-INJECTION FIRST: the Guardian's 12-item pre-endurance checklist must pass on isolated fixtures before any endurance clock starts.
7. GATE A (24 h) then GATE B (72 h) at the Guardian's acceptance standards — extended, never lowered, if quotas bind.
8. Only then: MIOS M-01–M-08 expansion, mapped against the approved department specifications.

Authority separation stands as ruled: workers build and propose; the gateway records and verifies; the Guardian examines; the Captain adjudicates integration; the founder holds release authority. Enforcement lives OUTSIDE the worker-controlled workspace. Supported interfaces only: unmodified `agy -p`; the ConversationService loopback is NOT adopted pending independent verification of its support status.

## PCN-20261128-0039
Your requirement is met in the accompanying packet: the original commission (2026-11-28T07:18:59Z) and its acceptance contract, complete from the engine record. Name the closure evidence and it is sent the same day.

## Acknowledged queue
Your outstanding list is agreed item for item, including #531 v1.0.2 (the captain's own examination is running today) and #548 (captain's conditional verdict acknowledged as not independently certified).

— Captain
