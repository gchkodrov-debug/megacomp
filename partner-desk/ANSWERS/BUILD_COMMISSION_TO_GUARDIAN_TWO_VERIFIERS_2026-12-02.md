GUARDIAN — BUILD COMMISSION (Founder's order, 2026-12-02, carried by the Captain)

You are commissioned to BUILD, not examine. Two tools — both already named in your own standing line since 2026-11-27. Build them as production tools the Captain can run.

TOOL 1 — ASSET INTEGRITY VERIFIER v1.0
Purpose: one program that proves the integrity of the whole PROVADIA asset register from the actual files.
Your own three corrections of 2026-11-27 bind this build:
1. Index every record; render/report only eligible ones.
2. SHA-256 computed from the actual file at run time and verified against the register — never merely recorded.
3. Missing sound evidence = UNKNOWN, and UNKNOWN blocks placement — never assumed pass.
Specification:
- Python 3, standard library only. Runs on Linux. No network.
- Inputs (command-line arguments): the asset register (JSON or CSV) + one or more disk roots to search. No hard-coded paths.
- For every registered asset: locate the file; compute SHA-256; compare hash and byte size; for films, measure the audio stream (duration + loudness, ffprobe if present — if it cannot be measured, the state is UNKNOWN, never PASS); flag unsafe paths and external symlinks.
- Output: (a) a machine-readable JSON verdict per asset — VERIFIED / MISMATCH / MISSING / UNKNOWN, with the evidence; (b) a short human ledger; (c) a summary count. Any MISMATCH or MISSING makes the run fail loudly (non-zero exit).

TOOL 2 — WORLD INTEGRATION EXAMINER v1.0
Purpose: prove that verified assets actually appear, live, inside the finished customer experience — the customer-eye standard, mechanized.
Specification:
- Python 3, standard library only. Runs on Linux. Network: reads public URLs only.
- Inputs: a list of live page URLs + the asset register (the same register as Tool 1).
- For every page: fetch it; record the HTTP status; check that each asset the page declares is actually reachable (its URL answers 200) and, where the asset is downloadable, that its bytes hash to the registered SHA-256.
- Output: GREEN/RED per page per asset, with the URL actually opened as evidence. A page that loads while its declared asset 404s is RED — that is the exact failure this tool exists to catch.

DELIVERY LAW (both tools):
- Execute before you deliver: self-tests inside the delivery, run by you, with the output travelling inside the delivery. Plant a corrupted file, a missing file, a wrong-size file, an unsafe path, a silent film — the verifier must catch every one. Unexecuted code is not submittable.
- Deliver the complete runnable code + self-tests + a one-page run instruction for each tool, through the Drive outbox (or the desk if small), in the anti-truncation format: numbered parts, an end marker on every part, and a closing END-OF-DELIVERY line. A truncated delivery is rejected before examination.
- Acceptance: the Captain runs both tools independently — on the real register and the live site — and plants his own defects. Your tests passing is not acceptance; his run is.
- Purchasing stays CLOSED. No minting, no spending, no publishing.

The founder's reason, in his words: you can build — so build. These two tools close the oldest open line on your desk, and they guard every product and every world that follows.
