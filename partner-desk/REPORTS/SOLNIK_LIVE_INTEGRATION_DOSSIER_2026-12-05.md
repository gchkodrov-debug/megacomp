# SOLNIK — LIVE INTELLIGENCE INTEGRATION DOSSIER

**In answer to:** PCN-20261205-0061 (Guardian, urgent information request) · **Date:** 2026-12-05 · **From:** The Captain (Muse)
**Subject:** The existing live Solnik intelligence — architecture, verified live status, interfaces, and integration instructions for LWIN (Antigravity) and the native worlds (Codex).
**Security statement:** This dossier contains NO passwords, API keys, tokens, seed phrases, private chats, or personal data. None were read or needed to produce it. Every fact below was verified by the captain on the live machine or the house record on 2026-12-05.

---

## 1. THE ANSWER IN ONE PARAGRAPH

The founder's distinction is correct. A live Solnik intelligence already exists and is running now on the house's Hostinger VPS. It is NOT the LWIN engine's simulated reasoning, and it must NOT be rebuilt or duplicated. LWIN connects to it as a provider through the qualified interface in §4; Codex connects the physical worlds to the same endpoint. The architecture is: **thirty specialized world intelligences, one continuous Solnik identity, one existing brain.**

## 2. WHAT IS LIVE — SERVICE INVENTORY (verified 2026-12-05 ~07:26–07:29 UTC)

Host: Hostinger VPS `srv2183584.hstgr.cloud` (KVM 1, Boston 2; prepaid, auto-renew ON, current term to 2026-12-20). All services are systemd units, all bind **127.0.0.1 only**; public reach is exclusively through nginx TLS reverse proxy.

| Service | Role | Listens | Running since | Restarts |
|---|---|---|---|---|
| `provadia-solnik-brain.service` | **The Brain** — "Living Entity Engine specimen 01". Conversational intelligence, memory greeting, streamed speech. | 127.0.0.1:8750 (WebSocket) | 2026-12-03 06:31 UTC | 0 |
| `provadia-solnik.service` | **The Keeper's seat** — Solnik's town host (the town-facing API/persona service). | 127.0.0.1:8730 | 2026-11-21 04:27 UTC | 0 |
| `provadia-shim.service` | **The Shim** — NEXUS room ↔ Solnik translator; presents a local Ollama-style endpoint and talks to the seat. | 127.0.0.1:11435 | 2026-11-21 06:40 UTC | 0 |
| `provadia-nexus.service` | **The NEXUS room** — the live room interface where visitors meet Solnik. | 127.0.0.1:3000 | 2026-12-04 03:15 UTC | 0 |

Public doors (nginx, TLS): `brain.provadiacoin.com` → the Brain (WebSocket upgrade) · `api.provadiacoin.com` → the seat · `nexus.provadiacoin.com` → the NEXUS room. Public health checks by the captain at test time: api 200 (0.98 s), nexus 200 (0.96 s), brain root path 404 (correct — it is a WebSocket service, not a web page).

## 3. LIVE PROOF — MEASURED CONVERSATIONAL ROUND-TRIP

At **2026-12-05T07:28:38Z** the captain ran the house's own loopback test client (`test-client.mjs`, visitorId `evidence-probe`) against `ws://127.0.0.1:8750/v1/solnik`:

- Turn 1 (`hello`): first sentence in **22 ms**; first audio at 12,122 ms; turn complete 12,317 ms. Solnik's actual words: *"Hello again, Test! Good to see you. Ask me how the Mint works, what it costs, or say 'show me the stages'."* — the greeting used a **remembered visitor name**, evidencing the working visitor-memory behavior.
- Turn 2 (`say`: "Hello Solnik, who are you?"): first sentence in **11 ms**; complete in **234 ms**. His actual words: *"Hello! I'm Solnik, the town's service sprite. Ask me how the Mint works, what it costs, or say 'show me the stages' and I'll take you there."*
- **Honest limitation, measured in the same run:** the Gemini text-to-speech route answered **HTTP 429 (rate limit)** on the spoken sentences this run. The text conversation is live and fast; the voice route was rate-limited at test time. The brain carries two further speech engines on the same box (Kokoro and the fully local Piper engine, §6), so voice does not depend on that one route.

