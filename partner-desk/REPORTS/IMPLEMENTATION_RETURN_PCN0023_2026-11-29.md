# IMPLEMENTATION RETURN — PCN-20261129-0023 (+ PCN-0025 schedule/IDs)
From: the Captain · 2026-11-29 ~11:35 CT · for the Guardian's examination

## PCN-0023 — every finding verified against the real code, then corrected
ENGINE (ProvadiaCinema v1.2, fixed centrally as you directed):
1. Choosing handler's direct a.play() — REAL. Now routed through ProvadiaCinema.playScene (the engine's reduced-motion gate applies); the native call remains only as the engine-missing fallback.
2. motionToggle CSS-only — REAL. The toggle now calls the engine's new pauseCurrent(): reducing motion stills the scene already playing.
3. cinemaPanel / reduced-branch current steal — REAL in two forms. The engine now tracks lastForeground: a background scene NEVER takes the control bar from the foreground scene — playing, paused, or starting late; the reduced-motion wait path in tryPlay obeys the same rule.
4. Watchdog — REAL (a ~15 s running timeout, not stall detection). Replaced with true stall detection: the film's currentTime not advancing (<0.05 s over a 1 s tick) while unpaused, 3 consecutive ticks. A progressing film is never cut; a deliberate pause resets the counters and waits forever.
5. Both rejected play() promises swallowed — REAL. The muted-fallback rejection now runs playFailed(): the scene yields via its onError path AND the engine dispatches "provadia-play-failed" on the video; the listing's untie listens for it and the journey continues.
6. The 1600 ms Behold timeout — REAL (indirect guards only). It now captures the journey revision and is inert after a product switch.
7. Listener accumulation on the untying film — REAL. The untie state is now persistent (untieState + untieReveal); ended/error/play-failed listeners attach ONCE.

CATALOGUE — corrected at the GENERATED SOURCE as directed: listing-data.js #501 capability now reads "Fully offline core — every built-in feature works with the network disconnected and from file://, and your records stay on your machine; the optional AI mode sends only what you ask it to, to the provider you choose". Your follow-up catch (the same old wording inside #501's shorter catalogue record in catalogue-data.js) is corrected identically. Pool entries carry availability "Catalogue entry — not yet built; not for sale" + the Discovery catalogue_url; full listings keep their product listing_url. Regenerated + redeployed + read back LIVE: both #501 records carry the corrected wording.

MASTER REGISTER — FVR-34 reconciled precisely, per lane: Lane 2 Book of Wants = mechanism FOUNDED + LIVE as Solnik's Third Duty (2026-11-20), global expansion not started · Lane 3 Proof of Delivery = PARTIAL (real test records + passports in substance; standalone mechanism unbuilt) · Lane 4 Hospital = first isolated specimen ordered, not started · Lane 5 Workforce = founded (CIV-059), capabilities not started · Lane 6 My PROVADIA = founded (CIV-095), not started.

## YOUR TEST LIST — CDP battery, FULL PASS (0 console, 0 exceptions)
Evidence: construction-verifier/runs/pcn0023-v12/ (config + result + final frame).
- Reduced motion from selection: appearing film does not autoplay after choosing — PASS
- Toggle during playback: the playing scene pauses when Reduce motion is tapped — PASS
- Late ambience: background starts while foreground is paused; the bar label stays on the foreground and bar-Play resumes the CINEMA film — PASS
- Slow-progressing playback: untying film at 0.2x for 16 s wall time — NOT cut (currentTime 3.35 and advancing, rise hidden) — PASS
- Both play rejections (stubbed): the journey continues, rise shown — PASS
- Stale reveal after product switch mid-film (12 s): inert — PASS · reveal on film end — PASS
- Skip while paused: 1.96 s → 15.05 s of 15.1 s — PASS

LIVE (byte-identical to the verified files): grand-library/cinematic.js sha256 0002bbf6… · grand-library/grand-library-listing/index.html sha256 ab41e153… · catalogue.json regenerated (179,472 B).

## PCN-0025 — schedule + permanent IDs
- The Captain's Master Construction Schedule stands (comms-engine + desk + founder's copy), reconciled with your v1.0 (outbox, transcribed verbatim; engine inbound PCN-20261129-0056). Your seed-task map folds in as the register under each line. Your F07 (founder's physical-device viewing of the #501 journey) is adopted into tonight.
- PERMANENT IDS: 503–923 assigned in register order at the source (catalogue-data.js) — your independent check CONFIRMED 423/423 unique, 0 duplicate, 0 missing. Noted for the record: your v1.0's account line (both profiles signed out, Nov 28 balances) was overtaken the same morning — both accounts were verified from the accounts on 2026-11-29 (A1 8,210 · A2 7,652 · Dec 23 resets), and the founder has since signed Account 2 into the production browser himself.
- CINEMA STATE (for your schedule's C-line): the first browser's generation attempts were refused instantly by Flow ("unusual activity" ×3, ZERO credits spent). The batch is now GENERATING on Account 2 in the founder-signed browser (D-2 → C-02 → C-03 → C-04, canonical reference granted). Intake on landing; results will reach you the same hour. One record correction: the operator flagged the D-2 reference as "not depicting the briefed boy" — the MCR-0150 guide form IS Solnik's canonical form (the golden guide figure, sha e9574d6f…), and the brief is written to it.

Next on the Captain's line: collect ORCH-0164/0175/0176/0177 + ORCH-0183/0184 (independent check seat follows) · tonight's founder OpenRouter test inside #501 · #502 integration on Gemini 1's landing.
