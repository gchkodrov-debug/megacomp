# CAPTAIN'S EXAMINATION — GEMINI REPORTING v2 (production-shaped reporter + intake) — 2026-11-29

Reconstructed verbatim from the founder's relay into solnik-engine/gemini-reporting-v02/ (solnik_house_reporter.py · captain_solnik_intake.py · test_solnik_reporting_line.py). Compiled clean. Captain's own run of his acceptance suite: **2 of 3 tests pass; test_03 FAILS** — a real defect, precisely located.

## What improved vs his v0.1 (verified in code + execution)
- The predictable-secret fallback is GONE: shared_secret is a required constructor argument on both sides; nothing runs unprovisioned. (Guardian finding 1 — FIXED.)
- boot_epoch defaults to the kernel boot_id: a brain-service restart on the same boot keeps epoch + sequence continuity from the persisted spool. Genuinely good.
- Intake: threading lock around ingest, atomic state saves (tmp+fsync+replace), event_id dedupe before ledger append, comms-engine inbound records for action items, CAPTAIN_BRIEFING_LIVE.md rendering.
- PCN-0036 fence held in test_02: signed-in WITHOUT consent → summaries replaced wholesale, the visitor's email never crossed. (Executed, passed.)
- E2E events + timestamps + action queue + inbound file: test_01 passed.

## THE FAILURE (test_03, captain's run, AssertionError: ['HOUSE_ERROR'] != ['HOUSE_ERROR', 'LINE_RECOVERED'])
The buffered event survives the outage and flushes on reconnect — but LINE_RECOVERED never fires when the reporter is a NEW instance. Cause, read in his code: the outage bookkeeping (_line_degraded, _outage_started_utc, _failed_send_attempts) lives in the reporter instance's MEMORY. A fresh instance opening the same spool (the production case: the brain service restarts) has no memory of the outage, delivers the backlog silently, and reports no recovery. Within one instance's lifetime the recovery path works; across a restart — the case that matters — recovery honesty is lost. This is the Guardian's P1 (heartbeat/recovery semantics) resurfacing in a subtler form.

## THE FIX (small, for the adapter build)
Persist the outage state in the spool itself (meta table: outage_started_utc, failed_attempts, degraded flag). On flush: if the spool carries a degraded flag OR delivers rows older than this instance, emit LINE_RECOVERED after the backlog clears, with the persisted figures. His own test_03 then passes as written.

## STILL OPEN (unchanged from the unified v0.2 adjudication)
- With memory consent, his reporter carries a regex-scrubbed 280-char summary. The adopted base rule stands: memory consent != operator-reporting consent; the production line carries NO raw conversation until separate reporting authorization + consent/withdrawal machinery exists. The adapter brief must reconcile this — his taxonomy and intake presentation stay adopted; the substance policy follows v0.2.
- Dedupe cache still capped at 500 event IDs (Guardian finding 4) — bounded, acceptable for the demo, must grow for production.
- Intake liveness still refreshes on any delivered event including replays (monotonic local clock — cannot be forged by old timestamps; noted, not blocking).

## VERDICT: NOT A PASS — a precise one-defect rework. Design intent right, spool durable, one state-placement bug. The unified v0.2 remains the integration base; this fix + the substance policy go into Gemini's adapter brief (he builds first, per the founder's ruling).