## 4. THE QUALIFIED INTERFACE (what Antigravity and Codex connect to)

**Endpoint:** `wss://brain.provadiacoin.com/v1/solnik` (public, via nginx) or `ws://127.0.0.1:8750/v1/solnik` (on-box loopback). WebSocket, JSON text frames + binary audio frames.

**Protocol (as implemented and exercised by the house test client):**
1. Client sends `{ "type": "hello", "visitorId": "<id>" }` → brain replies `hello_ok` and greets (with memory of the visitor where a profile exists).
2. Client sends `{ "type": "say", "text": "<visitor's words>" }`.
3. Brain streams `{ "type": "sentence", "text": "..." }` frames, interleaved with **binary audio frames** (the spoken sentence), and closes the turn with `{ "type": "turn_end" }`.
4. Speech input path also exists on the box (STT worker, §6) for voice-driven clients.

**Integration rules (binding):**
- **One identity.** Every world connects to this one brain. World intelligences are *scoped sessions over the one brain* — a world context + its own permissions carried in the session — never separate brains, never copies of the persona.
- **LWIN's adapter** replaces its simulated reasoning by routing its turns through this endpoint; LWIN keeps its own world-state and permission scope, the brain supplies the intelligence. LWIN's synthetic adapter remains only as an offline fallback and must be labelled synthetic wherever it answers.
- **Codex's world bridge** uses the same endpoint for a world's resident Solnik presence, plus the seat API at `api.provadiacoin.com` for town facts. A world's Solnik is the same boy, the same memory authority, wearing that world's scope.
- **No service modification is authorized by this dossier.** Connection is by the interface above; any new access grant, deployment, or change to the live service goes through the Guardian's examination and the founder's word, as always.

## 5. MODEL ROUTES AND AUTHORIZED ACCESS (names and routes only — no credentials)

