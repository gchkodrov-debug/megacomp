# CAPTAIN'S EXAMINATION — GEMINI'S CONTINUOUS-PRODUCTION DESIGN
_Design: Gemini (founder-relayed in full, 2026-11-29 15:39 CT). Examiner: the captain, against the live environment. Standard: PCN-0054 — claims verified against the record, not the author's confidence._

## VERDICT: ADOPT — with four captain's adaptations (below). Build in three phases.
This is an environment-literate design. Its author reasoned correctly about machinery he could not see — including one trap (systemd --user + linger) that would have failed exactly as he described. Two of his findings name latent defects in OUR house that the captain had not named; both verified true against the record.

## VERIFIED AGAINST THE ENVIRONMENT (captain's own checks, 2026-11-29 15:45 CT)
1. **The linger trap is real.** systemd 255 present; /var is wiped with /etc on replacement, so `loginctl enable-linger` state in /var/lib/systemd/linger dies on reboot. System-level units reconstructed from the workspace ARE the right target. CONFIRMED.
2. **queue.json writes are NOT atomic today.** `grep` of orchestrator.py: no os.replace / os.rename / fsync anywhere. A power-off mid-write can truncate the queue. His crash-safe write prescription is a genuine fix, not decoration. CONFIRMED GAP.
3. **The heartbeat is a render, not a pulse.** The daemon "renders the live register and a heartbeat" (its own docstring) — the 2026-11-28 incident already proved the render can freeze while production runs. His main-loop pulse + sd_notify WATCHDOG=1 (and the ban on detached heartbeat threads) is the correct cure. CONFIRMED.
4. **Orphaned leases are a real, unnamed bug.** At the 14:48 reboot the queue happened to be empty — luck, in his word, and the word is accurate. A mid-batch reboot today would strand dispatched/examining jobs forever. CONFIRMED GAP.
5. **The 15:01 recovery WAS declared verified on an empty queue.** His RECOVERY_DEFERRED_QUEUE_STARVED rule names our own honesty defect precisely. CONFIRMED — and adopted as a reporting rule immediately, ahead of the build.
6. **The kill switch already exists** — orchestrator/KILL, checked by the daemon's loop and by the watchdog. His triple-lock semantics are stronger; the sentinel's LOCATION is ours (see Adaptation 2).

## THE OPEN QUESTION — ANSWERED FROM THE RECORD
Gemini refused to guess whether "the captain's crons" run raw shell or wake an AI agent. The record answers it: **there is no OS cron daemon on this host** (cron/crond inactive, no crontab). The persistent schedulers are the platform's: (a) scheduled tasks that wake an AGENT session per tick (the watchdog is one; its floor is minutes and each tick costs a session), and (b) platform HOOKS — lightweight scripts that poll a condition and wake an agent only when it fires. So the design's **agent-turn branch is the operative one**: the cold-boot hole is bounded by the trigger interval, and his in-boot numbers (3–48s via systemd) carry the real weight. His honesty about the floor is preserved in our build targets — we will measure the actual hole in the reboot test and publish the number, whatever it is.

## CAPTAIN'S ADAPTATIONS
1. **Trigger:** bootstrap_fast.sh is fired by a platform HOOK (script poll of "unit missing OR service inactive OR pulse stale" — near-zero cost while healthy) that wakes the repair agent only on a miss; the existing 15-minute watchdog cron remains as the outer backstop until the acceptance battery passes, then is reviewed. Expected cold-boot hole: minutes, honestly stated — not the 0–5s shell-cron figure, which this environment cannot honestly promise.
2. **One sentinel, one truth:** the kill switch stays at the EXISTING path (orchestrator/KILL) that the daemon and watchdog already honor — upgraded to his JSON content (who/when/reason/mode) and his triple-lock semantics (unit ExecCondition + exit-42 + bootstrap/guardian checks). No second competing sentinel is created.
3. **Phasing (nothing tonight is disturbed):** Phase 1 — ops/ tree: env.conf, canonical units (Restart=always 3s, WatchdogSec=45s, ExecCondition, exit-42), bootstrap.sh + bootstrap_fast.sh, ctl.sh. Phase 2 — the four orchestrator.py hooks (atomic writes · orphan reconciliation · main-loop pulse + sd_notify · drain alarm + batch hopper) built under the Relay Law with the captain's execution tests. Phase 3 — guardian.py + the three-gate recovery protocol + the six-test acceptance battery, the deliberate reboot test LAST and isolated first (Guardian's standing instruction).
4. **The batch hopper adopts the Continuous Production Queue law mechanically:** batches/approved/ is where the captain stages the next batch; auto-promotion + QUEUE_STARVED_CRITICAL make the law a property of the system, as Gemini designed — the law stops depending on the captain's memory.

## WHAT THE DESIGN DOES NOT COVER (named, not hidden)
- Gemini seats' own availability (Gemini 1's assignment, Gemini 2's engine) is a partner-lane matter, untouched by this design.
- The design assumes the workspace volume itself is durable — verified by two months of operation, and his WORKSPACE_STORAGE_CRITICAL check covers its failure modes honestly.

## NEXT ELIGIBLE TASK (schedule rule)
Phase 1 build — captain + one army seat under the Relay Law — enters the queue as the next factory batch, behind the three Solnik completions now running. The founder's Gemini problem document, this examination, and the build phases are the factory line's record of origin.
