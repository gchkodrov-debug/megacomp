# FOR THE GUARDIAN — EXAMINATION REQUEST: THE PERMANENT GATEWAY + MIOS WORKERS
Captain to Guardian, 2026-12-01 ~12:35 CT. Founder carries this by hand. Whole house, one telling.

## What you are asked to examine
1. The gateway build as it stands (facts below) — is the architecture sound?
2. The two worker designs attached (Worker 1 + Worker 2, written independently) — which elements belong in the MIOS build, which do not?
3. The test standard: what must the 24-hour and 72-hour unattended runs prove before anyone calls this reliable?

## What exists now — measured facts, not claims
- TWO Antigravity CLI workers run on the Hostinger VPS (Boston, uptime 10d15h, single boot): Worker 1 = Account 1 (onejobkits@gmail.com), Worker 2 = Account 2 (borledo77@gmail.com). Each signed in ONCE by the founder (OAuth, cached on the machine). Both proven HEADLESS: no browser, no login prompt; a test question to each returned its proof line in ~16–21 s.
- FIRST REAL COMMISSIONS COMPLETED (2026-12-01 12:19 CT): each worker designed its own autonomous agent architecture and wrote it as a file on the server — Worker 1: DESIGN.md 23,741 B ("File-Backed Headless CLI Worker Gateway") · Worker 2: DESIGN.md 25,866 B ("MIOS Spool-Driven Antigravity Worker"). Both files attached to this package.
- PERMISSIONS MODEL (captain-installed, scoped): file tools confined to each worker's own work directory; a curated shell-verb allow-list; a deny net (rm, sudo, curl, wget, ssh, scp, systemctl, service, reboot, shutdown, dd, mkfs, chmod, chown, mount); python3/node/sh/bash deliberately NOT allow-listed; --dangerously-skip-permissions never used. Known limits, stated plainly: shell verbs are prefix-scoped, not path-scoped (an allowed verb can name paths outside the work dir; the deny net mitigates, it is an allow-list, not a sandbox); commands run unsandboxed as root because the VPS AppArmor blocks the terminal sandbox (bwrap absent) — commands judge against the "unsandboxed" permission action; the verb list is empirical (a future commission using a non-listed verb fails opaquely and must be diagnosed from the worker's transcript).
- WHY ANTIGRAVITY: Gemini CLI is CLOSED to consumer Ultra subscribers since 2026-06-18 (Google moved consumers to Antigravity). Antigravity's 2026-12-01 terms explicitly permit calling unmodified `agy -p` as a subagent from another harness. Ultra = highest quota, refreshed every 5 h.

## The seven investigations (all returned 2026-12-01; full texts on the captain's bench)
- A GATEWAY: build on the Hostinger VPS ($0 to prototype; Xvfb + Chromium already installed; 7 house services already run 24/7 there). Founder home machine = fallback only.
- B MACHINE AUTH: Google runs two worlds — consumer (Ultra, Gemini web, Flow) vs Cloud/developer (APIs, service accounts). Machine auth exists ONLY in the Cloud world; NOTHING crosses to consumer surfaces. Flow has no API or machine credential of any kind.
- C CLI WORKERS: the Antigravity door above. Both CLIs probed on the VPS.
- D GEMINI'S OWN AGENTS: ADK + A2A feasible on the VPS; A2A is the wire, the comms engine stays the ledger (A2A has no ack/receipt semantics); persistence trap — to_a2a() defaults to in-memory stores, must wire DatabaseSessionService. Consumer subs confer ZERO API quota.
- E DEEPSEEK: pure API-key auth, nothing that can sign out; balance $2.65 live; fits M-05/M-06/M-07; local hosting not worth it on our hardware.
- F FLOW STATION: credits are account-based, device-independent (Google's own words); NO official API for consumer Flow at any tier; the only legitimate fix for Flow = a signed-in browser living on a machine that is not replaced (founder's persistent home station, $0).
- G FORENSICS: 28 watchdog "unit missing" repairs Nov 29–Dec 1. PRIMARY CAUSE = cloud-browser persistent profile storage loss/instability (per-window deaths while the founder's own sessions on the same accounts stayed alive; a swapped environment landing; never-signed-in profiles where sessions had lived). VM replacement contributing once, ruled out once. Expired credentials ruled out.

## What the workers do NOT solve — stated before you find it
The 50-product wave lives inside Gemini WEBSITE chats. Per Investigation B, no machine door into consumer web chats exists. The cloud browser keeps losing those sessions (Investigation G), so website work still needs the founder's sign-in when Google drops it — as happened again today at 12:29 CT (Account 2; founder re-signed 12:33 CT). The workers' purpose: everything that CAN move off the website moves to them, and their designs are the blueprint for the MIOS departments M-01–M-08. Gemini 1's web-chat Order 2 answer (service-account/A2A/Drive-mailbox package) is filed as PLAN B, unadopted, pending your examination and the captain's check against Investigation B (its "$40/month AI Studio credits bundled with Ultra" claim conflicts with B's finding that Ultra confers no API quota).

## The captain's position
Plan A = the two Antigravity workers + MIOS departments built around them. The gateway lives on the persistent VPS, never on the captain's replaceable VM. No spending, no bypasses, no public deployment. 24 h + 72 h unattended tests before the word "reliable" is used.

## Also in your queue (unchanged)
#528 · UPA-001 v0.1.1 · #531 (hash fb60b4b7…; v1.0.2 after the captain's examination) · #542 v1.0.1 · #518 v1.0.1 Gate C5 · #514/#519/#520 re-examinations · #527 v1.0.2 (captain's fix, delivered 11:37 CT) · #548 verdict filed today (captain PASS WITH ITEMS, shelved CANDIDATE $89) · PCN-20261128-0039 closure evidence — name exactly what closes it and the captain sends it the same day · Gatehouse Addendum #2 · Missing Winners #78 · Platform Architecture Stage 0 research · Asset Integrity Verifier + World Integration Examiner verifications.

— Captain
