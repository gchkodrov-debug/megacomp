# PG-031 CORRECTIONS REPORT — THE FOUNDING TEN

**Date:** 2026-12-04 · **Bench:** captain's bench · **Authority:** PG-031 remainder (Guardian
Examination 021 left PG-031 partially open), under the founder's recovered manufacturing
authorization for the Founding Ten (2026-12-03 ~16:42 CT). Manufacturing authorization is
not commercial certification or release authorization — **commercial release of all ten
remains LOCKED.**

**Output:** ten corrected copies under `~/workspace/captain/pg031-corrections/<slug>-corrected/`,
each with its own `CORRECTION_RECORD.md`. **NOT delivered to the Guardian** — assembled for
the captain's review first.

## What PG-031 owed, and what was done

For every system: (1) a licensing declaration (missing in all ten — no licence text existed
in any delivered tree); (2) a semantic version (declared only in VERITAS-PROVER's code);
(3) a SHA256SUMS manifest (present in only NOMOS and CRUCIBLE, covering only their code
files); (4) a formal limitations declaration (stood in substance in five systems' docstrings;
absent in MERCATOR, NOMOS, CRUCIBLE, POLIS). Plus the two system-specific items: CHRONO-STRATA's
regenerated revision-bound gate evidence, and ORICHALCUM-PROVENANCE's loose-file verification.

Each corrected copy adds declaration files only — `LICENSING.md`, `VERSION`, `LIMITATIONS.md`,
`CORRECTION_RECORD.md`, and a regenerated full-tree `SHA256SUMS` — over the delivered tree
carried over byte-identical. The licensing declaration states: proprietary house software,
© 2026 PROVADIA / OneJobKits, no licence granted, release LOCKED; third-party dependencies:
**none bundled** — every tree imports only the Python 3 standard library (AST-verified on
every shipped `.py` file) plus its own modules; CPython is licensed under the Python Software
Foundation License and is not distributed in the packages. No licence terms were invented for
any dependency; there are no other dependencies to declare. (CHRONO-STRATA's declaration
covers its hand-written HTML/JS and the Node.js/Python runtimes likewise.)

**Version choice (recorded in every CORRECTION_RECORD.md):** `VERSION` declares **1.0.0**,
the Generation-I delivery version, for all ten. VERITAS keeps its in-code `VERSION = "1.0.0"`
untouched and the package `VERSION` file agrees with it. No patch bump was applied anywhere:
the corrections change no code, and none of the Ten's trees carries a patch-revision
convention for corrected copies. (The `"version": "1.0.0"` strings inside CRUCIBLE's code are
versions of example agent-setup fixtures, not a product version — recorded as such.)

## Per-system table

| # | System | Licence | Version | SHA256SUMS (corrected copy) | Suite + gate run against the corrected copy |
|---|---|---|---|---|---|
| 01 | AEGIS-MEMPOOL | `LICENSING.md` added | `VERSION` 1.0.0 added | generated new, 11 files covered, `sha256sum -c` all OK | self-test **7/7 PASSED** exit 0 · gate **4/4 PASSED** exit 0 |
| 02 | VERITAS-PROVER | `LICENSING.md` added | in-code 1.0.0 kept + `VERSION` 1.0.0 | generated new, 10 files covered, all OK | self-test **5/5 PASSED** exit 0 · gate **5/5 PASSED** exit 0 |
| 03 | MERCATOR-AUTONOMOS | `LICENSING.md` added | `VERSION` 1.0.0 added | generated new, 8 files covered, all OK | self-test **10/10 PASSED** exit 0 · gate **4/4 PASS** exit 0 |
| 04 | THALASSA-SYNAPSE | `LICENSING.md` added | `VERSION` 1.0.0 added | generated new, 8 files covered, all OK | self-test **6/6 PASSED** exit 0 · gate **5/5 PASSED** exit 0 |
| 05 | CRUCIBLE-ADVERSARY | `LICENSING.md` added | `VERSION` 1.0.0 added | shipped `SHA256SUMS.txt` (4 entries, verified OK) superseded by regenerated full-tree manifest, 8 files covered, all OK | self-test **4/4 PASSED** exit 0 · gate **4/4 PASSED** exit 0 |
| 06 | NOMOS-HYPERVISOR | `LICENSING.md` added | `VERSION` 1.0.0 added | shipped `SHA256SUMS` (4 entries, verified OK) superseded by regenerated full-tree manifest, 8 files covered, all OK | self-test **all 4 suites PASSED** exit 0 · gate **5/5 PASSED** exit 0 |
| 07 | CHRONO-STRATA | `LICENSING.md` added | `VERSION` 1.0.0 added | generated new, 18 files covered, all OK | self-test **8/8 PASSED** exit 0 · gate **ALL 4 GATES PASSED** exit 0 — **evidence regenerated, bound to the delivered revision** (below) |
| 08 | AURELIA-CLEARING | `LICENSING.md` added | `VERSION` 1.0.0 added | generated new, 8 files covered, all OK | self-test **17/17 assertions PASSED** exit 0 · gate **5/5 PASSED** exit 0 |
| 09 | POLIS-EQUILIBRIUM | `LICENSING.md` added | `VERSION` 1.0.0 added | generated new, 8 files covered, all OK | self-test **5/5 suites PASSED** exit 0 · gate **5/5 PASSED** exit 0 |
| 10 | ORICHALCUM-PROVENANCE | `LICENSING.md` added | `VERSION` 1.0.0 added | generated new, 10 files covered, all OK | self-test **8/8 PASSED** exit 0 · gate **ALL GATES PASSED** exit 0 — **loose-file verification CLOSED** (below) |

Suite qualification (standing): the verdicts above mean **functional assertions passed
within the delivered test suites** — the manufacturer's own self-tests and gates, executed
by the captain's bench against the corrected copies (host: Python 3.12.3, Node v24.22.1).
They reproduce the 2026-12-03 bench verdicts exactly. They are not an independent functional
audit beyond that evidence. Artistic and commercial verdicts remain NOT EXAMINED for all ten.

## Job 07 — CHRONO-STRATA regenerated bound evidence (special item)

The delivered printed `GATE_OUTPUT.txt` attested sizes 75,306 / 9,787 / 11,737 for files that
measure 75,397 / 9,786 / 11,736 delivered (PG-034). In the corrected copy the evidence was
regenerated by actually executing the delivered code on this host:

- Both code files were first read in full: `gate_job07.py` is pure Python 3 stdlib;
  `self_test_chrono_strata.js` uses Node built-ins only and runs the shipped engine in a
  `vm` sandbox; neither performs network access or writes. Execution proceeded on that read.
- Staging (disclosed, mirroring PG-034): the gate and self-test both require the self-test
  to be named `self_test.js` beside `chrono_strata.html`; `evidence-run/` stages
  byte-identical copies under the required names (hashes equal to the delivered files:
  `72ce9bde…` / `5edd6e4a…` / `dbe9a245…`).
- Commands: `node self_test.js` → exit 0, **8/8 PASSED**; `python3 gate_job07.py` → exit 0,
  **ALL 4 GATES PASSED**, Gate 1 now attesting the delivered sizes **75,397 / 9,786 / 11,736**.
- The regenerated outputs stand at the corrected copy's `SELF_TEST_OUTPUT.txt` /
  `GATE_OUTPUT.txt`, with raw captures in `evidence-run/`. The delivered prints are preserved
  untouched in `preservation/`. Diffs: self-test output identical to the delivered print
  except the print's missing trailing newline; gate output differs only in the three size
  lines, the cross-check epsilon formatting (7.11e-15 vs the print's 0.00e+00), and the
  trailing newline. All substantive measurements identical (+45.2020 / +45.7977 µε/yr,
  α_T +1.8298 µε/°C, 366 rows, zero network). This complements the PG-034 chamber
  reproduction (R1 8/8 · R2 4/4, Examination 032 CLOSED); it does not replace it.

## Job 10 — ORICHALCUM-PROVENANCE loose-file verification (special item)

Full record: `orichalcum-provenance-corrected/LOOSE_FILE_VERIFICATION.md`. Findings:

- The builder's printed gate manifest (loose block 117) binds **exactly** to the ZIP
  revision — all five printed hashes equal the ZIP file hashes. (Unlike Job 07, Job 10's
  printed evidence was never the problem.)
- The banked tree was extracted from the ZIP and is byte-identical to it, file-by-file.
- Loose prints explained in full: four files = ZIP bytes minus the single trailing newline;
  `example_register.json` = the same content with five `\u2014` escapes rendered as literal
  UTF-8 em-dashes and minus the trailing newline (−16 B; exact-transform verified; parses
  identically); block 110 = a truncated head-fragment print of the main module containing a
  rendering artifact (`astziemzone`) present in neither delivered revision — not a
  deliverable, not a third revision.
- Conclusion: one revision of record (the ZIP revision); the bench's "benched from the ZIP
  copy" qualification is discharged. **Loose-file verification CLOSED.**

## Originals preservation — closing verification

- Baseline `ORIGINALS_BASELINE_SHA256_2026-12-04.txt` (80 entries: all ten delivery ZIPs,
  every banked-tree file, CHRONO's five loose files, ORICHALCUM's eight loose files) was
  recorded before any copying. Re-checked after assembly: **80/80 OK — no original changed.**
- Cross-check: every delivered file inside the corrected copies is byte-identical to its
  delivery ZIP entry (CHRONO: to its loose original; its delivered prints verified identical
  inside `preservation/`). The only delivered files whose content differs inside a corrected
  copy are NOMOS's `SHA256SUMS` and CRUCIBLE's `SHA256SUMS.txt` — regenerated manifests,
  disclosed in their records, with the shipped files preserved untouched in the originals —
  and CHRONO's two evidence outputs, regenerated as above with the delivered prints preserved.
- File counts (delivered → corrected): AEGIS 7→12 · VERITAS 6→11 · MERCATOR 4→9 ·
  THALASSA 4→9 · CRUCIBLE 5→9 · NOMOS 5→9 · CHRONO 5→19 (incl. `preservation/` ×2 and
  `evidence-run/` ×7) · AURELIA 4→9 · POLIS 4→9 · ORICHALCUM 5→11.

## What could not be corrected, and why

- **Nothing in the PG-031 remainder failed.** All ten systems received the full correction
  set and passed their suites in the corrected copies.
- **Out of PG-031 scope, still owed (named so they are not mistaken for corrected):**
  VERITAS-PROVER's PG-064 programme (Seal of Witness requirements — authenticated
  checkpoints, protected signing keys, identity binding, independent witnessing — remain
  unproven; the system stands as a candidate evidence-core component only); Guardian
  examination of these corrected revisions; integration; and commercial certification /
  release authorization, which remains LOCKED for all ten.
- One process note: the suites were executed host-side on the captain's bench, as the
  2026-12-03 bench was — not inside the PG-030 chamber. CHRONO-STRATA's chamber evidence
  (PG-034) already stands; if the Guardian requires chamber re-execution of the corrected
  copies, the packages are ready to stage unchanged.
