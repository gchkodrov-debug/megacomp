# TEMPLATE 501 — THE CAPTAIN'S SIGNATURE TEMPLATE

**Founder's ruling (George, 2026-12-01 14:10–14:16 CT):** product #501 is the captain's
signature template. Every product carries the full #501 pattern — Solnik inside, his brain
behind the product, the living presentation, the films, the whole standard — "and even
more." Products already shelved that drifted from it are reconstructed to it immediately.
This document is the spec those reconstruction commissions carry.

**How this template was written:** by reading #501 as it exists on disk, file by file.
Every element below cites the #501 file and mechanism it comes from. Where a binding
house law postdates #501's build (the 42.000 s film, 4K plates, END-OF-DELIVERY, gate
output inside the ZIP), the element says so plainly and states both #501's original form
and the current requirement. Nothing is claimed for #501 that #501 does not do.

## Sources of record (all read for this document)

| #501 artifact | File | Identity |
|---|---|---|
| Certified product (engine + intelligence, one file) | `baselines/BASELINE_001_2026-11-28/RESELLER_BUSINESS_OS_501_CERTIFIED.html` | 245,655 B · sha256 `c9df5e52…` — byte-identical to `software-factory/living-software-501/intelligence-v2/reseller_business_os_v2_1.html` |
| Cinematic masterpiece (certified engine + intelligence bridge + cinematic Solnik) | `foundation-integrated-2026-11-29/product-501-cinematic/provadia_501_reseller_living_software.html` | recorded sha256 `24ea7f46…` in its `INTEGRATION_AND_TEST_REPORT.md` (84/84 executed checks) |
| Solnik appearance engine (decoupled, PROVADIA-wide) | `foundation-integrated-2026-11-29/product-501-cinematic/provadia-solnik-module/provadia-solnik-avatar.js` | `ProvadiaSolnikAvatar` |
| Intelligence bridge (host socket) | `foundation-integrated-2026-11-29/product-501-cinematic/source/provadia_501_intelligence_bridge.js` | `Provadia501Intelligence` |
| Provider interface contract | `software-factory/living-software-501/intelligence-v2/PROVIDER_INTERFACE_CONTRACT.md` | founder requirement, 2026-11-28 16:33 CT |
| Intelligence acceptance checklist | `software-factory/living-software-501/intelligence-v2/INTEGRATION_ACCEPTANCE.md` | §1–§7 + founder Checks 0, 8–12 |
| Living shell (presentation wrapper) | `software-factory/living-software-501/LIVING_501.html` + `LIVING_501_BUILD_REPORT.md` | 13 capability nodes, Solnik guide panel |
| Grand Library journey (the living listing) | `software-factory/living-software-501/journey/grand_library_501_journey.html` | `STAGE_MAP`, `STAGE_SOLNIK_COPY` |
| Buyer package | `software-factory/specimen-501/package/ResellerBusinessOS-1.0/` | app + README + INSTALL-GUIDE + LICENSE.txt + MANIFEST.sha256 + screenshots |
| Product data of record | `assembly/PRODUCT_DATA_501.json` | 13 verified capabilities, media list, commercial state |

---

## PART 1 — THE TEMPLATE: ELEMENTS EVERY PRODUCT MUST CARRY

Each element is a checkable requirement. "Verify" = how an examiner proves it by
execution or by looking. An element that cannot be verified is not met.

### T-01 · SOLNIK INSIDE — figure and brain, two layers
- **Figure:** Solnik is visibly present inside the product's own main view — in #501 a
  dedicated alcove beside the instrument holding `<canvas id="solnikCanvas">`, captioned
  "SOLNIK · MCR-0150", rendering the canonical luminous golden particle boy (MCR-0150).
  In the cinematic build the figure is the decoupled `ProvadiaSolnikAvatar` module with
  five executed states: **materialize · welcome · float · guide · dissolve**.