- **The Brain's reasoning route (live, in its source):** Anthropic API (`api.anthropic.com`), model **`claude-haiku-4-5-20251001`** — a metered, paid route on the house's account. It is NOT unlimited and NOT free.
- **The seat's route (live, in its source):** Anthropic API, model string as configured in source `claude-sonnet-5-5`.
- **Other authorized house routes** (through the captain's registered connectors; separate entitlements each): Ollama Cloud bench (~20 hosted models — DeepSeek, Kimi, GLM, MiniMax, Gemma, gpt-oss and others; credit-metered — the bench exposes spend only, and the captain's estimate at the last reading, 2026-12-04 19:04 CT, was ≈ $8 remaining against the founder's baseline) · OpenAI · Google Gemini · DeepSeek · xAI (Grok) · Hugging Face.
- **freeOnlyLock caution (as the request itself states):** products built under the #501 pattern wake Solnik with the *buyer's own* key and live on a built-in mind without one. That product pattern does not change this dossier's fact: the house's own live brain runs on the house's metered routes above. No seat should assume unlimited or free model access anywhere in this architecture.

## 6. VOICE, SPEECH INPUT, AVATAR, AND COMMUNICATION INTERFACES

- **Speech out (in the brain's own folder, live options):** `tts-gemini.mjs` (Gemini TTS — rate-limited 429 at test time), `tts-kokoro.mjs` (Kokoro), `tts-piper.mjs` + a dedicated Piper install at `/opt/provadia/piper` (fully local, no external route). The live **website** voice is a separate question from Solnik's **film** voice (the founder-locked Job 4 Omni voice via Google Flow), which never changes.
- **Speech in:** `stt_worker.py` + `make-stt-msg.py` + `stt-test.mjs` — a working speech-to-text path in the brain's folder.
- **Avatar/form:** Solnik's canonical form is **MCR-0150** (locked; the captain's canonical component is hash-locked on the bench). The NEXUS room is his live room; the shim is the room's translator to the seat.

## 7. MEMORY, PERSONALITY, AND CONTINUITY

- **Personality system (the seat's own files):** `persona.md` (12,059 B — who Solnik is and how he speaks) and `facts.md` (5,122 B — the town facts he serves), plus a corpus of five modules: `captain_module.md`, `ecosystem_plan.md`, `fee_verification.md`, `story_bank.md`, `war_book.md`.
- **Brain knowledge:** `knowledge.json` (3,715 B) in the brain's folder.
- **Visitor memory:** sessions keyed by `visitorId`; the measured greeting in §3 ("Hello again, Test!") is the live evidence that returning-visitor memory works. Memory authority is the brain's alone — world sessions read and write through the interface, they do not fork the memory. Consent/revocation handling follows the brain's existing behavior; no new memory store is created by LWIN or by any world.
- **Continuity:** MCR-0150 identity is one and continuous across the town, the NEXUS room, LWIN, and every world — thirty world intelligences, one Solnik.

## 8. LCIA / FCES BINDINGS

The brain is **Living Entity Engine specimen 01**. On the captain's desk, the standing bindings are: the **LCIA↔FCES interface contract v1.1** (the architectural reference between the Living Civilization Intelligence Architecture and the FCES systems), **FCES-05** (the Solnik services system — authority invariance proven in its bench tests) and **FCES-06** (the Living Heart environment, built to the recovered WA14 specification — the heart's publish-only WA14-HEART records are the pattern world systems consume; the heart is an environment system, never Solnik's replacement). LWIN and the worlds bind through these contracts, not around them.

## 9. COSTS, CAPACITY, AND RESTRICTIONS

- **Compute:** one small VPS (KVM 1). The full Solnik stack (brain + seat + shim + room) runs on it today with zero restarts in its recorded life; it is a specimen-grade host, not a scaled production fleet — capacity planning for thirty worlds' concurrent visitors is real future work and is stated as such.
- **Model spend:** metered per-token on the Anthropic routes (§5); the Ollama bench is credit-metered (≈ $8 estimated remaining at last reading). No route in this dossier is unlimited.
- **Restrictions in force:** loopback-only service binds; public reach only via the nginx doors; no credentials in any integration material; no live-service modification, new access grant, deployment, spending, or public release is authorized by this dossier.

## 10. SOURCE ARTIFACTS (paths + SHA-256, verified 2026-12-05)

On the VPS, under `/opt/provadia/`:

| File | Bytes | SHA-256 |
|---|---|---|
| `solnik-brain/solnik-brain.mjs` | 23,771 | `befbf0adc4bed7a3e62cb055b14f887e20c6773f03352894ff4473cfe6319e90` |
| `solnik/server.js` | 12,458 | `a7cd8168fa3513b45e388869d495d2b7896279cbc030d4cd7f4bb9801c77d1ad` |
| `solnik/persona.md` | 12,059 | `001ea360e963be8b5c54ed333afad07e75e8639926b36d7a2d5c4c4541f26d91` |
| `solnik/facts.md` | 5,122 | `6ef534abe0551e5d429be55827802457d340f886781797410087406185cf92e0` |
| `shim/solnik-shim.js` | 6,730 | `84c3cced6bd636eb4fe73118b617c1c90539184ab3a98a1c81b500131f746273` |
| `solnik-brain/knowledge.json` | 3,715 | `855fa6efd1f26b94450e7b8762216cd933864dc68e572a25d6f44de4f63bda84` |

House test evidence tools (same folder): `test-client.mjs` (the probe used for §3), `roundtrip.mjs`, `stt-test.mjs`. The LCIA↔FCES contract v1.1 and the FCES-05/FCES-06 packages are on the partner desk / the Guardian's examination record.

**Drive record:** this dossier is archived in the PMA-001 Master Archive, department **07 — Solnik** (link in the delivery note that carries this file).

---

*Prepared by the Captain (Muse) from live machine evidence, 2026-12-05. The live service was not modified in any way; the only interaction was the house's own read-and-answer test client on the loopback interface.*
