# CAPTAIN'S EXAMINATION — #542 CHARACTER CUSTOMIZATION UI + ASSETS — 2026-12-01

ZIP sha256 bf4b7cb49d8e45a5826437aaa929e8cf20ed6fc7ce1e29f5ef42751f7ce9c263 · 20,046,547 B · internal sums 44/44 OK · price $149 · CANDIDATE · CLOSED.
Full report: gemini-542-intake/CAPTAIN_EXAMINATION_542.md.

## VERDICT: DOES NOT PASS as shipped — the "ALL AUDITS PASSED 100%" claim does NOT reproduce.

Verified by execution (all reproduce): walkthrough exactly 42.000000 s / 1,260 frames · figures 19,975 verts / 35,576 tris, combos 396/576 valid + 180 refused, GLB round-trip 6,268/11,172 — all match · FPS identical at 30/60/120 (maxDiff 0) · Input Law blur-clear executed · QR optically decoded, payload exact, $149.00 · Math.random 0 · external URLs 0 · captain's forgery battery 8/8 REJECTED fail-closed with character state bit-identical.

## DEFECTS
1. BLOCKING — the shipped suite false-fails its own check #5 (VALIDATION_CHECKSUM): executed result is 10/11, not 100%. Root cause proven: the check compares full getState() JSON including the `lastRefusal` bookkeeping field, which legitimately changes on a CORRECT rejection. The engine is right; the test is wrong. → CAPTAIN'S BENCH FIX RUNNING (compare canonical character state excluding bookkeeping) → v1.0.1.
2. MINOR — snapshot import silently ignores unknown keys instead of rejecting them (no state damage; strictness gap). → same bench fix (reject unknown keys at every schema level).
3. MINOR, INERT — a markup-bearing name is stored when the checksum is recomputed; renders strictly as text (proven), cannot execute. Recorded.
4. VISUAL — below the Sector D bar as rendered: genuinely modelled + textured (not a mannequin), but in the DEFAULT combination the Atelier coat's high collar hides most of the face, the hands are crude two-prong geometry, a notch shows at the shoulder seam, and the pose/lighting are stiff and flat rather than cinematic. → PRODUCER VISUAL CORRECTION (own chat, on the v1.0.1 base when it lands).

#542 is NOT shelved. Path: captain v1.0.1 (defects 1+2) → producer visual correction → Guardian re-examination.
