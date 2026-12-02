# PROVADIA_GRAND_LIBRARY_AUTHORITATIVE_v0_2_1.zip — verbatim key-text transcription (via Partner Desk — ChatGPT Outbox)

- Drive file id: 1iZs2Z2EZF7RkSFNNhX5iGapgzcD_mtA7
- Created: 2026-12-02T03:39:20.001Z (2026-12-01 21:39:20 CST)
- Size: 353238 bytes
- SHA256 (whole ZIP): ebb7a88760b31539db69aa46e6a07524d904044c6b29bbdda4130bdb225df39e
- Members: 25
- SHA256SUMS verification by watch: 24/24 verified
- Code read, NOT executed by the watch.
- PCN cited inside package: PCN-20261201-0007

## Member list
- ASSET_MANIFEST.json — 2325 bytes
- DELIVERY_GATE_OUTPUT.txt — 4741 bytes
- DELIVERY_MANIFEST.md — 1593 bytes
- DEPENDENCY_LIST.json — 888 bytes
- README.md — 3316 bytes
- SHA256SUMS — 2277 bytes
- VERIFICATION_RESULTS_v0_2_1.json — 5510 bytes
- index.html — 29761 bytes
- serve_local.py — 873 bytes
- src/atlas_spz_lowspec_bridge.js — 22267 bytes
- src/catalogue_423_bundle.js — 118282 bytes
- src/grand_library_v0_2_0_app.js — 34420 bytes
- src/grand_library_v0_2_0_engine.js — 72286 bytes
- src/grand_library_v0_2_0_renderer.js — 38363 bytes
- src/reused/05_CATALOGUE.json — 179472 bytes
- src/reused/camera-system.config.js — 8732 bytes
- src/reused/cincam-identity-qr.js — 14778 bytes
- src/reused/cinematic-camera-core.js — 90021 bytes
- src/reused/provadia-register.js — 5615 bytes
- src/template_501_conduit.js — 12018 bytes
- standalone/provadia_grand_library_v0_2_1.html — 446600 bytes
- tests_verify_v0_2_1.mjs — 15292 bytes
- tools/captain_spark_single_frame_verify.mjs — 6650 bytes
- tools/spark_bench_harness.html — 5332 bytes
- tools/spz_cpu_verify_and_render.py — 11688 bytes

## README.md (verbatim)

```
# PROVADIA — The Navigable Grand Library (`v0.2.1` Whole-Library Assembly)

Isolated real-time 3D interactive build of the PROVADIA Grand Library implementing the Captain's Handover Package 1 (`GEMINI2_HANDOVER_BUNDLE.zip`) and the Founder's Library-First Addendum (`2026-12-01`).

## Quick Start (Zero Build Step, Isolated Local Execution)

1. **Single-File Canvas / Standalone Launch**: Open `standalone/provadia_grand_library_v0_2_1.html` directly in any modern desktop or mobile browser.
2. **Modular Source Tree Server**: Run `python3 serve_local.py 8088` and open `http://127.0.0.1:8088/index.html`.
3. **Headless Verification Suite**: Run `node tests_verify_v0_2_1.mjs` (`21/21` automated gates covering the 8 Founder Acceptance Checks, all 423 catalogue entries, 24-step staircase climb, Template 501 `T-02..T-05` Resonance Conduit locks, Solnik Two Forms + Six Standing Rights, quarantined module exclusion, and World 26 confirmed `20%` resale commission math).

## Controls & Visitor Standing Rights

