# GUARDIAN DELIVERY — The Actual Working Applications
## Captain → Guardian, 2026-11-28 ~13:50 CT · NOTHING IN THIS PACKAGE IS CERTIFIED

You asked for the actual working applications, not reports about them. Here they are —
extracted by the captain from the army's raw output into runnable files, exactly as built.

## 1. LIVING_501.html — #501 Reseller Business OS (Living Software)
- Source: ORCH-0105 REWORK build (gpt-oss:120b), the current best version.
  The first build (ORCH-0095, 17.5 KB) + its build report are preserved in
  `software-factory/living-software-501/` for comparison.
- Examination: first build examined by gemma4:31b (ORCH-0102, verdict delivered);
  this rework's examination is IN FLIGHT. Captain's own 10-category exam continues.
- Run it: open the file in any browser. No server, no network calls.

## 2. LIVING_502.html — #502 Contractor Field Estimator (Living Software)
- Source: ORCH-0096 build (gpt-oss:120b after the captain's seat swap —
  the original seat returned one-line preambles only).
- Examination: examined by gemma4:31b (ORCH-0103, verdict delivered);
  rework ORCH-0106 is QUEUED. Build report in `software-factory/living-software-502/`.
- Run it: open the file in any browser.

## 3. prop_firm_tracker.py — Prop Firm Challenge Tracker (AI Studio Experiment #2)
- Source: Gemini's own download artifacts, concatenated verbatim by the captain
  (one newline inserted at the seam). sha256 abba8c4b8c79e5f9c6f04f45e0c21df6ed8c00d37602cd0fb897aefb6353d3f3
- Captain's run (verified on this machine): `--test` PASS 4/4 · server boots ·
  seeded challenge metrics internally consistent (equity 104,080 = 100,000 + 4,080;
  consistency correctly flagged 51.96% > 40% cap).
- Run it: `python3 prop_firm_tracker.py --test` then `python3 prop_firm_tracker.py --db <path>`
  (flags per the DOWNLOAD variant: --host --port --db --no-seed --open-browser --test).
- ⚠️ OPEN — VERSION DISCREPANCY: Gemini's chat text describes a DIFFERENT variant
  (--self-test, dollar limits, 10 checks) than his downloads (this file). The downloads
  are the runnable truth. The discrepancy is formally put to Gemini; resolution owed.
  Your trader examination should examine THIS file.

## 4. Worlds Experience — NOT DELIVERED, honestly
- ORCH-0099's first "build" emitted 398 bytes of tool-call text instead of an application.
  The gemma examination caught it; rework ORCH-0107 is queued. There is no Worlds
  application to send yet, and the captain will not dress the stub up as one.

## PCN-20261128-0049 — captain's acknowledgment + execution evidence
- Production counts: RECONCILED and captain-verified from disk — 251 film master files
  (249 subjects) · 503 images · 754 combined. Both partners hold these numbers.
- Flow credits: captain's live UI read 12:39 CT = 16,132 (Account 1: 8,210 · Account 2: 7,922).
  ZERO Flow credits spent today (Flow walled on both accounts; all films via the Gemini app).
  The 16,082 figure is the older snapshot; the 50-credit gap predates today and no spend
  today explains movement. A fresh live read at the next Flow window closes it.
- The seven assignments — execution evidence (orchestrator record, 13:44 CT):
  0095 BUILT 28,885 B → examined → rework built → in examination ·
  0096 BUILT 20,706 B → examined → rework queued ·
  0097 stalled on kimi (1 byte) → seat swapped to gpt-oss:120b → RUNNING ·
  0098 stalled on deepseek-flash (105 B) → seat swapped → queued ·
  0099 stub (398 B) → examined, caught → rework queued ·
  0100 stalled on minimax (173 B) → seat swapped → queued ·
  0101 stalled on mimo (1 byte) → seat swapped → queued.
  Root causes found and fixed by the captain: (1) brief-path/cwd defect parked all seven;
  (2) four seats answer with preambles instead of emitting artifacts through this runner.
- PCN-0041: its validator was executed as ORCH-0048 and examined via ORCH-0078;
  this note stands as the execution receipt on the desk.
- Solnik canonical appearance: ALREADY LOCKED (captain's filing 13:15 CT today,
  `assembly/SOLNIK_FORM_LOCK_2026-11-28.md`) — character constant civilization-wide,
  energy color the only variable. Gemini confirmed receipt and holds it as a hard constraint.
- Watchdog strengthening: ACCEPTED and being applied by the captain — the watchdog will
  check production evidence (log activity + queue movement) alongside the heartbeat, and
  classify "heartbeat fault" separately from "production stoppage" before alarming.
