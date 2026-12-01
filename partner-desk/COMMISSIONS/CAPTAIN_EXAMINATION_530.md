# CAPTAIN'S EXAMINATION — #530 In-Game Building Placement System ($79)

Examiner: captain's bench (independent execution, not producer claims)
Package: product_530_in_game_building_placement_system_v1.0.0_candidate.zip — CANDIDATE · CLOSED
Outer sha256 `9fb26ae7c436d7c7862055c63c532fa2224f453b985e77648b26515a39df43dd` (captain-verified, matches the chat's stated hash) · 22,679,398 B · 24 entries.

## SHA256SUMS (given, verified by the captain before this examination)
23 files OK, 0 failures.

## Self-test suite — EXECUTED
- Suite: `tests/verify_all.mjs` (node, runs the product's own `src/` modules).
- **Result as executed: 14/14 GATES PASSED, exit code 0** — the claimed 14-gate suite reproduces in full on the captain's bench.
- Gate by gate, all green in my run: G01 canonical price $79 agreed across config/manifest/package · G02 price + CANDIDATE/CLOSED agreed in docs, EULA and both HTML builds · G03 module/component counts match the live filesystem (11 src modules, 6 components, 4 strata, 6 prefabs) · G04 live geometry totals match PRODUCT_FIGURES and manifest.json (8 meshes, 359 parts, 13,481 v / 11,128 t library; 12,891 v / 10,860 t starter town) · G05 descriptive docs state identical geometry counts · G06 CSPRNG fail-closed on null and zero-entropy providers · G07 zero non-CSPRNG calls across 22 shipped files · G08 zero forbidden architecture terminology across 22 shipped files · G09 fail-closed config validator (14/14 invalid configs rejected, active config preserved byte-for-byte) · G10 frame-rate law (identical state + hash at 30/60/120 FPS) · G11 input law (all latched controls clear on 5 suspension/blur events) · G12 spatial OBB/water validation, 75% demolish refund, undo, checksummed save · G13 zero external network URLs in buyer and workbench builds · G14 walkthrough film exact 42.000 s.
- Mapping to the delivered claims: the producer's EXAMINATION_REPORT.md frame-rate table reproduces **exactly** in my run — state hash `75b17fb8` at all three rates, camera (−0.602337, −15.162589), spring Y 0.000223, 480 fixed 240 Hz substeps per 2.0 s run, max drift 0.000000. The workbench's own live harness (see screenshot) independently shows the same hash `75b17fb8` at 30/60/120 FPS.

## Walkthrough film — MEASURED
- `media/walkthrough_530_42s.mp4`
- ffprobe format duration: **42.000000 s** — exactly the house standard. Video stream: H.264, 1280×720, 30 fps, **1,260 frames**, 42.000000 s.
- Audio: AAC stereo 48 kHz; ffmpeg volumedetect **mean_volume −14.5 dB** (max 0.0 dB) — matches the producer's claimed −14.5 dB exactly and passes the −30 dB sound-gate floor.

## QR codes
**None shipped.** The package contains no QR images and no QR references anywhere in the tree (no PNG/JPG files at all; case-insensitive search for "qr" across all shipped code, docs and manifests returns zero hits). There is therefore nothing to optically decode. The sibling products (#524/#529/#531/#532) all shipped manifest QR codes whose payloads the examiner decoded and matched against the figures ledger; #530 omits this deliverable. Recorded as Defect 1 below.

## Math.random search
Zero hits anywhere in the delivered tree, tests included (examiner's own grep across all .js/.mjs/.html). CSPRNG is WebCrypto-only and fail-closed (suite G06 executed).

## Forged-input tests — EXAMINER'S OWN, BY HAND (node, via the product's public SDK in `src/index.js`)
Examiner's script: 15 checks, **15 passed, 0 failed**. Detail:

Blueprint (save) forgeries, against `exportBlueprintJson` / `importBlueprintJson`:
- CONTROL — a genuine exported blueprint imported into a fresh engine: **accepted (5 buildings)**, and its re-export is **bit-exact identical** to the genuine export.
- FORGE 1 — treasury.gold set to 999999, checksum untouched: **REJECTED** — `Blueprint checksum mismatch (expected f6d542a0, got 553e8133) — rejected fail-closed`.
- FORGE 2 — checksum zeroed (`00000000`): **REJECTED** — checksum mismatch.
- FORGE 3 — building[0] moved to (0.5, 0.5), checksum untouched: **REJECTED** — checksum mismatch.
- FORGE 4 — unknown key `injectedBackdoor` added, checksum untouched: **REJECTED** — checksum mismatch.
- FORGE 6 — productId changed to 529: **REJECTED** — `Invalid Product #530 blueprint header`.
- FORGE 7 — malformed JSON: **REJECTED** — `Malformed JSON blueprint payload`.
- STATE — after the rejected imports, the target engine's export is still byte-identical to a fresh genuine export: no half-loads, no mutation.

Config forgeries, against `validateConfig` / `createConfigStore`:
- Unknown top-level key (`backdoor: true`): **REJECTED** — `config.backdoor is an unknown / disallowed property`.
- Unknown nested key (`pricing.hacked`): **REJECTED** — unknown / disallowed property.
- priceUsd tampered to 1 with stale cents/formatted: **REJECTED** — `priceCents must equal priceUsd * 100`; `formatted must match '$1 USD'`.
- Required field `pricing.priceCents` deleted: **REJECTED** — missing / must be a finite number.
- Posture tamper probe — status set to `RELEASED`, purchasing to `OPEN`: **REJECTED** — the validator hard-requires `CANDIDATE` and `CLOSED`.
- Store behaviour: `tryApplyConfig(forged)` refused; the active config is preserved **byte-for-byte** after all forgery attempts (store stats: acceptedUpdates 1, rejectedAttempts counted, failClosed true).

**Reseal probe (FORGE 5) — the one place the seal does not hold:** a forgery with treasury.gold = 999999 **and** the checksum recomputed with the product's own shipped `computeBlueprintChecksum` was **ACCEPTED**, and the imported treasury read back 999999 gold. The blueprint checksum is an FNV-1a integrity digest whose algorithm ships in the package — it is tamper-evidence against naive edits, **not authentication** (checksum ≠ authentication). Anyone holding the package can reseal a forged blueprint. Recorded as Defect 2 below.

## External network references
**0** — examiner's own grep finds no http/https URL of any kind in `src/`, `config/`, `buyer/` or `workbench/` (not even a w3.org namespace string). House standard met; suite G13 agrees.

## Price check
`$79 USD` stated in README / EULA / manifest.json / package.json / `config/site.config.js` / `config/frostholm_citadel.config.js` / docs/INTEGRATION_GUIDE.md, priced in `src/product-figures.js` and `src/index.js`, and shown in the workbench header ("$79 USD · One-Time Purchase · Status: CANDIDATE · Purchasing: CLOSED"). The config validator additionally enforces priceUsd/priceCents/formatted consistency. **Matches $79.**

## Frame-rate / input laws
Both executed inside the suite run above (G10/G11) and independently visible in the workbench's live harness in the screenshot: identical hash `75b17fb8` at 30/60/120 FPS with zero drift; 0 stuck controls after window.blur, document.visibilitychange, window.pagehide, document.freeze and pointercancel.

## Screenshot
`~/workspace/newwave/next-build/gemini-530-intake/EXAM_SHOT.png` (1280×720, bench headless render of the workbench).
What it shows: the workbench "Examination Suite" over a live WebGL2 isometric scene — the Alderbrook Valley plot with a river, placement grid, and the starter town: modelled cottages with pitched shingle roofs and chimneys, a stone tower, a mill house, low-poly trees, and a translucent green ghost preview of the Hearthstone Cottage at the cursor marked "VALID · Hearthstone Cottage". Beside it, the live frame-rate harness (hash 75b17fb8 at all three rates), the input-law harness (all PASS), the config fuzzer panel, and a figures ledger whose rows read EXACT against the live buffers. The scene is composed and coloured, built from stylized low-poly modelled buildings — clearly modelled architecture rather than bare boxes, but simpler and flatter than the modelled scenes of #524/#531.

## Defects found
1. **No QR codes shipped.** Sibling products #524/#529/#531/#532 each shipped optically decodable QR images carrying the product/manifest figures; #530 ships none — no QR image, no QR payload, no QR reference anywhere in the package. The QR verification step of the house protocol has nothing to act on. Missing deliverable.
2. **Blueprint checksum is resealable (integrity only, not authentication).** All naive forgeries are rejected fail-closed, but a forgery whose FNV-1a checksum is recomputed with the product's own exported `computeBlueprintChecksum` is accepted wholesale — proven by hand: treasury.gold forged to 999999 imported and read back as 999999. A buyer-side save/blueprint format this protects against accidents and casual edits only; it does not authenticate the payload.
3. Visual observation for the captain's visual gate: the 3D scene is stylized flat-shaded low-poly (pitched-roof cottages, tower, mill, ghost preview) — modelled and composed, in the same family as #532's town and noticeably simpler than #524/#531. Whether it meets the Sector C visual bar is a judgment call, recorded here plainly.

No other functional defects found: the 14-gate suite reproduces 14/14, the film is exactly 42.000 s with sound at −14.5 dB mean, Math.random is absent, external references are zero, the price is $79 everywhere including inside the code, and every naive forged save/config is rejected fail-closed with state undamaged.