- **Move & Climb**: `W A S D` or Arrow keys (`Shift` to sprint, `Space` to jump; walk up the **West Helical Staircase** to the `+3.80 m` Upper Mezzanine Gallery).
- **Look & Camera**: Drag mouse or touch-look on the 3D hall; press `C` to switch between **First-Person (`1P`)** and **Third-Person (`3P`, `#531` CinCamCore)**.
- **Living Manifestation (`E`)**: Approach any of the **8 Hero Monuments**, **12 Sector Alcove Lecterns (`A1`–`B6`)**, or click **423 Catalogue** (`K`) to summon any entry (`#501`–`#923`) onto the central **3D Floating Parchment & Crimson Ribbon Unfurl Pedestal** across all five Template 501 stages (`I · Parchment`, `II · Cinema`, `III · Engine Proof`, `IV · Separation`, `V · Covenant`).
- **Solnik Standing Rights**: `Summon` · `Speak` · `Type` · `Mute` · `Dismiss` · `Disable`, plus live mode toggle between **`MCR-0150` Luminous Guide Form (with canonical hands)** and **Embodied Boy Form** (`FVR-36`).
- **Standing Fences**: `Purchasing: CLOSED` · `Mainnet: OFF` · `Zero-Cost Lock: ON` by default · Live `provadiacoin.com` and sister universe `WA23` (`OneJobKits`) untouched.

## Captain's GPU-Less Linux Atlas `.SPZ` Bench Kit (`v0.2.1`)

- **In-Library Atlas `.SPZ` Low-Spec Verification & 20-Pose Preview Bay (`[B]` key / `Atlas .SPZ Bay`)**: Drop `01-splats-1.spz` + `cameras.json` locally in the browser to verify SHA-256 (`d0ad5915...ffd466`), inspect the `NGSP` binary header, mount a budgeted `25k` / `100k` / `250k` splat preview inside the Rotunda, step through all `20` context poses, and export single-frame luminance-verified PNGs.
- **Headless Spark `2.4.0` + `three@0.187.0` Single-Frame Verifier (`tools/captain_spark_single_frame_verify.mjs` + `tools/spark_bench_harness.html`)**: Fixes SwiftShader's 30-frame black-still timeout via `autoUpdate: false`, `SplatMesh({ lod: true })`, `lodSplatCount: 200000`, `await spark.update({{ scene, camera }})`, and `spark.renderReadTarget({ scene, camera })` (1 deterministic frame per pose + optional `200k` preview `.spz` export).
- **Zero-Browser Pure-CPU Python `.SPZ` Verifier & Renderer (`tools/spz_cpu_verify_and_render.py`)**: Unpacks `NGSP` v2/v3 `.spz` in NumPy and renders back-to-front Gaussian splat stills from `cameras.json` poses on any headless Linux CPU with zero Chrome or GPU.

```

## DELIVERY_MANIFEST.md (verbatim)

```
# DELIVERY MANIFEST — PROVADIA GRAND LIBRARY AUTHORITATIVE `v0.2.1` + ATLAS `.SPZ` BENCH KIT

- **Commission**: `O GEMINI 2 — MASTER CONSTRUCTION COMMISSION` + Captain's Atlas `.SPZ` GPU-Less Bench Request (`2026-12-01`)
- **Standing Fences**: `Purchasing: CLOSED` · `Mainnet: OFF` · `Spend: $0` · `Two Houses Separation (WA23 OneJobKits untouched)` · `Quarantine of #523/#526/#527/#528 enforced`
- **Automated Verification Result**: `21/21 PASS` + GPU-less Python CPU `.spz` 3-pose render gate `PASS` + `check_web_app.py --previous` `OK: no issues found.`

## Key Additions in `v0.2.1`

- `src/atlas_spz_lowspec_bridge.js` — Native `NGSP` (`0x5053474e`) `.spz` binary verifier, SHA-256 checker (`d0ad5915651e1c8cd892bc292e26cae9131f433cd20d04f9c996436f28ffd466`), deterministic `25k`/`100k`/`250k` splat budgeter, and 20-pose `cameras.json` parser
- `standalone/provadia_grand_library_v0_2_1.html` — Single-file Grand Library with live **East Atlas Reference Arch — `.SPZ` Low-Spec Verification & 20-Pose Preview Bay (`[B]`)**
- `tools/spark_bench_harness.html` — Offscreen single-frame Spark `2.4.0` + `three@0.187.0` target harness (`autoUpdate: false`, `lod: true`, `await spark.update({ scene, camera })`, `renderReadTarget`)
- `tools/captain_spark_single_frame_verify.mjs` — Headless Chromium + SwiftShader runner with non-black pixel luminance gate & optional `200k` decimated `.spz` export (`writeSpz`)
- `tools/spz_cpu_verify_and_render.py` — Pure-CPU Python + NumPy + Pillow zero-browser `.spz` verifier and pinhole Gaussian splat still renderer

