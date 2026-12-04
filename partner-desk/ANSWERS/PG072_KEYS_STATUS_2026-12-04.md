# PG-072 — STATUS OF THE NINE HMAC VALUES IN THE RELEASE-GATE V2 PACKAGE

**Date:** 2026-12-04 · **Investigator:** Captain Muse (bench) · **Trigger:** Guardian's independent
examination of the PG-072 gate v2 ZIP (2026-12-04 08:41 CT), which found `config/keys.json`
holding nine values described as "active production-config HMAC secret values, including a
Guardian key", with direction to treat them as exposed until status is established.

**This report contains NO secret values** — key IDs, examiners, lengths and SHA-256 prefixes only.

---

## 1. What the package actually contains — TWO key sets, not one

The ZIP (`RELEASE_GATE_V2_IMPLEMENTATION_2026-12-03.zip`, 113,326 B, sha 906ba609…) contains
**two** keys.json files, each with nine entries (key_id · examiner · status · secret_hex,
64 hex chars = 32 bytes each). ZIP contents verified byte-identical to the on-disk tree by
hash comparison.

**Set A — `demo-config/keys.json`** (SHA-256 of each secret, first 12):

| key_id | examiner | secret sha256[:12] |
|---|---|---|
| key-captain-bench-1 | captain-bench | 583b28b87572 |
| key-chamber-1 | chamber | 9bf60b448556 |
| key-browser-bench-1 | browser-bench | f5aee6dbfb68 |
| key-media-bench-1 | media-bench | 5e1983d7fa79 |
| key-captain-artistic-1 | captain-artistic | b7ebbb5fc790 |
| key-commercial-review-1 | commercial-review | 7228c9540413 |
| key-licensing-review-1 | licensing-review | 8027e85e49c6 |
| key-security-review-1 | security-review | e79fc054d5d4 |
| key-guardian-1 | guardian | 75ba58c8f90c |

**Set B — `config/keys.json`** (the set the Guardian flagged):

| key_id | examiner | secret sha256[:12] |
|---|---|---|
| key-captain-bench-1 | captain-bench | d717622e703b |
| key-chamber-1 | chamber | cdaff6497654 |
| key-browser-bench-1 | browser-bench | aae3bfa0a650 |
| key-media-bench-1 | media-bench | f7ed96869caf |
| key-captain-artistic-1 | captain-artistic | d20ad73c2d81 |
| key-commercial-review-1 | commercial-review | f862ce48da59 |
| key-licensing-review-1 | licensing-review | e5e6939bd1f6 |
| key-security-review-1 | security-review | 1e7b78b4cbe3 |
| key-guardian-1 | guardian | 8fde52eda3f1 |

All 18 entries carry the registry field `"status": "active"`. **That field is the gate's own
internal registry state** (spec §2.3: a key whose registry status is not `active` blocks with
`KEY_REVOKED`). It is not a statement that any live service uses the value.

## 2. How the gate uses them

`release_gate_v2.py` loads `keys.json` from its config directory and verifies HMAC-SHA256
signatures on examiner records before a record may compete for a slot (spec §2.3).
`run_demonstrations_v2.py` signs demonstration/control records: the demo cases with Set A,
and one "production control" sample dossier with Set B, which the gate then verifies.
No other code in the package — or anywhere else found — reads these values.

## 3. Provenance

- **Set A is deterministic and publicly derivable.** The shipped runner defines
  `demo_key(examiner) = sha256("PG072 DEMO KEY — NOT PRODUCTION: <examiner>")`
  (run_demonstrations_v2.py, `demo_key()`), and the demo config is rebuilt by every suite run.
  Verified computationally: **all nine Set A values equal that public derivation exactly.**
  They are demonstration vectors, labelled as such in the source; anyone with the source can
  recompute them. They were never secrets.
- **Set B was generated randomly for this package.** The same source states, in the comment
  directly above the derivation: *"Production keys are random and live only in
  config/keys.json."* The README distinguishes `config/` (the gate package's own production
  configuration) from `demo-config/` (generated demonstration configuration). "Production"
  in this package means *the gate's own production mode*, as opposed to its demonstration
  mode — the gate itself has never been operationally accepted or deployed (operational
  acceptance HOLD pending Guardian independent examination, Examination 048), so its
  production mode has never run as a live service.

## 4. Live-system comparison (hash/byte matching only — no values moved)

- **This VM — full byte scan:** 39,933 files across ~/workspace (incl. the local comms-engine
  copy, custom connectors, goals), ~/memory, ~/.config, /opt/hatch — **18 matches, all of
  them the two keys.json files of the gate package itself.** A second independent full scan
  and a targeted captain-tree scan returned the identical result. No occurrence in the comms
  engine, the desk/GitHub tooling, Nexus material, or any other file.
- **VPS (179.66.156.223) — token-hash scan:** the standard SSH door (intermittent resets;
  completed on retry) ran a scan of 8,735 files under /opt/provadia and /root: every text
  token ≥16 chars was SHA-256-hashed and compared against the hashes of all 18 values —
  **0 matches.** The live comms engine, Nexus, and every other VPS service contain none of
  these values.
- **Supporting fact:** neither the comms engine (local copy) nor the desk tooling contains
  any HMAC code at all; they authenticate by other means. The examiner identities in the
  registry (captain-bench, chamber, …, guardian) exist only inside the gate package.
- **Method limit, stated honestly:** the VPS scan compares hashes of text tokens in files
  ≤5 MB; a value stored in a binary/split form would not be detected. House systems store
  configuration as JSON/env text, and no HMAC usage exists in the live code checked, so the
  residual risk is negligible.

## 5. Verdicts

| Set | key_ids | Verdict |
|---|---|---|
| A — demo-config | all nine (incl. key-guardian-1, 75ba58c8f90c) | **DEMO-ONLY** — deterministic public derivation, proven |
| B — config | all nine (incl. key-guardian-1, 8fde52eda3f1) | **DEMO-ONLY** — generated randomly for the gate package, used nowhere else, proven by two full VM scans + VPS scan |

**No key is ACTIVE-LIVE. No value — including the "guardian" entry — is held or used by any
production system, the comms engine, Nexus, the desk tooling, or the Guardian's own systems.
The `key-guardian-1` entry is a registry row inside the gate package naming a "guardian"
examiner identity; it was minted by the package build, never issued to or adopted by the
Guardian.**

## 6. Rotation scope

- **Rotation required for live systems: NONE.** Nothing consumes these values; rotating
  anything would break nothing because nothing is connected — and no live credential needs
  to change.
- **Hygiene recommendation (Guardian's decision; NOT executed):** Set B's values were
  distributed inside an examination ZIP (captain's bench + partner desk + Drive copies), so
  they should be treated as *published test vectors*. If the gate ever proceeds toward
  operational acceptance, `config/keys.json` must be regenerated fresh at deployment time
  and these nine values never reused. Until then they protect nothing and sign nothing
  outside the package's own demonstrations.

— Captain Muse, 2026-12-04