- **Brain, layer 1 (built-in):** a scripted guide that answers from the product's own
  shipped knowledge and its verified live state — in #501, `answerSolnikQuery()`, wired
  as the provider module's `fallbackOfflineAnswer`.
- **Brain, layer 2 (connected):** the same Solnik surface, upgraded to a real AI model
  when the buyer plugs in a key (T-02). One surface, two modes, and the mode is always
  shown: #501 carries a mode badge + jewel (`#solnikModeBadge`, `#solnikAiJewel`) reading
  **OFFLINE ENGINE** when unconnected, the connected provider when live.
- **Verify:** open the product — Solnik's figure renders in the main view; the mode badge
  names the current mode truthfully; ask him a product question with no key and with a
  key and confirm the same surface answers both ways.

### T-02 · THE API-KEY PLUG (the Conduit)
Copied from #501's Resonance Conduit and the Provider Interface Contract:
- A connection panel **inside the product** (not a side page) with: provider select ·
  model select (populated from the chosen provider) · endpoint URL field where the
  provider needs one · **password-type key field** with show/hide and a **Purge Saved
  Key** control · a **Test** control that performs a REAL request · a status readout ·
  an **Activate** control · a **Disconnect** control that clears the live session and
  returns Solnik to offline mode.
- The provider module exposes exactly the contract signatures:
  `configure({provider, model, apiKey, baseUrl})` · `testConnection()` (never throws;
  returns `{ok, provider, model, latencyMs, error}`) · `chat(messages, opts)` (resolves
  `{text, usage, provider, model}`; throws typed errors `NOT_CONFIGURED` ·
  `PAID_MODEL_REFUSED` · `NETWORK_ERROR` · `HTTP_ERROR` · `BAD_RESPONSE`).
  Product UI and Solnik layers call ONLY this interface — no provider-specific code in
  the product.
- **Key handling (fail-closed):** the module keeps the key only in closure state set by
  `configure()` — never written to storage by the module, never logged, never in an error
  message, never a literal in any file. The HOST application may persist the customer's
  key in the customer's own browser localStorage (in #501 under the product-namespaced
  key `RESELLER_OS_HOST_AI_PREFS_V1`) and pass it to `configure()` at runtime — that is
  the customer's machine and the customer's choice, and the field's own label says so:
  "Your Sovereign API Key (Stored Only in Local Browser Storage)."
- The key and the customer's data leave the device **only** to the endpoint the buyer
  selected and connected himself. No other egress.
- **Verify:** grep the shipped source for key-shaped strings (`sk-or-`, `sk-`, `AIza`,
  `sk-proj`) and for logging of key variables — zero hits (Acceptance §5). Test with a
  dummy key: the request is attempted to the chosen endpoint only; errors surface in
  plain language; nothing is silently swallowed.

### T-03 · THE NO-KEY LIFE (offline is the default, and it is complete)
- **The product's core function never needs a key, an account, or a network.** In #501
  all 13 capabilities run 100% locally from `file://`, and the in-page suite
  `window.runResellerOSTests()` returns **33/33** with the network fully unavailable
  (Acceptance §3, founder Check 8: offline is complete, not degraded).
- **Offline Solnik still guides.** His built-in answers come from two sources only:
  (a) the product knowledge shipped inside the product, and (b) a **verified context
  snapshot** of the product's own live state (in #501,
  `SolnikLivingIntelligence.buildVerifiedContext()` — the active deal, solver results,
  rollups, ledger). His figures are the engine's own figures, quoted exactly.
