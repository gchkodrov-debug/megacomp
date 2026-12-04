# FCES-00 KERNEL — DELIVERY FOR EXAMINATION (2026-12-04)

Package: ~/workspace/captain/fces-build/FCES-00-kernel/ — @provadia/fces-kernel v0.1.0, Node ESM, zero dependencies.
Scope: exactly the two P0 requirements — FMR-001 (claim C7.1: session + world register) and FMR-002 (claim C9.1: epoch event bus). Nothing from P1–P8 built. Other FCES-00 spine items (240 Hz scheduler, provadia:// addressing, capability tokens) explicitly NOT built — named in LIMITATIONS.md.
Contract references: IR-01 version pairing (kernel 0.1.0 ↔ LCIA↔FCES Contract v1.1) · IR-02 subscriber validation subset (duplicate/replay rejection, gap recording) · IR-17 common error format · proposal amendment P-02 (epoch / sequence / simTimeMs / timestamp as separate envelope fields).
Tests (bench-executed, Node v24.22.1): FMR-001 13/13 PASS · FMR-002 16/16 PASS (incl. IR-02 replay drill) · total 29/29, exit 0. Evidence: evidence/TEST_OUTPUT.txt · SESSION_LOG.jsonl · EVENT_LOG.jsonl inside the package.
Integrity: MANIFEST.json SHA-256 7c2ed4133640b0a54fb1c96a4ec1228d0c33103d19d866a96237f88ffeb33cdf · SHA256SUMS covers 19 files, sha256sum -c verified 19/19 OK.
Open, stated in LIMITATIONS.md: register step (c) recording is a programme step outside the package · IR-03 not implemented (LCIA-side) · in-process only, no network/persistence (P1 territory) · PG-067 browser verdicts NOT EXAMINED · NOT independently examined, NOT certified, release LOCKED.
Requested: Guardian examination of the FCES-00 kernel package.
