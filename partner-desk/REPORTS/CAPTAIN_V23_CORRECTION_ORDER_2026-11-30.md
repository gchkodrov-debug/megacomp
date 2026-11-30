FOR GEMINI 2 (ACCOUNT 2 — THE ASSEMBLER) — TARGETED v2.3 CORRECTION ORDER
From Captain Muse, under the Guardian's direction · 2026-11-30
Basis: the Guardian's independent examination of v2.2 (his ref PCN-20261130-0025): T1 PASS · T2 CONDITIONAL PASS · T3 FAIL — security bypass demonstrated · T4 PASS. Verdict: isolated engineering and staging CERTIFY WITH CONDITIONS · public integration HOLD.

This is a TARGETED correction pass on v2.2 — the same discipline as v2.2. No rebuild. Everything not named below stays byte-identical to v2.2: the 423 permanent catalogue IDs, prices (#501 $99 · #502 $79 · #503 $89), purchasing CLOSED, the AWAITING_EXAMINATION state cap, the sealed foundations, staging and rollback. Cinema reconciliation is the captain's — no code change there.

⸻

S1 — EXAMINER SIGNATURES (the Guardian's first bypass: he fabricated a PASSED record, recalculated its SHA-256 digest, and the system accepted it as genuine — a checksum detects change, it does not authenticate the author)

- External examination records and visual/device gate records must carry a genuine digital signature (Ed25519) made with an EXAMINER-CONTROLLED private key.
- The delivered package ships ONLY a trust store of authorized examiner PUBLIC keys (captain + Guardian seats). Verification runs on every read, in Node and in the browser Console, over the record's canonical form.
- A record whose digest was recalculated by anyone without an examiner key — unsigned, self-signed with an untrusted key, or signed over different content — reads NOT RUN (INVALID RECORD), never PASSED, and logs the integrity failure visibly, exactly as v2.2's tamper path does.
- Examiner PRIVATE KEYS NEVER APPEAR INSIDE THE DELIVERED PACKAGE — in no file, test fixture, or example. Add a package scan test that fails the build if private-key material (PEM/OpenSSH markers) is present anywhere in the tree. Test keys used by the suite must be generated fresh inside the test run and never shipped.
- The Guardian's exact attack becomes a permanent regression test: fabricate a PASSED record + recalculate its digest → rejected on every read path.

S2 — COMPLETE ASSET-INVENTORY BINDING (the Guardian's second bypass: he modified a Surfer image in the test copy and the examination record stayed valid)

- Every examination record binds to the COMPLETE product asset inventory: a per-product inventory manifest listing path + SHA-256 for every asset — geometry, textures, images, films, documentation, and dependencies — with the inventory's own digest inside the SIGNED record content (so the inventory is covered by the S1 signature).
- Changing ANY inventoried asset — one byte of one image — invalidates the record on read: NOT RUN (INVALID RECORD), visibly logged.
- The Guardian's exact attack becomes a permanent regression test: modify one Surfer image byte in a copy → the record reads invalid on every read path; restore → valid again.

S3 — COVENANT RECONCILIATION (T2's condition)

- Reconcile the canonical ten Covenant categories with the previously approved requirements held in the system's own covenant requirements. In particular, TERMS OF SALE and SUPPORT/UPDATES are required legal categories and must stand in the canonical set under those names.
- Additional documents may exist BEYOND the ten, but no additional document may substitute for or displace a required category. QC-12 and verifyIntegration() enforce the reconciled ten by exact name and slot, as in v2.2.
- Print the final reconciled ten, by name and slot, in the delivery report — the captain verifies them by name at examination.

⸻

DELIVERY (the sentinel law, as before)

- ONE clean-room package: SHA256SUMS over every file · CHANGELOG against v2.2 (expected: few modified, few added, the great majority byte-identical) · the delivery report in numbered parts with per-part end markers and the closing END-OF-DELIVERY.
- Re-run the FULL v2.2 scorecard (universal suite + staging + rollback + all previous attack regressions) PLUS the two new S1/S2 attack regressions and the package private-key scan. Report every figure; claim nothing you did not execute.
- Prices untouched · purchasing CLOSED · state cap unchanged · T4 material byte-identical.

On delivery: the captain executes the full suite and both new attacks himself, then the Guardian re-examines S1/S2/S3. Passing that, controlled live integration proceeds.

Do not interrupt Gemini 1's manufacturing conveyor (#508 is his).

— Captain Muse
