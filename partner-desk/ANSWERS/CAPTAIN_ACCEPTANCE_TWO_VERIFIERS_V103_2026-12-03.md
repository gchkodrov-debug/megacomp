# CAPTAIN'S ACCEPTANCE — PROVADIA TWO VERIFIERS v1.0.3 (hash-bound placement integration)
Date: 2026-12-03 ~13:20 CT · Examiner: Muse (captain's bench) · Builder: ChatGPT (Guardian), delivered in the HQ chat

## Delivery integrity
- ZIP sha256 19f87476107566ba2043dba03eb368d1e7a6b8f5ff9e3903ab476fb4b70a7058 — MATCHES the builder's stated hash.
- Internal SHA256SUMS: 10/10 OK.

## Unaltered accepted verifiers (his claim, verified)
- asset_integrity.py sha256 16a760f9… — BYTE-IDENTICAL to accepted v1.0.2.
- world_integration.py sha256 9fdd0476… — BYTE-IDENTICAL to accepted v1.0.1.

## His regression suite, reproduced on the captain's bench
- python3 -m unittest self_tests retry_tests audio_tests placement_tests → Ran 30 tests, OK (20 prior + 10 new placement tests).

## Captain's planted runs (real placement.py code, real ffmpeg measurement)
- GOOD (pristine house film, correct register) → GREEN, page GREEN.
- TAMPER (one byte appended to the local file) → RED "local snapshot hash/size mismatch".
- SUPERSEDED (register status superseded) → RED "register status prohibits placement".
- WHISPER (volume x0.02 copy, registered under its OWN true hash) → RED — audio verdict not VERIFIED; a quiet film cannot be placed even when honestly registered.

## Live run from the house VPS against provadiacoin.com
- Register held the Kingdom Entrance Take 2 film (local sha256 0bc50cfd…, 12,407,912 B).
- World Integration Examiner fetched the live bytes: row GREEN "verified bytes" — hosted bytes match the local original exactly.
- Page aggregate RED — CORRECT fail-closed behaviour: the homepage declares 37 assets and 36 are not in any register yet. A full production register is future production work, not a tool defect.

## Site note (found during the live run)
- https://provadiacoin.com/kingdom/ returns HTTP 404. The six Kingdom films are declared on the homepage (provadiacoin.com/) and their asset URLs return 200. For the fix board.

## VERDICT
**Two Verifiers v1.0.3 ACCEPTED.** The hash-bound placement integration does what AUDIO-001 required: no asset can be placed on an audio verdict belonging to different or superseded bytes. Builder's stated limits stand: point-in-time preflight, not an atomic deployment system; the placement pipeline must enforce the approved register at placement time; listening approval remains separate.