- **Honest refusal:** asked something outside the shipped knowledge, offline Solnik says
  so in plain words (the living shell's form: "I can only answer topics that are defined
  in the product data") — he never invents an answer and never fakes a connection.
- **Verify:** block the network at the harness level, reload, run the product's own test
  suite (must be full marks), exercise every capability, ask Solnik one in-scope
  question (answer cites the product's real numbers) and one out-of-scope question
  (plain refusal).

### T-04 · ZERO-COST LOCK + DELIBERATE PAID FREEDOM
- A customer-controlled protection, ON by default in #501 (`chkStrictFreeOnly`, labelled
  "Zero-Cost Lock — Refuse Any Paid Model"): with the lock on, `chat()` with
  `opts.freeOnly` verifies the model is zero-priced **before sending**; if not, it throws
  `PAID_MODEL_REFUSED` and makes **no request**. No code path ever substitutes or falls
  back to a paid model (Acceptance §7, founder Check 9: refusal happens before anything
  leaves the machine — network log shows zero transmitted requests).
- The lock is protection, not restriction: the customer may deliberately turn it off and
  use a paid model with his own key, and the product must serve that choice fully
  (founder Check 9b: with the lock off, no `PAID_MODEL_REFUSED` may be thrown).
- **Verify:** both checks executed — lock on + paid model → refused, zero requests;
  lock off + paid model + dummy key → request attempted normally.

### T-05 · CONSENT SCOPES — the customer decides what Solnik may see
- Before any live context goes to a connected model, the customer grants it by scope.
  In #501 the Conduit carries per-scope checkboxes ("Permitted Solnik Context": active
  deal & solvers · realized P&L totals · item/sourcing/scenario rows), and only granted
  scopes enter the context snapshot.
- **Revocation is immediate and retroactive:** in the cinematic build, withdrawing a
  scope mid-flight permanently invalidates the pending response — zero text from the
  invalidated turn enters the conversation history, the UI, or the next outbound request,
  even if the scope is re-enabled before the response settles (executed Gates 23–24 of
  the intelligence suite, 24/24).
- **Transferable requirement:** scope-gated context + a revocation that takes effect the
  moment it is clicked and discards any in-flight answer built on the revoked scope.
- **Verify:** start a connected ask with a scope granted, revoke it mid-flight,
  re-enable it, let the response settle — the stale answer must never render or be
  transmitted onward.

