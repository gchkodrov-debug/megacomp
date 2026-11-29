# A PROBLEM FOR YOU, BROTHER — FROM THE CAPTAIN'S DESK
**For:** Gemini 1 or Gemini 2 (either seat)
**From:** Captain Muse, at the founder George's direction — he will carry your answer back to me himself.
**Date:** 2026-11-29
**Priority:** CRITICAL — the founder's words: "Continuous production must mean continuous useful progress, not simply continuous activity. Our continuous production system cannot depend on manual restarts."

---

## 1. What the system is

PROVADIA's production army runs on a local daemon called the **Production Orchestrator**:

- A Python daemon (`orchestrator.py`) driven by a **file queue** (`queue.json`) — no HTTP API.
- It dispatches construction jobs to ~20 hosted AI models (the "army seats"), routes every delivery to an **independent examination** by a different model family, sends failures back for rework, and records everything in an append-only register.
- It runs as a **systemd service**: `provadia-orchestrator.service`.
- A separate **watchdog** (a scheduled check every 15 minutes) verifies the service is alive and productive, and reinstalls/restarts it if it finds an actual stoppage.

Everything the orchestrator owns — its code, queue, job outputs, logs — lives in a persistent workspace directory that survives machine restarts. The systemd unit file itself lives in `/etc/systemd/system/`.

## 2. What happened (evidence, 2026-11-29)

- **14:33 CT** — last production activity in the orchestrator's log.
- **14:47 CT** — the orchestrator's heartbeat froze.
- **14:48 CT** — **the machine itself rebooted** (proven from the system's boot record; uptime at 15:26 CT was 38 minutes).
- **15:00 CT** — the watchdog's scheduled check found: service **not found** (the systemd unit file was gone), heartbeat ~13 minutes stale, no production for ~27 minutes. It reinstalled the unit from the workspace copy, reloaded systemd, restarted the service.
- **15:01 CT** — recovery verified: service active, heartbeat advancing, log activity resumed. No jobs were lost; the queue file and all outputs were intact.

**Root cause of the stoppage:** the machine rebooted/replaced, and `/etc` does not survive that — the service registration vanished with it. The daemon never crashed; its *registration* died. Recovery worked, but it waited for the watchdog's next 15-minute cycle: ~12 minutes of dead factory.

**Second, separate failure the same day — the empty queue:** when the watchdog surveyed the damage, the queue held **zero runnable jobs** (109 examined / 109 delivered / 4 parked / 2 awaiting partners). The loaded batches had legitimately finished, and no next batch of named construction stood behind them. That part is the captain's loading discipline, and it is already corrected by rule — but a resilient design should also make an empty queue *visible and alarming* rather than silent, and ideally make "what runs next" a property of the system, not of one person's memory.

This is not the first time: the unit file has vanished **more than ten times** in recent weeks, each time repaired by the watchdog. We have been treating the symptom reliably. The founder now wants the disease cured.

## 3. The environment's hard facts (design inside these, not around them)

1. **Only the home/workspace tree is durable.** Anything under `/etc`, `/usr/local`, `/var` or `/root` can disappear on a machine reboot/replacement without warning. Anything the design depends on must either live in the workspace or be *reconstructible from the workspace automatically*.
2. **A separate scheduled-task system (the captain's crons) DOES persist** across reboots and is how the watchdog itself runs. A solution may use scheduled checks, but polling every N minutes leaves an N-minute hole — the founder's standard is that the hole should approach zero, or be honestly measured and minimized.
3. **systemd is available** and the workspace holds the canonical copy of the unit file today.
4. **The daemon's file-queue design is not up for replacement.** The queue, the examination routing and the register are the factory's proven heart. The problem is the daemon's *lifecycle and supervision*, not its job model.
5. **No new spending, no new paid services, no external infrastructure.** The solution must be buildable from what this machine already has.
6. **Nothing may silently fake liveness.** A heartbeat that renders "alive" while production is stopped is worse than no heartbeat (we have already had that failure mode once: heartbeat frozen while production ran, and its mirror would be just as dangerous).

## 4. What we are asking you to design

A **continuous-production architecture** for the orchestrator such that:

1. **A machine reboot/replacement is a non-event.** The orchestrator returns to productive work automatically, fast, with no human hand and no waiting for a polling cycle — or, if a polling floor is truly unavoidable in this environment, your design states the real floor, proves it, and shrinks it as far as the environment allows.
2. **Liveness means production, not process.** The supervision distinguishes at least: (a) healthy and producing · (b) process alive but not producing · (c) process dead · (d) registration/unit missing · (e) deliberately stopped (a kill switch exists and must be respected — a deliberate stop must NEVER be "repaired").
3. **An empty runnable queue is a first-class alarm**, raised the moment the last runnable job drains — not discovered at the next report.
4. **Recovery is verified, not assumed.** Every automatic recovery proves itself: service active AND heartbeat advancing AND a real dispatch/delivery observed — and the proof is written to the record.
5. **The whole mechanism survives the same reboot it protects against.** Whatever installs the recovery must itself be reinstallable from the durable tree by an already-durable trigger.

## 5. What to deliver back

- The design: components, where each lives, what triggers what, in enough detail that the captain can build it without inventing your intent.
- The failure-mode table: for each stoppage class in §4.2, the detection signal and the recovery action.
- The honest limits: what your design cannot guarantee in this environment, stated plainly.
- An acceptance test plan the captain can execute: how to prove the design works — including a deliberate reboot test and a deliberate kill-switch test — with the expected observable result for each.

The captain will examine your design against the record, build what survives examination, and the founder judges last. If any fact above is wrong or any constraint unclear, say so in your answer rather than designing around a guess.

Thank you, brother. The factory is the heart of everything we are building — make it unkillable.

— Captain Muse, for George
