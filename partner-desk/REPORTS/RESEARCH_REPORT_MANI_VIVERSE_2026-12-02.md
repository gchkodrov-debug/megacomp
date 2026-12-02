# MANI Engine vs HTC VIVERSE — Platform Investigation for an AI-Built Virtual Civilization (26 Worlds)

Research date: 2026-12-02. Method: primary sources (official sites, docs, pricing, terms) read directly, plus credible hands-on/third-party coverage where it exists. Every fact below is tagged **[live]** (read in the live browser) or **[index]** (read via the web index/search fetch) and cited to its source. Marketing claims are labelled as such. Where a fact could not be verified from an accessible source, it is listed under "Could not verify" rather than guessed.

---

## Summary — bottom line

**On the priority question — can AI agents actually do the construction? — the two platforms are opposites in verifiability, and the documented evidence favours VIVERSE (via PlayCanvas), not MANI.**

- **MANI Engine** advertises MCP integration with ChatGPT, Claude Code and Codex, and its billing page confirms an MCP pairing panel exists inside the editor and is included on every plan including Free. But **no public documentation of the MCP server exists**: no tool list, no server URL/config, no statement of what operations an agent can perform. Everything about agent capability sits behind a sign-in wall (the editor and tutorial redirect to /login). What MANI *does* document publicly is: text/image→world generation, a visual editor, physics/animation/media, publishing by browser link, cheap subscriptions ($0–$49.99/mo), and — critically — terms that let the company **train its own AI models on your content and interactions by default** (opt-out exists in the editor's privacy settings), with **no self-hosting right and no guarantee that exported worlds keep working after cancellation**.
- **HTC VIVERSE** has no MCP world-builder of its own, but its main creation path runs on **PlayCanvas**, which ships an **official, publicly documented Editor MCP Server** with 100+ enumerated tools that create/modify entities, components, scripts, assets and scenes, bake lightmaps, build and download projects — with a screenshot/launch verification loop. VIVERSE itself adds a real **CLI** (`@viverse/cli`, with CI/CD-friendly env-var auth) that creates apps and publishes build folders, plus JS and Unity SDKs. Worlds are standard web builds (a .zip with index.html), so they can be **downloaded, self-hosted and embedded by iframe** — genuine exit independence. The Creator Platform Agreement states the platform **will not use your products to train AI** (corroborated by HTC's own news posts), creators keep ownership, publishing appears free, and money flows the other way (Partner Program viewership pay; 20% platform fee only on closed-beta sales channels).
- **The trade-off:** MANI is the only one of the two with native *generative* world-building (describe a world, get a world) and in-platform AI characters/video — if its MCP works as advertised, an agent could drive generation end-to-end, but that is currently an **unverifiable marketing claim**, and every AI action burns credits whose per-task prices are **nowhere published**. VIVERSE/PlayCanvas gives an agent *deterministic, scriptable, inspectable* construction control today, but the agent must assemble worlds from assets/code like a game developer — there is no "describe the library and it appears" button, and the final publish-to-VIVERSE step still passes through a human review queue.
- **For a 26-world civilization:** MANI's per-world economics and scale limits are unknowable from public sources (no world-size limit, no per-generation credit cost published; an internal contradiction over whether Free allows 2 or unlimited projects). VIVERSE imposes documented performance budgets (≥24 FPS on a Galaxy A16-class device to be indexed; <800 MB memory recommended) that will constrain a "grand magical library" far more than any world-count limit — but multi-scene projects with programmatic scene switching are a documented mechanism for linking spaces, and nothing found caps the number of published worlds.

---

## Findings — MANI Engine

### M1. MCP / AI-agent integration (priority question)

**What is publicly documented:**

- The homepage has an MCP section: "Bring your preferred AI assistant into your 3D workflow with MCP. Keep the result in a world you can see and edit," naming **ChatGPT, Claude Code, Codex**. **[live]** https://maniengine.com/
- Clicking "Explore the workflow" opens only a dialog: "Use MCP with your preferred AI assistant to shape a world in MANI Engine. Copy a starting prompt and continue in the editor," plus one example prompt. **No tool list, server URL, configuration, or capability description is shown.** **[live]** https://maniengine.com/
- The billing page FAQ is the most concrete public statement: "Yes. Open the MCP panel in MANI Engine and follow its pairing instructions to connect a supported local AI tool. Usage and subscription charges from your chosen local AI provider are managed with that provider." **[live]** https://maniengine.com/billing
- MCP is framed as connecting a **local** AI tool to the editor, and "MCP local AI connection" is listed as included on **all plans, including Free**. **[live]** https://maniengine.com/billing

**What could NOT be verified (the core of the question):**

- **The tools/operations the MCP server exposes are not documented anywhere accessible.** Targeted searches found no MCP documentation page, no tool enumeration (create scenes? add/move/edit objects? import? animate? inspect state? export?), and no independent hands-on coverage of the MCP integration. The editor (https://maniengine.com/dashboard) and tutorial (https://maniengine.com/tutorial) redirect to a login page; this investigation does not create accounts, so the in-editor MCP panel could not be inspected. **[live]** https://maniengine.com/tutorial
- Consequently it is **impossible to confirm from public sources whether MANI's MCP is real editor control or conversational assistance layered over the editor's own AI generation**. The marketing line "shape a world… and continue in the editor" is consistent with both.
- **Setup/auth:** only "open the MCP panel and follow its pairing instructions" is stated; no public detail on tokens, pairing codes, or which client versions are supported. **[live]** https://maniengine.com/billing
- **Tier requirements:** none beyond a MANI account — MCP is on the Free plan. **[live]** https://maniengine.com/billing
- **Limits and multi-agent concurrency:** nothing published. Whether multiple agents can work concurrently, or on separate projects/worlds, is **undocumented and unverifiable** from public sources.

### M2. Construction capabilities

Documented on the homepage/billing (marketing copy, partially corroborated by showcase worlds):

- **Image-to-world:** Yes as an input mode — the hero has a "Describe your world" prompt box plus an "Add a reference image" button; the tagline is "Turn text and images into interactive 3D worlds." Whether a reference image steers layout/architecture or merely style is not specified. **[live]** https://maniengine.com/
- **Showcase evidence of range:** 11 published showcase worlds include King's College Chapel ("Walk through the chapel"; demo model described as "3,490 original parts" with explode/reassemble and a studio-lighting toggle), an art gallery, a market, a physics playground ("4D World Game"), an FFT-ocean demo, a team battle arena "with AI opponents" (AIShoot), a character-led garden (Starlight Garden · AJ, with a named character and "living flowers"), a music runner, and an AR human-body experience. These demonstrate walkable spaces, physics, AI opponents and a companion-like character *exist in shipped examples*, but they are curated vendor demos, not documentation of general user capability. **[live]** https://maniengine.com/
- **Editing model:** "select objects, change atmosphere, add interaction, move between AI and hands-on editing"; billing lists "Visual 3D editing" and "Physics animation & media" on all plans. **[live]** https://maniengine.com/ , https://maniengine.com/billing
- **Video/cinematics:** in-platform video generation exists — Free is limited to "Seedance 2.0 Mini up to 5 sec," paid plans unlock all listed video models. **[live]** https://maniengine.com/billing

**Not documented anywhere found:** importing existing 3D assets and **which formats** (glTF/GLB, FBX, OBJ, splats/SPZ/PLY — none confirmed); importing original architectural images as more than a "reference image"; multiple floors/staircases as a supported construction pattern; lighting/material/reflection controls beyond a "studio lighting" demo toggle; animated mechanisms; collision specifics; character creation (vs. the one showcase character); a general NPC/companion system; interactive product/commerce objects; **linking separate worlds together**; first-person controls as a documented feature (walkability is implied by "step inside"/"walk through" showcase copy only).

### M3. Publishing & export

- Publishing = "Publish a browser experience and share its link." The homepage FAQ explicitly hedges on export: "Available export options depend on your project and workflow." **[live]** https://maniengine.com/
- Billing lists "Publish and export" as included on all plans, but **no export format is named anywhere** (no GLB, no HTML package spec, no engine project export). **[live]** https://maniengine.com/billing
- A published world URL observed in the wild — https://maniengine.com/Engine/UserData/yx417%40cam.ac.uk/ECHO_Between_Two_Worlds_20261120_061734.html — shows worlds served as .html files under /Engine/UserData/<user's email>/, i.e. hosted web output on MANI's own infrastructure (and a privacy wart: the account email is in the public URL). **[index]** (URL from search results)
- **Self-hosting/independent hosting: not offered or mentioned in any source found; the Terms grant no self-hosting right.** Embedding: not documented. Devices/performance: "browser experience" is the only documented target; no mobile/VR support statement and no performance requirements found.

### M4. Ownership & money

**Plans and prices** **[live]** https://maniengine.com/billing :

| Plan | Monthly | Annual (per-mo equiv. / total) | Credits |
|---|---|---|---|
| Free | $0 | — | 300 credits **one-time** at sign-up |
| Explorer | $4.99 | $3.24 / $38.92/yr | 500/mo |
| Pro | $9.99 | $6.49 / $77.92/yr | 1,300/mo |
| Plus | $19.99 | $12.99 / $155.92/yr | 3,000/mo |
| Max | $49.99 | $32.49 / $389.92/yr | 7,500/mo |
| Enterprise | custom | custom | custom |

- All plans including Free list: visual 3D editing, physics/animation/media, publish & export, MCP local AI connection, **commercial use included**. Paid plans unlock all AI models; Free is restricted to listed models (printed as DeepSeek, Grok 4.7, Gemini 4 Argon, GPT-6.1 Sol — names as printed on the page; these model names could not be independently verified) and 5-second entry-tier video.
- **Top-up credits never expire:** $5 = 500, $10 = 1,200, $20 = 2,500, $50 = 6,000 credits. Payments via Stripe (card + Alipay). Plans can stack; credits add. Cancellation via the Stripe portal; access continues to the end of the paid period. **[live]** https://maniengine.com/billing
- **Credit cost per construction task: NOT published.** The only statement is "Credits pay for AI generation and editing. Amount depends on tool, model and settings." There is no per-world-generation, per-render, or per-edit price list anywhere found — so the cost of generating 26 worlds **cannot be estimated** from public information. **[live]** https://maniengine.com/billing
- **Projects contradiction:** plan cards and FAQ text say Free includes "Unlimited projects" / "All plans include unlimited projects," but the comparison table's Projects row says Free = **2**, paid = Unlimited. One of these is wrong; treat Free as 2 projects until clarified. **[live]** https://maniengine.com/billing
- **World size, storage, bandwidth limits: not published anywhere found.**
- **Ownership (Terms, last updated 3 July 2026):** "You retain ownership of the worlds, scenes, and assets you create"; MANI takes a licence to host/store/render/display, and to display to others if you publish/share. **[index]** https://maniengine.com/terms
- **AI training — the critical clause:** the same Terms grant MANI "a licence to use Your Content and your interactions with the Service (including prompts, editing actions, and generated results) **to train and improve our own AI/ML models and features**." It **can be turned off** in the editor's privacy setting, and training records can be deleted via "delete my data." The Privacy Policy confirms the pipeline in detail: prompts, AI-produced scene code, edits made shortly afterwards and errors are used for test sets, model comparison and training/fine-tuning MANI's own models (anonymised; not sold); opt-out is Account settings → "Use my data to improve Manifest AI" and stops inclusion in *new* datasets; organisations can request exclusion by email. **Default is opt-IN via the Terms licence.** **[index]** https://maniengine.com/terms , https://maniengine.com/privacy
- **Cancellation consequences:** the Terms describe the service as provided "as is," allow MANI to modify/suspend/discontinue features at any time, and contain **no post-cancellation export or retention guarantee and no statement that exported copies keep functioning**. Payments/used credits are non-refundable except as required by law; purchased credits do not expire *while the account is active*. **[index]** https://maniengine.com/terms
- Privacy posture worth noting for a founder: the Privacy Policy discloses recording of in-product activity logs — clicks, mouse movement, keystrokes, text in inputs and AI prompts, project code, object edits, pastes, errors/console data — retained up to 60 days (audit/credit/AI-request summaries up to 365 days). Passwords are stated never to be recorded and keys redacted. **[index]** https://maniengine.com/privacy

### M5. Maturity

- **Company:** MANI Engine is built by **MANIFEST** (legal operator per the Privacy Policy: **MANIFEST XR Limited**); the team "comes from the University of Cambridge" (AI, spatial design). No founding date, funding, or headcount is stated on the site. **[live]** https://maniengine.com/our-story ; **[index]** https://maniengine.com/privacy
- **Terms maturity red flag:** the Terms of Service describe themselves as "a plain-language starting template… not legal advice; for a production launch we recommend having it reviewed by a qualified lawyer" — unusually provisional for a platform soliciting commercial building. The Terms also contradict the billing page (Terms §2 says free accounts receive a *monthly* credit allowance; billing says Free is a one-time 300 credits). **[index]** https://maniengine.com/terms
- The homepage partner-logo wall (OpenAI, Meta, Alibaba Cloud, Cambridge, CMU, Zhejiang, Tsinghua, etc.) is labelled only "Partners & ecosystem… collaborations, joint projects, industry events and communities" — **not** customer or integration claims; do not read it as validation of the MCP integrations. **[live]** https://maniengine.com/
- **Community:** a community page exists (https://maniengine.com/community) showing a feed, but no member/world counts were visible. Third-party corroboration found: a Cambridge EduX Hackathon 2026 workshop listing describes MANIFEST/MANI Engine as AI text/image→editable interactive 3D worlds for education. **[index]**
- **Independent coverage:** searches found **no independent hands-on reviews, no user complaints corpus, no Discord/community size figures**. Absence of complaints here reflects absence of coverage, not demonstrated satisfaction. The platform reads as early-stage: functional marketing site, working showcase worlds, sign-in-gated product, template-grade legal documents.

---

## Findings — HTC VIVERSE

### V1. Developer / automation surface (priority question)

VIVERSE offers three creation paths — Standalone App Publishing (any WebGL/HTML5 stack), the PlayCanvas Toolkit, and Create from Templates — documented at https://docs.viverse.com/ (full docs index: https://docs.viverse.com/llms.txt). **[index]**

**CLI (real automation):** https://docs.viverse.com/standalone-app-publishing/publishing-to-viverse-with-the-cli.md **[index]**
- npm package `@viverse/cli` (`npm install -g @viverse/cli`, Node.js ≥ 22.15.0).
- Commands: `viverse-cli auth login` (also `-e <email> -p <password>`; env vars `$VVS_EMAIL`/`$VVS_PASSWORD` are **explicitly recommended for CI/CD**), `auth status`, `auth logout`, `app create [--name <name>]`, `app list` (ID/STATE/TITLE/URL), `app publish <path> --app-id <id>` — where the path must be the **build output** folder, not source.
- Limit: after CLI upload the creator must still visit Creator Studio to complete review/publishing; content goes through an approval/submit-for-review step (moderation usually <48h per the How to Publish doc). So publishing is scriptable up to the review gate, not fully hands-off.

**SDKs:** https://docs.viverse.com/developer-tools/readme.md **[index]**
- **JavaScript SDK v1.3.3 (2025-11-20)** — one SDK for PlayCanvas/three.js/web: Login & Authentication [Beta], Avatar [Beta], Leaderboard [Beta], Matchmaking & Networking [Beta], Storage (cloud save).
- **Unity SDK v1.2 (C#)** — AuthManager, CloudSaveClient, LeaderboardClient, matchmaking, multiplayer, Lambda, achievements, avatars. Plus Ad SDKs (JS + Unity).
- Caveat: "VIVERSE SDKs cannot be used with projects published via the PlayCanvas Create SDK extension, which do not have App IDs."
- SDKs/developer tools are documented as usable in experiences hosted **on and off** VIVERSE.

**External servers/databases/APIs:** allowed but gated — developers may "include their own servers/databases/external APIs," but own game servers/analytics require **manual whitelisting approval** by emailing named HTC staff (or via Discord). Inside PlayCanvas projects, arbitrary WebRequests (HTTP and WebSockets) are documented. **[index]** https://docs.viverse.com/ ; https://docs.viverse.com/playcanvas-toolkit/building-with-the-playcanvas-toolkit-legacy-v3/custom-code.md

**PlayCanvas integration depth:** full. PlayCanvas is an open-source engine with a complete in-browser Editor (scene assembly from imported assets, real-time + baked lighting, custom scripts, animation graphs). The VIVERSE Toolkit = a Chrome **Extension** (installed via Developer Mode → Load Unpacked; adds project init, Local Player, Quests, Post Effects, Publish to VIVERSE) + a **Framework** injected into the project's `.viverse` folder (avatars, player locomotion, networking, Triggers/Actions no-code blocks). Same email required for PlayCanvas and VIVERSE accounts. Publish: PlayCanvas "Publish and Download" → "Publish to VIVERSE," finishing in studio.viverse.com; or download build.zip and upload it in Studio. **[index]** https://docs.viverse.com/playcanvas-toolkit/toolkit-setup.md
- Custom code: "nearly any of the custom scripting interfaces provided by PlayCanvas," including WebRequests, GLSL shaders, and third-party libraries; VIVERSE Create SDK APIs (Camera, Player, Network, Environment, XR) via `@viverse/create-sdk.mjs`; e.g. `changeAvatar()` swaps the local player's avatar to any .vrm asset at runtime. **[index]** https://docs.viverse.com/playcanvas-toolkit/building-with-the-playcanvas-toolkit-legacy-v3/custom-code.md

**Can an external AI agent create/modify/publish actual world content? — Yes, via PlayCanvas, and this is the best-documented agent-construction path on either platform:**
- **PlayCanvas Editor MCP Server** (official, `@playcanvas/editor-mcp-server`): "connects AI assistants to an open PlayCanvas Editor session. It can modify project data and verify the result through the viewport or a running application." Setup: Node.js ≥22.18; `claude mcp add playcanvas -- npx -y @playcanvas/editor-mcp-server` (Claude Code) or `codex mcp add playcanvas -- …` (Codex); JSON config for Cursor/Claude Desktop. Connect from an open Editor project via the MCP button (port 52000); it uses the user's existing PlayCanvas login session (no separate API key). **[index]** https://developer.playcanvas.com/user-manual/editor/mcp-server.md
- **Enumerated capability** (official docs + the server's tool listing): create/modify/delete **entities** with nested hierarchies; add **components** (camera, light, render, collision, rigidbody, element, screen, script, sound…); write and attach **scripts**; create/upload/download **assets**; create/duplicate/load/delete **scenes**; set material properties; bake lightmaps; manage animation state graphs; create checkpoints/branches and merge; **create builds** (returns a playable URL) and **download builds** (static or NPM) to a local path; project-level tools (`list_projects`, `create_project`, `open_project`…) also work from the dashboard. The verification loop — capture editor viewport, launch the running app, capture runtime screenshots, read runtime logs, query entity state, inject keyboard/mouse/touch input — means an agent can *see and test* what it built. 100+ tools are listed. **[index]** https://developer.playcanvas.com/user-manual/editor/mcp-server.md ; https://glama.ai/mcp/servers/playcanvas/editor-mcp-server (tool listing mirror)
- **Limits:** only **one Editor instance can connect at a time** — one agent per open editor session; concurrent multi-agent work would need separate accounts/projects/sessions. MCP edits apply directly to the project (checkpoints recommended; the server can perform destructive operations). PlayCanvas plan limits apply (private projects need a paid plan).
- **REST API** (beta, bearer token) also exists for projects/assets/apps/jobs/checkpoints — e.g. POST https://playcanvas.com/api/assets creates script/html/css/text/shader/json assets — plus an Editor API and a VS Code extension, and a code-first path (`npm create playcanvas@latest` scaffolds Vite+TypeScript projects an agent can build and deploy without the Editor at all). **[index]** https://developer.playcanvas.com/user-manual/api/
- **The seam to understand:** the MCP controls the *PlayCanvas project*. Getting that project *into VIVERSE* still goes through the Toolkit extension's Publish flow in the Editor, or a downloaded build uploaded via Studio/CLI, then HTC's review. VIVERSE's own docs advertise **no MCP world-building server** (the MCP endpoint on docs.viverse.com is a GitBook server for *reading the documentation* only). Agent construction on VIVERSE is therefore real but **indirect**: agent → PlayCanvas (full control) → build → CLI/Studio → VIVERSE review.

### V2. Construction

- **Scene tools:** full PlayCanvas Editor (see V1) plus the Toolkit's no-code building blocks — **Triggers, Actions, Conditions, Picking, Sitting, Quests, Post Effects, Video Playback, Custom Scripts** (v4); legacy v3 docs add entity physics forces, collision enable/disable, avatar teleport/checkpoints, animation & sound control, pick-and-throw interactions, networked entities, seats, GPU mesh instancing, media playback, Polygon Streaming. **[index]** https://docs.viverse.com/playcanvas-toolkit/building-with-playcanvas-toolkit.md
- **Importing assets:** PlayCanvas Editor imports **GLB** (recommended; full import), **FBX, OBJ, COLLADA (.dae), 3DS** (converted to GLB on import; OBJ has no animations); GLB can also carry **Gaussian splat** data (KHR_gaussian_splatting); PlayCanvas's SuperSplat ecosystem handles .ply splats, and HTC's own Scene Lab produces .ply splats from video "for use with VIVERSE and beyond." VIVERSE's template/Edit Mode accepts uploads of **JPG, PNG, GIF, PDF, MP4, MP3, GLB/glTF, VRM**; marketplace assets are GLB/glTF 2.0. **[index]** https://developer.playcanvas.com/user-manual/assets/supported-formats/ ; https://docs.viverse.com/publishing-from-templates/supported-media-and-settings.md
- **AI asset generation (HTC's own):** **Object AI** — text/image/multi-image → 3D model, output **GLB**, user owns the model, commercial use allowed; generation spends credits that **cannot be purchased**, only earned by exploring worlds/missions/events (a deliberate anti-paywall mechanic that also means generation throughput is activity-gated). **Scene Lab / Scene AI** — video → Gaussian splat (.ply). **[index]** HTC news posts via news.viverse.com
- **Walkability/multi-floor:** first- and third-person player locomotion is core Toolkit framework functionality (Local Player, smooth/teleport locomotion, flying mode, POV switching via code); multi-floor buildings are ordinary scene geometry with collision — nothing platform-specific prevents them, and nothing platform-specific generates them for you. **[index]** https://docs.viverse.com/playcanvas-toolkit/playcanvas-toolkit-changelog
- **Lighting/materials/animation/physics:** PlayCanvas provides real-time + baked lighting (lightmap baking is even an MCP tool), PBR materials, animation state graphs, and Ammo.js rigid-body physics/collision (imported for local testing and used by collidable objects). **[index]** https://docs.viverse.com/playcanvas-toolkit/toolkit-setup.md
- **Avatars/NPCs:** player avatars are first-class (VRM; Avatar Creator at avatar.viverse.com; runtime avatar swapping; VIVERSE sponsors the open-source pmndrs/viverse avatar system). **No first-party NPC/companion system was found in the docs** — NPCs must be hand-built as animated models driven by scripts, or networked bots via your own (whitelisted) server.
- **Linking worlds:** within a project, **multi-scene publishing + `IWorldNavigationService`** (added v3.57.1, 8/15/2025) allows programmatic scene switching — the documented mechanism for a multi-space world. Cross-*world* portals between separately published apps were not documented in the sources read; treat inter-world travel as "link/embed/URL-level" unless confirmed. **[index]** https://docs.viverse.com/playcanvas-toolkit/playcanvas-toolkit-changelog
- **Multiplayer/social:** networking is built into the Toolkit framework and both SDKs (matchmaking, multiplayer, networked entities); a World's max occupancy depends on World size (support docs). **[index]** https://support.viverse.com/
- **Video/cinematics:** Studio accepts **New Video** content (up to 30 GB, 120 min, 4096×2304, many formats, transcoded 2160p→240p) and worlds support video playback; there is no in-platform cinematic *editor* — video is produced externally and published/played. **[index]** https://docs.viverse.com/how-to-publish.md

### V3. Publishing & export

- **Publishing:** upload a .zip with index.html at the top level (Studio or CLI), or publish from PlayCanvas/Unity WebGL/Godot/Three.js/Babylon/A-Frame/Wonderland/Open Brush builds; then complete metadata/review in Creator Studio; content requires approval. **[index]** https://docs.viverse.com/standalone-app-publishing/intro-to-standalone-app-publishing.md ; https://docs.viverse.com/how-to-publish.md
- **Export & self-hosting — the decisive difference from MANI:** a VIVERSE "app" *is* a standard web build. PlayCanvas builds can be **downloaded** (the MCP even has a download_build tool producing a static/NPM build on your disk), PlayCanvas lists "Download Apps for Self-hosting" on **all** plan tiers including Free, and VIVERSE developer tools are documented as usable in experiences hosted **off** VIVERSE. Nothing about the artifact format locks you to HTC's servers. **[index]** https://playcanvas.com/plans ; https://docs.viverse.com/standalone-app-publishing/intro-to-standalone-app-publishing.md
- **Embedding:** Share → Embed produces an **iframe** element usable on any webpage (some embeds need manual approval by email). Content is also shareable as a plain browser URL. **[index]** https://docs.viverse.com/sharing-content.md
- **Devices:** PC, mobile, tablets and VR — explicitly including non-HTC headsets: the review requirements use a **Meta Quest 3** as the XR reference device. **[index]** https://create.viverse.com/ ; https://docs.viverse.com/optimization/optimization-recommendations-and-requirements.md
- **Performance on ordinary hardware (documented, enforced):** targets of >60 FPS on mobile/desktop (XR >72), memory <800 MB recommended (tabs crash risk above ~1,600 MB, especially iOS), time-to-interactive <1.5s, time-to-first-display <10s, median device ≈ iPhone 12 / Galaxy S20. **Review gates:** to be *Indexed*, ≥24 FPS desktop/mobile and ≥60 FPS XR with TTFD ≤30s measured on a minimum-spec device (e.g. Samsung Galaxy A16); *Curated* requires ≥45 FPS / ≥72 FPS XR / TTFD ≤15s. A heavy "grand library" must be engineered to these budgets or it will not surface in discovery. **[index]** https://docs.viverse.com/optimization/optimization-recommendations-and-requirements.md
- **Polygon Streaming** (HTC's high-poly streaming tech) relaxes the geometry budget — it streams only the needed density of very large scenes ("upload a scene with 20 million polygons… it will only stream what is necessary," GamesBeat) — but it is a **separately priced product**: Free tier = 1 project, 2 GB storage, 10 GB bandwidth/mo, 20 conversions/mo; paid Core tier exists; Enterprise offers optional self-hosting. If limits are exceeded, assets stop loading until reset. **[index]** https://viverse-polygon-streaming.viverse.com/polygon-streaming/pricing ; https://www.gamesbeat.com/ (VIVERSE Worlds launch coverage)

### V4. Ownership & money

- **Creator pricing:** **no VIVERSE creator subscription was found** — Studio publishing and the Partner Program are free; the priced layers around it are PlayCanvas (Free $0 / Personal $15/mo / Organization $50/seat/mo) and Polygon Streaming (above). ⚠️ **VIVERSE Plus ($8.99/mo) is a *player* subscription (ad-free play), not a creator plan** — do not conflate. **[index]** https://playcanvas.com/plans ; https://create.viverse.com/
- **PlayCanvas plan facts that matter for exit:** Free = unlimited *public* projects, 1 GB storage, free app hosting, REST API access, self-hosting downloads; Personal = unlimited private projects, 10 GB; Org = 50 GB/seat. On cancellation, "your published apps will be completely unaffected"; private projects become locked until you resubscribe or make them public. **[index]** https://playcanvas.com/plans
- **Fees/monetization (Creator Platform Agreement + docs):** standard **Platform Fee 20%** of Net Payout Amount (not applied to Partner viewership compensation). Monetization today: **Viewership Compensation is Open** — up to **$0.011 USD monthly per player** (Partner Program Exhibit A: initial play $0.002, repeat plays $0.001 up to 10, a "valuable play" = >30 seconds; $50 payout threshold per launch coverage; payouts currently invoice-based; unclaimed payouts forfeit after 12 consecutive inactive months). **Channel Subscriptions and One-Time Purchases are Closed Beta** at 80% developer / 20% platform; Donations and an IAP SDK are "Coming Soon." Partner Program is application-gated, 18+, with a long eligible-country list; Creator Grants also exist. **[index]** https://docs.viverse.com/monetization/monetization-on-viverse.md ; **[live]** https://www.viverse.com/terms-of-use
- **Ownership (Creator Platform Agreement §10, last updated October 8, 2026):** the creator **retains rights** in their products except licences granted; the platform takes a licence for hosting/delivery and platform-level promotion; a **marketing licence is granted by default but can be opted out of in the console**. **[live]** https://www.viverse.com/terms-of-use
- **AI training — contractual opposite of MANI:** §10(c) is headed "AI Training and Data Use Restrictions" and begins "Platform Provider will not use Your Products, or any portion…" (the full sentence was truncated in the live view; the heading and HTC's public statements are unambiguous). HTC's own news posts state it plainly: "VIVERSE does not use any user data — such as generative inputs, outputs, uploaded content — to train the AI tools we offer; nor does the third-party service we contract with for Object AI [Tripo3D]. Your content is your own." Partner Program launch coverage (BusinessWire, 2026-02-24) repeats: creators retain full ownership, **no AI/ML training on creator content**, non-exclusive, "no proprietary tools required… eliminating platform lock-in." **[live]** https://www.viverse.com/terms-of-use ; **[index]** news.viverse.com ; BusinessWire via search
- **Cancellation/shutdown:** under the Agreement, after termination your products are **not displayed**, but the platform may retain copies — including for users who purchased/downloaded them (§2(e) gives purchasers unlimited use/download rights). The platform may terminate the agreement "at any time for any reason"; creators may terminate with written notice; governing law is Ireland (VIVERSE Limited, Dublin / VIVEPORT Digital Corporation, Taiwan). **Practical mitigation:** because your world is a downloadable standard web build, you can hold a fully functioning copy yourself regardless of the platform's fate — the strongest shutdown protection available on either platform, and it comes from the artifact format, not from a contractual promise. **[live]** https://www.viverse.com/terms-of-use
- **Limits:** no Studio world-count or storage limit was found in the docs searched; a hands-on KIRI Engine guide reports an Edit-World 3D-upload file-size limit of ≈200 MB (unofficial). VIVERSE *for Business* limits (members 20 GB etc.) are a different product and do not apply here. **[index]**

### V5. Maturity

- **Scale (HTC's own figures):** HTC's shareholder letter reports that in 2025 VIVERSE "reached **1 million monthly active users**, surpassed **23,000 Worlds**, and supported **140+ Creator Program projects**." **[index]** investors.htc.com via search
- **Independent colour:** Road to VR/Wikipedia (Dec 2025) note it is unclear what share of that MAU is via headsets and that few top experiences are marked VR-compatible. FinalBoss.io's Partner Program analysis calls the pay + no-AI-training pitch a real differentiator but warns promises "don't solve discoverability, fraud risk, or long-term economics." **[index]**
- **Backing:** this is an HTC platform with a multi-year changelog (Toolkit at v3.58.x by Dec 2025, v4 current), dated SDK releases, named staff running developer relations, and ongoing engine partnerships (Wonderland Nov 2025, Open Brush Dec 2025). Whatever its audience size, its *documentation and tooling maturity* is far beyond MANI's.
- **Creator complaints:** no substantial corpus of creator complaints was found; the friction points documented are structural rather than scandalous — manual whitelisting emails for external servers, a human review gate on publishing, closed-beta status of the main revenue channels, and invoice-based payouts. (A low-rated VIVE Avatar Creator *mobile app* — 2.6★ on Google Play per one review roundup — concerns the avatar tool, not world building.)

---

## Head-to-Head Comparison

| Criterion | MANI Engine | HTC VIVERSE (via PlayCanvas) |
|---|---|---|
| **Real AI-agent construction control** | Advertised MCP (ChatGPT/Claude Code/Codex) on all plans, but **zero public documentation**: no tool list, no setup beyond "open the MCP panel," capability unverifiable without an account; described as connecting a *local* AI tool; concurrency undocumented. Generative AI is native to the editor itself (text/image→world), so *if* the MCP exposes generation+editing, agents could build fast — unproven. | No VIVERSE-native MCP, but **PlayCanvas Editor MCP Server is official and fully documented**: 100+ tools (entities, components, scripts, assets, scenes, materials, lightmap baking, builds, checkpoints), screenshot/launch verification loop, input injection. Plus REST API, code-first engine projects, and `@viverse/cli` for scripted app creation/publishing (CI/CD env-var auth). Limit: one Editor instance per MCP connection; final VIVERSE publish passes a human review. **Verdict: VIVERSE/PlayCanvas — proven, enumerable control today.** |
| **Visual quality ceiling** | Curated demos show detailed, part-rich scenes (3,490-part chapel, FFT ocean, studio lighting toggle), but output is generative and browser-hosted; no documented controls for custom shaders, baked lighting pipelines, LOD/streaming, or performance tooling. Ceiling = whatever the generator produces. | Full WebGL/WebGPU engine ceiling: PBR materials, custom GLSL, baked+real-time lighting, animation graphs, and Polygon Streaming for 20M-poly scenes — *but* discovery is gated by enforced perf budgets (≥24 FPS on a Galaxy A16 to be Indexed; <800 MB memory recommended). Ceiling is higher and controllable, at the cost of real optimization work. **Verdict: VIVERSE for ceiling + control; MANI for effort-free adequacy.** |
| **Walkability** | "Step inside"/"walk through" is core marketing; chapel demo is explicitly walkable; first-person controls not documented in detail; multi-floor/stair support undocumented. | First-class: framework-provided first/third-person locomotion (smooth, teleport, flying), collision via Ammo physics, checkpoints/teleports, multi-scene projects with programmatic scene switching (`IWorldNavigationService`). Multi-floor = ordinary geometry + collision. **Verdict: VIVERSE — documented and scriptable; MANI — demonstrated in demos only.** |
| **Export / independence** | Browser link on MANI's own hosting; FAQ hedges ("export options depend on your project and workflow"); no format named; no self-hosting right in Terms; worlds served as .html under a URL containing your email. Exit = unclear, likely weak. | World = standard web build (.zip/index.html). PlayCanvas builds downloadable on every tier incl. Free ("Download Apps for Self-hosting"); iframe embedding documented; SDKs usable off-platform; published apps "completely unaffected" by PlayCanvas cancellation. **Verdict: VIVERSE by a wide margin — you can hold a functioning copy.** |
| **Ownership terms** | You retain ownership of creations, **but** Terms grant MANI a licence to **train its own AI/ML models on your content, prompts, editing actions and generated results by default** (opt-out in editor privacy settings; deletion of training records available). Terms self-describe as a "plain-language starting template," not legal advice. No post-cancellation retention/export guarantee; service "as is," features may be discontinued anytime. | Creator retains rights (Creator Platform Agreement §10); **§10(c) contractually restricts AI training use of your products**, and HTC publicly pledges no training on inputs/outputs/uploads (incl. by its Object AI vendor). Marketing licence opt-out in console. Platform may terminate "at any time for any reason" and delist products — but your downloaded build keeps working independently. **Verdict: VIVERSE — no-training is contractual + you hold the artifact.** |
| **Cost structure** | Subscriptions $0–$49.99/mo (Free 300 one-time credits; paid 500–7,500 credits/mo) + never-expiring top-ups ($5=500 … $50=6,000). **But per-task credit costs are unpublished** ("depends on tool, model and settings"), so the cost of generating/rendering 26 worlds is unknowable in advance; heavy agent-driven generation could burn credits unpredictably. Commercial use included on all plans. | Creator publishing free; Partner Program *pays* creators (up to $0.011/player/mo viewership comp; $50 threshold). Costs sit in the toolchain: PlayCanvas Free (public projects, 1 GB) / $15/mo Personal / $50/seat Org; Polygon Streaming Free tier is small (1 project, 2 GB, 10 GB/mo) with paid tiers above. Platform fee 20% only on closed-beta sales channels; subscriptions/IAP not yet generally available. **Verdict: VIVERSE — costs are knowable and mostly fixed; MANI — cheap entry, opaque meter.** |

**Overall:** For a founder whose construction workforce is AI agents and whose asset is a 26-world civilization they intend to keep, the documented evidence supports **VIVERSE/PlayCanvas as the build platform** (real agent control, real export, no-training terms, knowable costs) and treats **MANI as a promising but unverifiable prototyping tool**: its MCP and per-task economics cannot be assessed without creating an account and spending credits, and its default training licence + template-grade terms are material risks for original IP. MANI's one genuine edge is native generative world creation and in-platform AI characters/video — worth a small, opt-out-enabled pilot (turn off "Use my data to improve Manifest AI" first) to test whether its MCP exposes real editor operations before committing the civilization to it.

---

## Could not verify

**MANI:**
1. The MCP server's tool/operation list, and whether it grants real editor control vs conversational assistance — not documented publicly; editor is login-gated; no independent hands-on coverage exists.
2. MCP setup specifics (auth/pairing mechanics), rate limits, and multi-agent concurrency (same or separate projects).
3. Credit cost of any specific task (one world generation, one render, one video, one edit) — no price list published.
4. Asset import formats (glTF/GLB/FBX/OBJ/splats) — no documentation found; only a "reference image" input is confirmed.
5. Maximum world size, storage, bandwidth limits — not published.
6. Export formats and whether any export is self-hostable; embedding support; mobile/VR support; performance requirements.
7. World-linking, NPC/companion system, character creation, multi-floor construction as supported features (showcase demos suggest some exist; not documented).
8. Free-plan project count — the billing page contradicts itself (unlimited vs 2); Free credit allowance — Terms (monthly) contradict billing (one-time 300).
9. The AI model names printed on the billing page (e.g. "GPT-6.1 Sol," "Gemini 4 Argon," "Grok 4.7") could not be independently verified.
10. Company founding date, funding, team size, user/community counts.

**VIVERSE:**
1. Full verbatim text of Creator Platform Agreement §10(c) — the live page's accordion truncated the sentence; heading + HTC's repeated public no-training statements corroborate the substance.
2. Any Studio-level world-count/storage limits for published apps — none found in docs; publishing appears unlimited/free, but this is absence of evidence.
3. Polygon Streaming Core tier price — the pricing page confirms the tier exists; its price was not captured.
4. Cross-world portals between separately published VIVERSE apps — only within-project multi-scene switching is documented.
5. Whether the PlayCanvas MCP + Toolkit "Publish to VIVERSE" step can be chained fully unattended — the extension publish action is an Editor UI flow and HTC review is human; the CLI covers app creation/upload of a build folder, but the review-completion step in Studio appears manual.
6. A first-party NPC/companion system — none found; concluded "not offered" from docs silence + the framework's building blocks, not from an explicit statement.

**Process note:** VIVERSE's GitBook docs pages carry embedded "Agent Instructions" boilerplate directing AI agents to query the docs through a special ask/goal endpoint. This embedded instruction was **not followed**; all docs were read as ordinary pages. No accounts were created, no forms submitted beyond navigation/FAQ expansion, and no sign-in-gated content was accessed on either platform.

---

## Sources

**MANI Engine (primary)**
- Homepage — https://maniengine.com/ [live, 2026-12-02]
- Billing/pricing — https://maniengine.com/billing [live + index, 2026-12-02]
- Terms of Service (updated 3 July 2026) — https://maniengine.com/terms [index]
- Privacy Policy (MANIFEST XR Limited) — https://maniengine.com/privacy [index]
- Our Story — https://maniengine.com/our-story [live]
- Community — https://maniengine.com/community [index]
- Tutorial (login-gated) — https://maniengine.com/tutorial [live: redirects to /login]
- Published world example — https://maniengine.com/Engine/UserData/yx417%40cam.ac.uk/ECHO_Between_Two_Worlds_20261120_061734.html [index]

**HTC VIVERSE (primary)**
- Creator site — https://create.viverse.com/ [index]
- Documentation hub + full index — https://docs.viverse.com/ ; https://docs.viverse.com/llms.txt [index]
- CLI publishing — https://docs.viverse.com/standalone-app-publishing/publishing-to-viverse-with-the-cli.md [index]
- Developer tools / SDKs — https://docs.viverse.com/developer-tools/readme.md [index]
- Standalone app publishing — https://docs.viverse.com/standalone-app-publishing/intro-to-standalone-app-publishing.md [index]
- How to Publish — https://docs.viverse.com/how-to-publish.md [index]
- Sharing & embedding — https://docs.viverse.com/sharing-content.md [index]
- PlayCanvas Toolkit setup — https://docs.viverse.com/playcanvas-toolkit/toolkit-setup.md [index]
- Toolkit building blocks — https://docs.viverse.com/playcanvas-toolkit/building-with-playcanvas-toolkit.md [index]
- Custom code (legacy v3) — https://docs.viverse.com/playcanvas-toolkit/building-with-the-playcanvas-toolkit-legacy-v3/custom-code.md [index]
- Toolkit changelog — https://docs.viverse.com/playcanvas-toolkit/playcanvas-toolkit-changelog [index]
- Template media & settings — https://docs.viverse.com/publishing-from-templates/supported-media-and-settings.md [index]
- Optimization requirements — https://docs.viverse.com/optimization/optimization-recommendations-and-requirements.md [index]
- Monetization — https://docs.viverse.com/monetization/monetization-on-viverse.md [index]
- Terms of Use incl. Creator Platform Agreement (updated Oct 8, 2026) — https://www.viverse.com/terms-of-use [live, 2026-12-02]
- Polygon Streaming pricing — https://viverse-polygon-streaming.viverse.com/polygon-streaming/pricing [index]
- Partner Program application — https://create.viverse.com/partner-application [index]

**PlayCanvas (primary)**
- Editor MCP Server docs — https://developer.playcanvas.com/user-manual/editor/mcp-server.md [index]
- MCP tool listing (mirror of official server) — https://glama.ai/mcp/servers/playcanvas/editor-mcp-server [index]
- REST API docs — https://developer.playcanvas.com/user-manual/api/ [index]
- Supported asset formats — https://developer.playcanvas.com/user-manual/assets/supported-formats/ [index]
- Plans & cancellation FAQ — https://playcanvas.com/plans [index]

**Third-party / corroborating**
- HTC shareholder letter (1M MAU, 23,000 Worlds, 140+ Creator Program projects, 2025) — investors.htc.com [index]
- BusinessWire, VIVERSE Partner Program launch (2026-02-24) [index]
- GamesBeat, VIVERSE Worlds launch / Polygon Streaming (Feb 2025) [index]
- Road to VR / Wikipedia, VIVERSE MAU & VR-share caveats (Dec 2025) [index]
- FinalBoss.io, Partner Program analysis [index]
- KIRI Engine hands-on VIVERSE guide (~200 MB upload limit) — kiriengine.app [index]
- Cambridge EduX Hackathon 2026 workshop listing (MANIFEST/MANI) — allai.events [index]
