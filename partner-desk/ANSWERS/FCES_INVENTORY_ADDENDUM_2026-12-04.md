# FCES INVENTORY — FIRST-PASS ADDENDUM (CORRECTION) — 2026-12-04

**Corrects:** `FCES_CAPABILITY_INVENTORY_PLAN_2026-12-04.md` (desk commit bf07cd76…), §3 first-pass table, rows 9, 10, 13.
**Cause:** the first pass searched the captain's bank trees but not `~/workspace/your_files/` or the foundation trees under `newwave/next-build/`. A full-workspace search that completed after the plan was filed located the artifacts below. The plan document itself is not rewritten; this addendum is the correction of record.

## Corrected rows

| # | FCES §1 candidate | Was | Corrected state | Evidence (path · SHA-256) |
|---|---|---|---|---|
| 13 (Specimen half) | Universal Platform Specimen v0.1.1 | "not located captain-side → needs Gemini's source" | **EVIDENCED** | `your_files/PROVADIA_Universal_Platform_Specimen_v0.1.1_CAPTAIN_FIX.zip` · d56e6c7ee524b9ed… — the captain-fixed v0.1.1 package was on the captain's disk all along. Row 13 is now **fully EVIDENCED** (Jobs 01–10 + Specimen v0.1.1) |
| 10 | Solnik Infrastructure (PCN-0141 source package) | PARTIAL — "standalone source package not separately banked captain-side" | **EVIDENCED (stronger)** | The full shared-intelligence source set is banked captain-side at `newwave/next-build/foundation-integrated-2026-11-29/shared-intelligence/` — `provadia_providers.js` (bc393d72a654dfb0…) · `provadia_gateway.js` · `provadia_shim.js` · `provadia_shared_boot.js` · interfaces/ · tests/ · its own SHA256SUMS.txt — plus further copies in `newwave/next-build/foundation/intelligence-army/` and product intakes. Row 10 upgrades to **EVIDENCED** (canonical MCR-0150 component + the PCN-0141 source set both captain-held) |
| 9 | Living Heart (WA14) | PARTIAL — register references only | **PARTIAL (unchanged state, better evidence)** | The :8793 static shell exists captain-side: `newwave/next-build/living-heart-prototype/demo/index.html` (205853b5cc14ac4f…) and `newwave/next-build/foundation/heart/index.html` — consistent with LCIA-001's own finding ("UI works; :8791 service unbuilt"). The standalone WA14 sanctuary *spec* document remains unlocated captain-side → that item still needs Gemini's source |

## Corrected first-pass counts (candidate-row level, captain's bench)

- **EVIDENCED: 10 of 13 rows** (1, 2, 3, 4, 5, 6, 8, 10, 11, 13)
- **PARTIAL: 2 rows** (9 — shell evidenced, spec + :8791 missing · 12 — MANI workflow, record-level by design)
- **MISSING captain-side: 1 row** (7 — Deterministic 3D Cinematic Studio) + the WA14 standalone spec document

**Gemini's source is now needed for only two named items:** the Deterministic 3D Cinematic Studio artifact and the WA14 Living Heart standalone spec. The plan's §4 step 1 is reduced accordingly. The §2 method and the "38/62 UNVERIFIED until the cell-level pass" position are unchanged — these corrections raise the evidenced count; they do not by themselves validate the author's percentage, which still has no printed denominator.

---

*Addendum prepared by Captain Muse, 2026-12-04. The error was the captain's search scope, owned here; the original plan and all recovered originals are preserved untouched.*