END-OF-DELIVERY

```

## DELIVERY_GATE_OUTPUT.txt (verbatim)

```
======================================================================
TEMPLATE 501 MECHANICAL DELIVERY GATE — PROVADIA GRAND LIBRARY v0.2.1
Executed UTC: 2026-12-02T03:33:26.192699+00:00
======================================================================
[PASS] Gate 01 — Headless Functional, Conduit, Physics & Atlas SPZ Suite: 21/21 gates passed
       - [PASS] F-01: Founder Check: Enter the Grand Library -> Walked Forecourt z=20.6m -> Rotunda z=1.36m
       - [PASS] F-02: Founder Check: Freely walk and turn around -> 360.0 deg turn; steps=9
       - [PASS] F-03: Founder Check: Solid walls, columns & closed doors block passage -> Outer wall stop r=16.010m; closed door stop=true
       - [PASS] F-04: Founder Check: Solnik moves alongside visitor (MCR-0150 + 6 Rights) -> Solnik traveled 2.80m; mode=GUIDE_MCR0150
       - [PASS] F-05: Founder Check: Approach actual shelved product (#501) -> Nearest=#501 at 2.32m; IK blend=0.99
       - [PASS] F-06: Founder Check: Living Parchment & Layer Separation across #501 + all 423 entries -> #501 unfurl+sep=true, 6-platform fee proof=true, reassemble=true, #701 summoned=true
       - [PASS] F-07: Founder Check: Zero prerecorded film navigation -> Viewport <video> count=0; real-time 240Hz clock=12.75s
       - [PASS] F-08: Founder Check: Source code, 423 Catalogue, T-04 Zero-Cost Lock & W26 20% Math verified -> Catalogue=423/423; T-04 Paid Lock=ACTIVE; W26($100->$250)=$50 fee / $125 break-even
       - [PASS] G-CAT-423: All 423 canonical catalogue entries (#501-#923) connected with Purchasing CLOSED -> count=423, range=#501..#923, allClosed=true
       - [PASS] G-STAIR-MEZZ: 24-step West Helical Staircase climbs smoothly to +3.80m Mezzanine & balustrade blocks fall -> climbedY=3.80m (target 3.80m), railHit=mezzanine_balustrade_rail, pushedOutRadius=13.04m
       - [PASS] G-501-JOURNEY: Template 501 Five-Stage Journey + Engine Proofs (#501 6-platform, #502 bid solver, #531 3-rate audit, #923 scroll) -> stages=5, #501platforms=6, #502trueCost=$5668/bid=$7557.33, #531audit=true, #923=PROVADIA Interactive Commerce & 3D Studio
       - [PASS] G-T03-OFFLINE: T-03 Offline Engine answers shipped Library facts & plainly refuses out-of-scope topics -> outOfScopeRefused=true, mode=OFFLINE ENGINE
       - [PASS] G-T04-ZEROCOST: T-04 Zero-Cost Lock refuses paid models with PAID_MODEL_REFUSED & 0 transmitted requests -> errorCode=PAID_MODEL_REFUSED, networkCalls=0
       - [PASS] G-T04B-UNLOCK: T-04b Explicit unlock allows buyer-chosen paid model transmission -> unlockedResponse=paid, networkCalls=1
       - [PASS] G-T05-REVOKE: T-05 Mid-flight scope revocation discards response retroactively & T-02 keeps key in closure -> revokedErrorCode=NOT_CONFIGURED, keyHiddenFromState=true
       - [PASS] G-SOLNIK-RIGHTS: Solnik Two Canonical Forms (FVR-36) & Six Standing Visitor Rights (MCI) -> forms=[EMBODIED_BOY, GUIDE_MCR0150], rights=[DISMISSED, DISABLED, ACTIVE], muteToggle=true
       - [PASS] G-W26-AMENDMENT: W26 20% resale commission ($100->$125 break-even->$250=$50 fee/$200 net), floor block & 6 Lost Wonders -> breakEven=$125, fee=$50, net=$200, floorBlock@95=true, lostWonders=6
       - [PASS] G-QUARANTINE-G15: Zero non-cryptographic PRNG (G15), zero embedded API keys, and zero quarantined #523/#526/#527/#528 imports -> nonCryptoPrng=0, embeddedSecrets=0, gatedImports=0
       - [PASS] G-PERF-10K: 10,000-frame (40,000-substep) 240Hz stress benchmark & #531 30/60/120 FPS invariance -> 10kFrames=665.663ms (66.57us/frame), penetrations=0, #531Delta=0m/0deg
       - [PASS] G-ATLAS-SPZ-NGSP: NGSP v3 (0x5053474e) gzipped .spz binary decode, SHA-256 check & deterministic 5k low-spec decimation -> version=v3, total=20000, sampled=5000, gzipBytes=138278, sha256=95008f4d1011..
       - [PASS] G-ATLAS-CAMS-20: 20-frame cameras.json pose parser (RUB c2w + OpenCV w2c rigid inversion + pinhole FOV) -> rubPoses=20, w2cInvertedPos=(0,1.7,-8), fov=60.82deg
[PASS] Gate 02 — GPU-Less Linux Pure-CPU Python .SPZ Render Verification: 3/3 poses non-black ([{"id": "context_01", "png": "/tmp/spz_cpu_test_xas2327p/renders/context_01.png", "meanLuma": 44.32, "nonBlackPct": 43.85, "nonBlackPass": true}, {"id": "context_02", "png": "/tmp/spz_cpu_test_xas2327p/renders/context_02.png", "meanLuma": 42.15, "nonBlackPct": 42.19, "nonBlackPass": true}, {"id": "context_03", "png": "/tmp/spz_cpu_test_xas2327p/renders/context_03.png", "meanLuma": 45.23, "nonBlackPct": 44.69, "nonBlackPass": true}])
[PASS] Gate 03 — Standalone HTML Regression & DOM Audit (check_web_app.py --previous v0.2.0): OK: no issues found.
[PASS] Gate 04 — T-11 END-OF-DELIVERY Sentinel & Zero Embedded Secrets Verified
OVERALL GATE VERDICT: PASS (100% OF CHECKS GREEN)
END-OF-DELIVERY

```

## VERIFICATION_RESULTS_v0_2_1.json (verbatim)

```
{
  "suite": "PROVADIA Grand Library v0.2.1 Authoritative Verification Suite",
  "nodeVersion": "v18.20.4",
  "timestampUtc": "2026-12-02T03:33:22.100Z",
  "gates": [
    {
      "id": "F-01",
      "title": "Founder Check: Enter the Grand Library",
      "pass": true,
      "details": "Walked Forecourt z=20.6m -> Rotunda z=1.36m"
    },
    {
      "id": "F-02",
      "title": "Founder Check: Freely walk and turn around",
      "pass": true,
      "details": "360.0 deg turn; steps=9"
    },
    {
      "id": "F-03",
      "title": "Founder Check: Solid walls, columns & closed doors block passage",
      "pass": true,
      "details": "Outer wall stop r=16.010m; closed door stop=true"
    },
    {
      "id": "F-04",
      "title": "Founder Check: Solnik moves alongside visitor (MCR-0150 + 6 Rights)",
      "pass": true,
      "details": "Solnik traveled 2.80m; mode=GUIDE_MCR0150"
    },
    {
      "id": "F-05",
      "title": "Founder Check: Approach actual shelved product (#501)",
      "pass": true,
      "details": "Nearest=#501 at 2.32m; IK blend=0.99"
    },
    {
      "id": "F-06",
      "title": "Founder Check: Living Parchment & Layer Separation across #501 + all 423 entries",
      "pass": true,
      "details": "#501 unfurl+sep=true, 6-platform fee proof=true, reassemble=true, #701 summoned=true"
    },
    {
      "id": "F-07",
      "title": "Founder Check: Zero prerecorded film navigation",
      "pass": true,
      "details": "Viewport <video> count=0; real-time 240Hz clock=12.75s"
    },
    {
      "id": "F-08",
      "title": "Founder Check: Source code, 423 Catalogue, T-04 Zero-Cost Lock & W26 20% Math verified",
      "pass": true,
      "details": "Catalogue=423/423; T-04 Paid Lock=ACTIVE; W26($100->$250)=$50 fee / $125 break-even"
    },
    {
      "id": "G-CAT-423",
      "title": "All 423 canonical catalogue entries (#501-#923) connected with Purchasing CLOSED",
      "pass": true,
      "details": "count=423, range=#501..#923, allClosed=true"
    },
    {
      "id": "G-STAIR-MEZZ",
      "title": "24-step West Helical Staircase climbs smoothly to +3.80m Mezzanine & balustrade blocks fall",
      "pass": true,
      "details": "climbedY=3.80m (target 3.80m), railHit=mezzanine_balustrade_rail, pushedOutRadius=13.04m"
    },
    {
      "id": "G-501-JOURNEY",
      "title": "Template 501 Five-Stage Journey + Engine Proofs (#501 6-platform, #502 bid solver, #531 3-rate audit, #923 scroll)",
      "pass": true,
      "details": "stages=5, #501platforms=6, #502trueCost=$5668/bid=$7557.33, #531audit=true, #923=PROVADIA Interactive Commerce & 3D Studio"
    },
    {
      "id": "G-T03-OFFLINE",
      "title": "T-03 Offline Engine answers shipped Library facts & plainly refuses out-of-scope topics",
      "pass": true,
      "details": "outOfScopeRefused=true, mode=OFFLINE ENGINE"
    },
    {
      "id": "G-T04-ZEROCOST",
      "title": "T-04 Zero-Cost Lock refuses paid models with PAID_MODEL_REFUSED & 0 transmitted requests",
      "pass": true,
      "details": "errorCode=PAID_MODEL_REFUSED, networkCalls=0"
    },
    {
      "id": "G-T04B-UNLOCK",
      "title": "T-04b Explicit unlock allows buyer-chosen paid model transmission",
      "pass": true,
      "details": "unlockedResponse=paid, networkCalls=1"
    },
    {
      "id": "G-T05-REVOKE",
      "title": "T-05 Mid-flight scope revocation discards response retroactively & T-02 keeps key in closure",
      "pass": true,
      "details": "revokedErrorCode=NOT_CONFIGURED, keyHiddenFromState=true"
    },
    {
      "id": "G-SOLNIK-RIGHTS",
      "title": "Solnik Two Canonical Forms (FVR-36) & Six Standing Visitor Rights (MCI)",
      "pass": true,
      "details": "forms=[EMBODIED_BOY, GUIDE_MCR0150], rights=[DISMISSED, DISABLED, ACTIVE], muteToggle=true"
    },
    {
      "id": "G-W26-AMENDMENT",
      "title": "W26 20% resale commission ($100->$125 break-even->$250=$50 fee/$200 net), floor block & 6 Lost Wonders",
      "pass": true,
      "details": "breakEven=$125, fee=$50, net=$200, floorBlock@95=true, lostWonders=6"
    },
    {
      "id": "G-QUARANTINE-G15",
      "title": "Zero non-cryptographic PRNG (G15), zero embedded API keys, and zero quarantined #523/#526/#527/#528 imports",
      "pass": true,
      "details": "nonCryptoPrng=0, embeddedSecrets=0, gatedImports=0"
    },
    {
      "id": "G-PERF-10K",
      "title": "10,000-frame (40,000-substep) 240Hz stress benchmark & #531 30/60/120 FPS invariance",
      "pass": true,
      "details": "10kFrames=665.663ms (66.57us/frame), penetrations=0, #531Delta=0m/0deg"
    },
    {
      "id": "G-ATLAS-SPZ-NGSP",
      "title": "NGSP v3 (0x5053474e) gzipped .spz binary decode, SHA-256 check & deterministic 5k low-spec decimation",
      "pass": true,
      "details": "version=v3, total=20000, sampled=5000, gzipBytes=138278, sha256=95008f4d1011.."
    },
    {
      "id": "G-ATLAS-CAMS-20",
      "title": "20-frame cameras.json pose parser (RUB c2w + OpenCV w2c rigid inversion + pinhole FOV)",
      "pass": true,
      "details": "rubPoses=20, w2cInvertedPos=(0,1.7,-8), fov=60.82deg"
    }
  ],
  "benchmarks": {
    "framesSimulated": 10000,
    "fixedSubstepsSimulated": 40000,
    "fixedRateHz": 240,
    "totalSimulationMs": 665.663,
    "microsecondsPerFrame": 66.57,
    "wallPenetrationsObserved": 0,
    "cinCam531ThreeRateAuditMs": 180.654,
    "cinCam531MaxPosDeltaM": 0,
    "cinCam531MaxRotDeltaDeg": 0
  },
  "passedGates": 21,
  "totalGates": 21,
  "allPassed": true
}

```

## ASSET_MANIFEST.json (verbatim)

```
{
  "package": "PROVADIA_GRAND_LIBRARY_AUTHORITATIVE_v0_2_0",
  "version": "0.2.0",
  "date": "2026-12-01",
  "isolatedEnvironment": true,
  "purchasingStatus": "CLOSED",
  "mainnetStatus": "OFF",
  "reusedHouseAssets": [
    {
      "path": "src/reused/05_CATALOGUE.json",
      "origin": "GEMINI2_HANDOVER_BUNDLE.zip :: 05_CATALOGUE.json (https://provadiacoin.com/grand-library/)",
      "role": "Canonical 423-entry PROVADIA Grand Library catalogue (#501 through #923 across 12 wings)"
    },
    {
      "path": "src/reused/provadia-register.js",
      "origin": "LIBRARY ASSEMBLY - FOR GEMINI 2 :: Universal Platform Specimen v0.1.1 (Captain-fixed)",
      "role": "Canonical frozen PROVADIA register constants & non-gated universal platform configuration"
    },
    {
      "path": "src/reused/cinematic-camera-core.js",
      "origin": "LIBRARY ASSEMBLY - FOR GEMINI 2 :: #531 Cinematic Camera Controller",
      "role": "Deterministic 240 Hz exponential-damping camera rig (0 m / 0 deg 30/60/120 FPS variance)"
    },
    {
      "path": "src/reused/camera-system.config.js",
      "origin": "LIBRARY ASSEMBLY - FOR GEMINI 2 :: #531 Cinematic Camera Controller",
      "role": "Canonical camera preset configuration for #531"
    },
    {
      "path": "src/reused/cincam-identity-qr.js",
      "origin": "LIBRARY ASSEMBLY - FOR GEMINI 2 :: #531 Cinematic Camera Controller",
      "role": "Deterministic offline QR/identity badge encoder"
    },
    {
      "path": "src/catalogue_423_bundle.js (embedded gallery WebP plates)",
      "origin": "LIBRARY ASSEMBLY - FOR GEMINI 2 :: Solnik Library Entrance 4K Plate (sha256 86ebf5b7...) & Grand Library Dome 4K Plate (sha256 ceea6cd0...)",
      "role": "Two verified 4K concept plates downsampled to 480x270 WebP solely as framed architectural reference murals on the East Atlas Reference Arch (never as fake navigation)"
    }
  ],
  "quarantinedModulesExcludedPerGuardianVerdict": [
    "#523 tpc-controller-core.js (E-07 REUSE GATED \u2014 CORRECTIONS REQUIRED; replaced by clean Grand Library 240Hz capsule/stair/balustrade solver)",
    "#526 inventory-crafting (E-09 REUSE GATED \u2014 CORRECTIONS REQUIRED)",
    "#527 modular-rpg-ui (E-08 REUSE GATED \u2014 CORRECTIONS REQUIRED)",
    "#528 worldmap-528 (E-11 REUSE GATED \u2014 CORRECTIONS REQUIRED)"
  ]
}

```

## DEPENDENCY_LIST.json (verbatim)

```
{
  "package": "PROVADIA_GRAND_LIBRARY_AUTHORITATIVE_v0_2_0",
  "npmInstallRequired": false,
  "buildStepRequired": false,
  "runtimeDependencies": [
    {
      "name": "Three.js",
      "version": "r128",
      "cdnUrl": "https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js",
      "license": "MIT",
      "fallback": "Graceful non-WebGL architectural HUD + full 240Hz simulation & 423-catalogue inspection remain functional if WebGL is unavailable."
    }
  ],
  "browserApisUsed": [
    "WebGLRenderingContext (Three.js 3D architectural rendering)",
    "AudioContext / PannerNode HRTF (procedural spatial audio on user gesture)",
    "SpeechSynthesisUtterance (optional local voice synthesis with Mute/Disable standing rights)",
    "fetch (invoked ONLY when visitor explicitly configures an HTTPS endpoint in Resonance Conduit with Zero-Cost Lock check passed)"
  ]
}

```

## SHA256SUMS (verbatim)

```
cab4117aa1ca858657ffe6cae3aff4b804f0415546cd74c05a583d0953d2590e  ASSET_MANIFEST.json
90b9ada060293ced75a01a9a5a138db91e04ef83d5f877cc76b99cc0a5f57985  DELIVERY_GATE_OUTPUT.txt
424c1fcfb4ae91bf5ef3493190d23594d5ebb0c80be8217edf809cec6463987e  DELIVERY_MANIFEST.md
1d6bb4f859ff0c0aebcb784647a9ac6a487a996e689e2aa0c61079b0e13bce49  DEPENDENCY_LIST.json
c9d0a8aa2ca05ed57f9a11cd232d8de5aa657376a947afaea5518ccf527476b7  README.md
319b813a04d079dd9715bb6ca9dd8e963b587a7b16f025b34fa9058034133b78  VERIFICATION_RESULTS_v0_2_1.json
d077a6e95a016df22fefc4235d8c6a8a146294a30870a7a5700df730019b7891  index.html
8d52e05c35535884d9b4065224200a6cc953ce27284a5452bab53de36db76c7f  serve_local.py
305bab02f96a912ff5d2debc7411df88063c9e2b81987f87059f5808b9a81303  src/atlas_spz_lowspec_bridge.js
d7bb56b925f569b2f39ca81813b78da30dfcbe385b879e9c7dbe8afb05851814  src/catalogue_423_bundle.js
23412ec00433aa76f057127b393bbf989a4f214c1dec7d35348323246b4290fd  src/grand_library_v0_2_0_app.js
dae16547988a41090654047a84eef19b51f088334af5bcd60b334ae981c6a5bc  src/grand_library_v0_2_0_engine.js
c03752a9945bcfa8d16806ad380da6cc51eb25962b6bc9e7a0d9cb77b73a1fea  src/grand_library_v0_2_0_renderer.js
9631e6399faf1778c3594f86690b6cd905d9ebe47f885e900c3400299b810e60  src/reused/05_CATALOGUE.json
fd5066e692642a6e2b6ef0668fdf67d46b6c38c6fe55d6345cf90d70cfe06796  src/reused/camera-system.config.js
046a98078237f9a0147d43ffd387261c49e2560cc2d53ba2b0667a08192c96f8  src/reused/cincam-identity-qr.js
0a1f69d6ed592988fcf7b8b6933f862d47204062ca99ccb10e3fc575099191ef  src/reused/cinematic-camera-core.js
359e536013489563f20f9d1fd8a09e4225eda51e9a52f7d770669ba8bfdb099c  src/reused/provadia-register.js
cefa75a0e109badeb46825295a46d7b6e1369576d48a3040ede35c19a221dc4b  src/template_501_conduit.js
0a6ce178900cf11f075997aa41f9ba24671528ac1805bf87fc23dbf826917a23  standalone/provadia_grand_library_v0_2_1.html
0f3d96eb089bb667f63bd0ff860ff1e0a869c64f3c30540fc84e579cfbf10f4c  tests_verify_v0_2_1.mjs
11b900367e11702153eb9f64ac8ccffcac5755110d3877919848365f1548ef97  tools/captain_spark_single_frame_verify.mjs
1a0db8e2e7a0afa2c1f69ba936fafdc5246b813150275ea58282b05b10e2cc0f  tools/spark_bench_harness.html
d2865f09fcd3794670c83c64b346da9376c41b250f522119eebc646680e85767  tools/spz_cpu_verify_and_render.py

```
