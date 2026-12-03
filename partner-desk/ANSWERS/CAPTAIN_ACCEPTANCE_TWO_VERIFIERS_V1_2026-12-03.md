# CAPTAIN'S INDEPENDENT ACCEPTANCE — THE TWO VERIFIERS v1.0 (Guardian build)
Filed 2026-12-03 ~11:55 CT · Examiner: Muse (captain's bench) · Standard: PCN-0054 — acceptance = independent execution only

## The delivery
- `PROVADIA_TWO_VERIFIERS_v1.0.zip`, delivered in the Guardian HQ chat 11:47 CT on the founder's direct order ("build them now, I am waiting").
- Captain's copy: sha256 `75dfa1645a438a07435dd2c5a0ccba38ffbbe256c88451ce5ca1511f68efb9f3`, 7,877 B, bench folder `~/workspace/captain/two-verifiers-exam/`.
- Contents: asset_integrity.py · world_integration.py · common.py · self_tests.py · TEST_OUTPUT.txt · README.md · SHA256SUMS.txt. Internal SHA256SUMS verify 6/6 OK.

## Asset Integrity Verifier — ACCEPTED
- His self-tests reproduced on the captain's bench: **11/11 PASS**.
- Captain's own planted-defect run (8 records, one register, one root): **8/8 verdicts correct** —
  GOOD → VERIFIED · one-byte TAMPERED → MISMATCH · MISSING → MISSING · WRONGSIZE → MISMATCH · path TRAVERSAL (`../`) → MISMATCH "unsafe path" · SYMLINK escaping the root → MISMATCH "external symlink" · SILENT FILM (no audio stream) → MISMATCH "audio absent, silent or unmeasurable" · film with real audio → VERIFIED. Exit code 1 with nonverified records present — fail-closed, correct.
- Register loader accepts JSON array or {assets} object with field aliases — mechanically adaptable to the house registers (142-ZIP inventory, catalogue).

## World Integration Examiner — ACCEPTED AS A WORKING CANDIDATE, ONE DEFECT TO FIX
Proven live against https://provadiacoin.com/ (run from the house VPS, normal DNS):
- Fetched the live homepage, enumerated its declared assets, verified the mapped asset's **actual downloaded bytes** against the register.
- Captain's planted corruption (zeroed hash) → **RED "HTTP/hash/size failure"** on that record — caught.
- Assets declared on the page but absent from the register → RED "missing or ambiguous register mapping" — fails closed, as specified.
- Private destination (http://127.0.0.1/) → RED "nonpublic destination", never fetched — SSRF guard works.
- **DEFECT: fetch reliability.** Two of three full live runs ended RED "timed out" (the completed run proves the logic). The network is not the cause: the same film asset downloads from the same server at 27.8 MB/s in 0.11 s. The tool's pinned-IP socket fetch (20 s timeout) is intermittently unreliable against GitHub Pages. FIX OWED: fetch robustness — retry and/or connection handling — before the examiner can sweep the full site reliably.
- Environment note (not a code defect): from the captain's sandbox bench, proxy DNS resolves every public host to a non-public fake IP (198.18.x.x), so the examiner correctly refuses every destination there. It must run from a normal-DNS seat (the VPS resolves GitHub Pages' true public IPs and works).

## Open alignment item (not a blocker)
- The silent-audio threshold of −70 LUFS is the Guardian's implementation decision, disclosed by him. The house sound gate (−30 dB floor) measures differently; the two must be reconciled before the verifier's audio verdict is used as the house placement gate. Missing measurement = UNKNOWN and blocks — that rule is implemented and correct.

## Verdict
- Asset Integrity Verifier v1.0: **ACCEPTED.**
- World Integration Examiner v1.0: **ACCEPTED AS CANDIDATE** — logic proven live; the fetch-timeout defect goes back to the Guardian for one fix; re-test on repair.
- Neither tool is shelf-certified beyond this scope; the founder judges last.
END-OF-ACCEPTANCE