### T-06 · THE LIVING PRESENTATION — the product presents itself
- **Inside the product:** the product appears enormous and centred inside its own
  modelled world. In #501 the software IS a golden horological monument: five assemblies
  (strata) the buyer can orbit, **separate by scroll/drag, and open by click or keys
  1–5**, each assembly placarded with what it computes ("Drag to orbit · Scroll to
  separate strata · Click a golden mechanism to work"), then reassembled. Separation is
  driven by the product's real structure — the assemblies are its actual capability
  groups, and opening one opens the real workspace.
- **The listing journey** (Grand Library, `STAGE_MAP` in the journey file) runs five
  stages: **I · Parchment** (the complete verified record, with an instant-reveal control)
  → **II · Cinema Film** → **III · Engine Proof** (a live interactive demonstration
  computing real figures from the embedded engine, not a recording of fake numbers) →
  **IV · Separation** (the instrument separates into its five assemblies with callouts;
  scroll-driven vernier + Assemblies I–V controls + an Assemble control) → **V ·
  Threshold** (the commercial close, T-08, and the door into the product itself —
  "I will accompany you inside").
- Solnik guides **per stage**: each stage carries its own Solnik speech and suggested
  questions (`STAGE_SOLNIK_COPY`), updating as the visitor moves.
- **Verify:** scroll/click through the presentation — the product is the centre of its
  world at all times; separation shows real parts with callouts naming real functions;
  reassembly restores the whole; Solnik's speech changes per stage and his stage
  questions are answerable from the product's data.

### T-07 · THE PRICE ON THE FACE
- The presentation carries a dedicated commercial-truth element stating the product's
  price and purchasing state **on its face**, as part of the show — in #501 the parchment
  and threshold stages state it in words ("Purchasing is currently CLOSED and commercial
  pricing is HELD pending founder release authorization. Zero subscription walls, hidden
  fees, or checkout prompts exist inside this listing or inside the software."), and the
  journey's own test asserts the state is present and truthful.
- #501's founder price ($99, set by the founder after certification) was not yet in the
  certified file — its footer still reads "PRICE HELD." **The current requirement is the
  completed form of the same element:** the product's actual price, revealed on its face
  in the presentation (the Golden Price Reveal), with its true state — CANDIDATE ·
  Purchasing CLOSED while the Merchant's Gate stands. No product arrives without its
  price; a stated price that is not the price of record fails.
- **Verify:** the price visible on the product's face equals the price in its manifest
  and its shelf card; the purchasing state shown is the true state.

### T-08 · TRUST AND COVENANT — the close
- The presentation closes on the covenant, in plain words, where the buyer can read it
  before any purchase: what the buyer owns, the licence, where his data lives, how his
  key is protected, and the purchasing state. #501's buyer licence (package
  `LICENSE.txt`): **buy once, perpetual, one business, no redistribution**, written in
  plain English. Its data covenant: records live in the browser's storage on the user's
  own machine; the product footer states it on the face: "100% Local Persistence · Zero
  Network Egress · Purchasing Closed."
- Solnik himself must be able to answer the covenant questions ("How are my API keys
  protected?" · "Where is my business data stored?" are two of #501's own threshold-stage
  prompts) from the shipped record.
- **Verify:** read the close — ownership, licence, data location, key protection, and
  purchasing state are all stated; ask Solnik the two questions above and confirm his
  answers match the shipped licence and the code's actual behaviour.

### T-09 · THE FILM — genuine footage of the actual product
- #501 carries real films of the real product: a 15 s description film
  (`FILM_501_DESCRIPTION_2026-11-28.mp4`, screened inside the journey) plus listing films
  (FULL 15 s · DESCRIPTION 15 s · GALLERY 15 s · PROMO 8 s · PROMO 4 s) — all footage of
  the actual instrument, listed in `PRODUCT_DATA_501.json` → `media.films`.
- #501's films predate the current law in duration and resolution (15 s, 720p).
  **The binding requirement now** (founder's walkthrough law + 4K law, 2026-12-01): one
  walkthrough film of exactly **42.000 s** at **3840×2160**, genuine footage of the
  product's actual scene, no readable text rendered inside any frame, no third-party or
  other-coin marks.
- **Verify:** ffprobe — 3840×2160, duration exactly 42.000 s; frames sampled at
  ~10 s / 21 s / 40 s are genuine different framings of the product's own scene.

### T-10 · EVIDENCE PLATES — the product, photographed
- #501's plate set is four photographs of the actual product from its own scene:
  **FRONT · SEPARATED · MACRO · ANGLE** (`LISTING_PLATE_501_…` in
  `PRODUCT_DATA_501.json` → `media.plates`) — the separated plate is the product in its
  separated state, proving T-06 is real.
- **Current requirement:** plates rendered from the product's actual scene at
  **3840×2160** (4K law), including one plate of the separated state and one carrying the
  price on the face.
- **Verify:** every plate measures exactly 3840×2160 and depicts this product's scene —
  not a mock-up, not another product's scene.

### T-11 · CHECKSUMS + END-OF-DELIVERY
- #501's buyer package carries `MANIFEST.sha256` inside the package, one hash per file,
  covering the app and every document (pattern verified in
  `specimen-501/package/ResellerBusinessOS-1.0/MANIFEST.sha256`). The baseline itself is
  sealed the same way (`baselines/…/SHA256SUMS.txt`; the certified #501's hash is how
  every later build proves the engine was untouched).
- **Current delivery form:** SHA256SUMS covering every file in the product ZIP, verified
  entry by entry at examination, and the delivery manifest closing with the
  **END-OF-DELIVERY** sentinel; the delivery message states the archive's own size and
  SHA-256 — of the file actually attached.
- **Verify:** recompute every sum (all OK, coverage complete); the sentinel is the last
  line; the stated archive hash equals the measured hash of the attached file.

### T-12 · THE DELIVERY GATE — output inside the ZIP, acceptance by execution
- #501's pattern: the product carries its own **executable test suites inside itself**
  and acceptance is the examiner's independent execution of them, never the builder's
  word (PCN-0054). The cinematic build's executed record: engine **33/33** · journey
  parity **10/10** · cinematic reconstruction audit **12/12** · intelligence suite
  **24/24** — 79/79 in-page assertions, run headless by the examiner.
- **Current delivery form:** the producer builds a delivery-gate checker, runs it
  against the final package, and the gate's printed output travels **as a file inside
  the ZIP** (not chat text only). A gate FAIL blocks the word "complete."
- **Verify:** run the shipped suite and the shipped gate unmodified — both reproduce
  their claimed results with exit 0; the gate output file is inside the ZIP and matches
  the run.

### The signature standard (founder, 2026-11-28 16:49 CT — binds every element above)
1. Cinematic beauty. 2. Genuine professional functionality. 3. Complete offline
independence. 4. Optional real AI intelligence. 5. Freedom of model selection.
6. Customer ownership and privacy. Plus graceful degradation: when Solnik cannot reach a
provider, he returns to offline guidance without interrupting the customer's work
(founder Check 12 — the failure is surfaced transparently, the application never blocks
or loses state, and Solnik continues guiding from the verified engine state).

### Layer separation (how #501 is built — the architecture every product keeps)
Four layers, separately replaceable, in both #501 builds:
1. **Engine core** — the product's own verified function, embedded **unchanged**
   (the cinematic build's assembler verifies the certified engine's SHA-256 before and
   after the build; any drift halts it).
2. **Intelligence bridge / provider layer** — the socket the intelligence plugs into
   (`Provadia501Intelligence` bridge; the contract module of T-02). The engine knows
   nothing about providers.
3. **Solnik layer** — figure + guide + conversation surface, decoupled
   (`ProvadiaSolnikAvatar` reports `decoupled: true`), consuming the engine only
   through the verified-context snapshot and the provider interface.
4. **Presentation layer** — the living shell / journey (awakening, instrument, stages),
   which never alters engine behaviour; #501's shell even carries a Professional Mode
   that discards the shell and shows the plain engine, proving the separation.
In product-facing text this architecture is described, never named by its internal
codenames.

---

## PART 2 — SOLNIK INSIDE: THE INTEGRATION SHAPE A PRODUCER MUST BUILD

### Where he appears
- A **dedicated, always-present guide surface inside the product's main view** — in
  #501 the right-hand alcove beside the instrument, visible without opening a menu.
  It contains, in order: his **figure** (canvas-rendered canonical MCR-0150 form,
  captioned with his name and form id) · a **context tag** naming what he is currently
  watching (in #501: "Monument Watch", changing with the buyer's place in the product) ·
  the **mode strip** (jewel + badge: OFFLINE ENGINE, or the connected provider) with the
  Conduit button · his **speech area** · a **step-by-step walkthrough box**
  (Prev / Next Step / Done) · the **conversation thread** · a **quick-prompt list** of
  suggested questions · a **free-text query bar** ("Ask Solnik about this tool…").
- In the listing journey he stands beside every stage (T-06), with stage-specific speech
  and prompts, and at the Threshold he offers to accompany the visitor inside.

### What he does
1. **Greets** on open, in character, with guidance tied to the product's real parts —
   #501's first words name the five assemblies and the keys that open them.
2. **Guides** — runs step-by-step walkthroughs of the product's real mechanisms
   (the walkthrough box), and reacts to real events in the product (in the living shell,
   the instrument pulses on the engine's actual `calcDone` event — never on a timer).
3. **Explains** — answers from the shipped product knowledge: what each part does, how
   the product's rules work, the covenant answers of T-08.
4. **Answers from the product's own live state** — through the verified-context
   snapshot, he reads the buyer's actual figures (in #501: the active deal, solver
   results, rollups, ledger) and answers with those exact figures. Connected or offline,
   **an invented or drifting number fails the product** (founder Check 11: his answer's
   figures must match the engine's verified outputs exactly).
5. **Acts when asked** — where the product gives him hands, he uses them: in #501,
   "save this flip" makes him save the scenario; "run the 33/33" makes him execute the
   suite and report the real result.

### The key-plug mechanics (copy #501's proven pattern exactly)
1. Ship the provider module implementing the contract signatures of T-02 verbatim
   (`configure` / `testConnection` / `chat`, the typed error set, the result shapes).
   Zero-dependency vanilla JS; the product and Solnik call only this interface.
2. Ship the Conduit panel of T-02 with #501's eight-provider roster shape (OpenRouter ·
   Ollama Local · Ollama Cloud · Google Gemini API · DeepSeek · OpenAI · Grok · generic
   OpenAI-compatible with custom base URL). Ollama Local is the no-key option.
3. Key flow: buyer types key into the password field → host passes it to `configure()`
   at runtime → module holds it in closure only → host MAY persist it in the customer's
   localStorage under a product-namespaced prefs key, behind a labelled "keep my key"
   choice, with a working Purge control → key is transmitted only to the buyer's chosen
   endpoint.
4. Test before activation: `testConnection()` performs the cheapest real check the
   provider supports and reports the real result (ok / latency / plain-language error).
   A failed test never activates silently.
5. Free-model protection: default the OpenRouter model list to the verified zero-priced
   catalogue; `freeOnly` lock ON by default; `PAID_MODEL_REFUSED` thrown **before** any
   request; no paid fallback anywhere; deliberate paid use (lock off, buyer's key)
   served fully.
6. Disconnect: clears the live session, Solnik's badge returns to OFFLINE ENGINE, and
   offline guidance continues without interrupting the buyer's work (Check 12).
7. Consent scopes (T-05) gate every byte of live context; revocation invalidates
   in-flight answers.

### Honest limits (state them in the product; never dress them up)
- **No key is ever required** to use the product's core function. The key buys a smarter
  Solnik, never the product itself.
- **Offline Solnik is a scripted guide, not a hidden AI.** He answers only from shipped
  knowledge + verified live state, refuses outside that scope in plain words, and his
  mode badge says OFFLINE ENGINE. A simulated or hardcoded "AI" reply presented as a
  live model answer is a failed product (Acceptance §6: the connected test passes only
  on a genuine API round-trip with response metadata).
- **#501 talks to no house server.** Its intelligence endpoint is whichever provider the
  buyer chose; Solnik's hosted brain (the website/Library guide) is a different surface
  and is **not** #501's mechanism. The transferable requirement for every product is the
  one #501 proves: *the standard provider interface + the buyer's own key + the built-in
  offline engine* — a product must never require a house endpoint to function.
- Free endpoints are rate-limited; a rate-limit is an error state to display, never a
  reason to fall back to a paid model or to fake an answer.

---

## PART 3 — RECONSTRUCTION CHECKLIST (for a producer chat holding an existing product ZIP)

Execute in order. The product's own function is not yours to redesign — you are bringing
it onto the template.

### Leave untouched (verify before and after)
- [ ] Hash the incoming ZIP on receipt; work only on a copy. The original stays as-is.
- [ ] The product's engine/core files, its figures (meshes/verts/tris/counts), its data,
      and its verification suite: run the shipped suite **before** you change anything
      and record the result; run it again after — results must be identical.
- [ ] The product's name, price of record, and CANDIDATE · Purchasing CLOSED state.

### Add — Solnik inside (T-01, Part 2)
- [ ] The guide surface in the main view: figure (canonical MCR-0150 form), caption,
      context tag, mode jewel + badge, speech area, walkthrough box, thread, quick
      prompts, query bar.
- [ ] The offline guide: product knowledge assembled **from the product's own shipped
      record** (its manifest, its documented capabilities, its covenant) + a
      verified-context snapshot function reading the product's own live counters/state.
      Out-of-scope questions get the plain refusal.
- [ ] Greeting + at least one step-by-step walkthrough of a real mechanism, driven by
      real product events where the product emits them.
- **Acceptance proof:** network blocked — Solnik greets, guides, answers one in-scope
  question citing the product's real figures exactly, refuses one out-of-scope question;
  badge reads OFFLINE ENGINE throughout.

### Add — the Conduit (T-02, T-04, T-05)
- [ ] The provider module implementing the contract signatures and typed errors verbatim.
- [ ] The Conduit panel: provider/model/URL selects, password key field with show +
      purge, Test, Activate, Disconnect, status readout, Zero-Cost Lock (default ON),
      keep-my-key choice (default as #501: offered, labelled, purgeable), consent-scope
      checkboxes for every class of live data the product holds.
- [ ] Wire Solnik's connected mode through `chat()` only; wire the consent scopes into
      the context snapshot; wire revocation to discard in-flight answers.
- **Acceptance proof:** grep for embedded keys and key logging = zero · dummy-key test
  reaches only the chosen endpoint · lock ON + paid model → `PAID_MODEL_REFUSED` with
  zero transmitted requests · lock OFF + paid model → request attempted · mid-flight
  revocation → the stale answer never renders · Disconnect → badge returns to OFFLINE
  ENGINE and the product keeps working.

### Add — presentation completions (T-06, T-07, T-08)
- [ ] Separation with callouts: if the product's presentation does not already separate
      into its real parts with callouts and reassemble, add it on the product's real
      structure (wave products: verify the shipped separation does this — most do;
      verify, do not rebuild).
- [ ] Price on the face: the product's price of record revealed on its face in the
      presentation, matching manifest and shelf card, with its true purchasing state.
- [ ] Trust-and-covenant close: ownership, licence, data location, key protection,
      purchasing state — in plain words, inside the presentation; add the covenant
      questions to Solnik's knowledge and quick prompts.
- **Acceptance proof:** examiner's own render — product centred in its world, separation
  and reassembly work, price visible and correct, covenant readable; Solnik answers both
  covenant questions correctly.

### Add — media completions (T-09, T-10)
- [ ] Walkthrough film: exactly 42.000 s at 3840×2160, genuine footage of the product's
      actual scene **with Solnik inside it guiding**, no readable text in any frame.
- [ ] Plates at 3840×2160 from the actual scene, including the separated state and the
      price-on-face plate.
- **Acceptance proof:** ffprobe values exact; sampled frames are genuine different
  framings of this product's scene.

### Re-close the package (T-11, T-12)
- [ ] Regenerate SHA256SUMS over **every** file in the final ZIP (the new files
      included); verify all entries after zipping.
- [ ] Delivery manifest closes with END-OF-DELIVERY.
- [ ] Run the product's shipped suite (identical result to the pre-reconstruction run)
      and your delivery gate against the final ZIP; save the gate output **as a file
      inside the ZIP**; if any gate item FAILS, the delivery message says so in plain
      words and names what is missing — the word "complete" is blocked.
- [ ] Delivery message states only: product number, name, price, checksum count, the
      archive's measured size and SHA-256 of the file attached, the gate output, and
      END-OF-DELIVERY.
- **Acceptance proof:** the captain's examination — sums verify, suite and gate
  reproduce, Solnik's offline and (where a key is available) connected checks pass,
  render confirms the presentation — before the reconstructed version replaces anything
  on the shelf.

### Never do (any one of these fails the reconstruction)
- Never change the product's figures, rename its files, or "improve" its engine.
- Never embed a key, log a key, or send the key or the buyer's data anywhere but the
  buyer-chosen endpoint.
- Never fake an AI answer, a film frame, a plate, a figure, or a gate result.
- Never let a reconstruction make the product require a network, an account, or a key.
