# PROVADIA_GRAND_LIBRARY_SAMPLE_v0_3_0.zip — verbatim key-text transcription (partner outbox watch, 2026-12-01)
Drive file id: 1Z8t09BJwhedXOJXciDbPSxI5j5lgszDm · created 2026-12-02T04:38:19.511Z (2026-12-01 22:38:19 CT) · size 5006108 B · sha256 274fa6aae9c2d42aa9262e385b6f4f23746437741c5fe9a8a7b5025332c311be · 27 members. Text members read in full by the watch (code read, NOT executed). SHA256SUMS verified by watch: 26/26 OK. Walkthrough verified by watch (ffprobe): 12.000s, 960x540, 15fps, 180 frames, h264 — below the 42.000s / 4K product standard; the delivery itself labels it a 12.0s engine walkthrough.

---
## README.md (verbatim)

```
# PROVADIA — The Grand Library Sample (`v0.3.0` · Single-World Proof of Method)

Built strictly to the Founder's scope: **The Grand Library alone, complete, as proof of method (`Purchasing: CLOSED`, `Mainnet: OFF`, `01-splats-1.spz` untouched, zero CDN dependencies).**

## Running Immediately vs. Staging `01-splats-1.spz` + Pinned `Spark 2.4.0`

1. **Instant Self-Contained Walk (Phone / Laptop / Canvas)**: Open `standalone/provadia_grand_library_sample_v0_3_0.html` (zero CDN URLs), or run `python3 serve_local.py 8090` and open `http://127.0.0.1:8090/index.html`. You can also mount local `01-splats-1.spz` + `cameras.json` directly inside **`Splat & 20-Pose Lab [B]`**.
2. **One-Command Bench Staging & Isolated 7-Pose Spark `2.4.0` Capture (`GL021-01..05`)**:
   ```bash
   node tools/stage_house_stack_and_capture.mjs \
     --atlas-zip ./ATLAS_viewfinder-2026-12-02-02-57-39.zip \
     --node-modules ./node_modules \
     --out ./captured_spark_evidence
   ```
   Copies `three@0.187.0` + `@sparkjsdev/spark@2.4.0` into `./vendor/` and untouched `01-splats-1.spz` (`d0ad5915...ffd466`) + `cameras.json` + `scene.json` into `./splats/`, then captures isolated Spark Gaussian stills at poses `01, 02, 03, 05, 08, 10, 20` with `>= 18` repeated pager settle cycles and `overlayGroup.visible = false`.
3. **Run All 26 Automated Gates**: `node tests_verify_v0_3_0.mjs` (`26/26 PASS`).

```

---
## DELIVERY_MANIFEST.md (verbatim)

```
# DELIVERY MANIFEST — PROVADIA GRAND LIBRARY SAMPLE `v0.3.0`

- **Commission**: `COMMISSION — THE GRAND LIBRARY SAMPLE. BUILD THIS ONE WORLD, WHOLE.` (`2026-12-01`)
- **Scope**: Grand Library ONLY (`WA02 / W02`) — zero extra worlds
- **Locks**: `Purchasing: CLOSED` · `Mainnet: OFF` · `Spend: $0` · `No Public Release` · `01-splats-1.spz Untouched`
- **Executed Gate Suite**: `26/26 PASS` (`tests_verify_v0_3_0.mjs`) + `check_web_app.py` (`OK: no issues found.`)

## GL021 Corrections Folded In (`01`–`05`)

1. **`GL021-01` (Nested Camera Schema & ~51.8 deg Intrinsics FOV)**: `src/gl021_atlas_schema_and_transforms.js` reads `entry.camera.extrinsics.{position, quaternion, coordinateSystem: 'rub'}` and `entry.camera.intrinsics.{fx, fy, cx, cy, width, height}`, deriving exact vertical FOV (`51.79 deg` on Pose 01, `38.72 deg` on Pose 03, `56.96 deg` on Pose 08) and rejecting flat `entry.position` / hardcoded `60 deg` fallbacks (`Gate G-09` & `Gate G-10`).
2. **`GL021-02` (Real Gaussians via Spark 2.4.0 / WebGL2 EWA Covariance — Zero `THREE.Points`)**: `0` occurrences of `THREE.Points`, `PointsMaterial`, or `gl.POINTS` anywhere in the archive (`Gate G-12`). Uses `SparkRenderer` + `SplatMesh` when staged with `./vendor/spark-2.4.0` and true EWA 2D Covariance Jacobian (`J * Sigma_3D * J^T + 0.25 * I`) elliptical Gaussian quads in standalone WebGL2.
3. **`GL021-03` (Isolated Splat-Layer Mode & Multi-Cycle Pager Settle)**: `setSplatLayerIsolated(true)` hides `100%` of procedural stations/overlays (`overlayGroup.visible = false`) and runs `>= 14–18` repeated `spark.update` + `render` settle cycles before still capture (`Gate G-16`).
4. **`GL021-04` (Co-Transformed Splat & Imported Cameras)**: `WORLD_TRANSFORMS.ROTUNDA_FIT` co-transforms both Splat and all imported camera poses with `< 1e-9 m` camera-space delta (`Gate G-17`).
5. **`GL021-05` (Self-Contained on Pinned Stack; Zero CDN `three.js`)**: `0` external CDN URLs (`Gate G-13`).

## Known Defects & Platform-Boundary Blockers Named in Plain Words

1. **Chat-to-VM `45 MiB` Sync Ceiling Blocked `viewfinder-2026-12-02-02-57-39.zip` From Entering This Build Container**: The chat platform rejected syncing `viewfinder-2026-12-02-02-57-39.zip` to the VM disk (`> 45 MiB` due to the 20 bundled 4K PNGs), while `ATLAS_Grand_Library_Guardian_CPU_Diagnostic.zip` (`2.1 MiB`) synced and was verified in full. Consequently, the 7 isolated `01-splats-1.spz` Spark stills (`poses 01, 02, 03, 05, 08, 10, 20`) could not be rendered against `01-splats-1.spz` inside this air-gapped VM turn. Re-attaching a ZIP containing **only** `splats/01-splats-1.spz` (`32,288,880` B = `30.79 MiB < 45 MiB`) + `cameras.json` + `scene.json` (without the 20 PNGs), OR running `node tools/stage_house_stack_and_capture.mjs` on the Captain's bench, produces the 7 isolated `01-splats-1.spz` stills directly from this build's renderer.
2. **Pinned Vendor Binaries (`three@0.187.0` + `@sparkjsdev/spark@2.4.0`) Staged Locally on Bench**: Because outbound `npm`/`curl` is disabled inside this build VM, `./vendor/three-0.187.0` and `./vendor/spark-2.4.0` are populated on the Captain's bench by `tools/stage_house_stack_and_capture.mjs` (or can be embedded by attaching a `~3 MiB` `vendor_spark_three.zip` in chat). Meanwhile, the built-in zero-CDN WebGL2 Elliptical Gaussian & Hall shader runs standalone today.
3. **Large Banked MP4s (`> 10 MB`) & Remaining Shelved HTML Packages**: Seven banked `< 10 MB` Library MP4s and three 4K Founder Plates were pulled from Drive and wired as real frame sequences; larger MP4s (`M1_ROAD_TO_GRAND_LIBRARY_4K`, `SOLNIK_THE_MAGICAL_WELCOME_V1`, `SOLNIK_THE_DANCING_SCROLL_V2`) and standalone HTML builds beyond `#504`/`#531` bind automatically when placed in `./films/` and `./presentations/`.

END-OF-DELIVERY

```

---
## DELIVERY_GATE_OUTPUT.txt (verbatim)

```
======================================================================
TEMPLATE 501 & GL021 MECHANICAL DELIVERY GATE — GRAND LIBRARY v0.3.0
Executed UTC: 2026-12-02T04:25:11.164766+00:00
======================================================================
[PASS] Gate Suite (tests_verify_v0_3_0.mjs): 26/26 gates passed
       - [PASS] G-01: Founder Check 1: Enter Grand Library from [3,0,4] along RUB spine -> spawn=(3.0,0.0,4.0), spineS=9.27m
       - [PASS] G-02: Founder Check 2: Freely walk, turn 360 deg, and pitch look -> turn=360.0deg, pitch=0.56rad, steps=3
       - [PASS] G-03: Founder Check 3: Solid walls, Librarian's Desk, River parapets & Mezzanine balustrades block passage -> westU=-6.98, desk=librarian_desk_of_light, river=river_of_light_parapet, mezz=mezzanine_balustrade_rail
       - [PASS] G-04: Spine River Bridge crown (+1.18m) & walkable Grand Staircase to +4.20m Mezzanine Ring -> bridgeCrownY=1.18m, stairTopY=4.20m
       - [PASS] G-05: All 423 product stations placed in strict ID order (#501 first, #501-#700 Ground, #701-#923 Mezzanine) -> total=423, first=#501, last=#923, ground=200, mezzanine=223
       - [PASS] G-06: Founder Check 5 & 6: Station #501 separates automatically on approach & reassembles on departure -> sepOnApproach=1.000, sepAfterDeparture=0.000
       - [PASS] G-07: Founder Check 4 & Build 2: Solnik starts at Rotunda Heart & flies to both Ground (#504) & Mezzanine (#750) stations -> heartS=18.5, dist504=1.15m, mezz750Y=4.20m
       - [PASS] G-08: Existing #504/#531 presentations wired & 6 Long-Wall Film Screens carry real banked MP4 frames -> filmWalls=6
       - [PASS] G-09-GL021-01A: GL021-01: Nested camera.extrinsics/intrinsics parsed accurately (Pose 01 FOV=51.79 deg, zero collapsed poses) -> pose01Fov=51.79deg, pose03Fov=38.72deg, pose08Fov=56.96deg, distinctPos=6
       - [PASS] G-10-GL021-01B: GL021-01: Legacy flat entry.position / hardcoded 60 deg fallback is strictly rejected -> rejectedFlat=true
       - [PASS] G-11-GL021-02A: GL021-02: SPZ v2 sh0 (16 + 19*N) anisotropic Gaussian covariance unpacker verified -> ver=2, unpacked=500, quatLen=2000
       - [PASS] G-12-GL021-02B: GL021-02: Zero THREE.Points / PointsMaterial / gl.POINTS anywhere in build -> pointsHits=0
       - [PASS] G-13-GL021-05: GL021-05: Zero external CDN script/module URLs anywhere in build -> cdnHits=0
       - [PASS] G-14-SCOPE: Single-World Scope: Grand Library ONLY (zero World 26 or extra worlds) -> extraWorldHits=0
       - [PASS] G-15-QUARANTINE: Zero non-cryptographic PRNG (G15) & zero reuse-gated (#523/#526/#527/#528) imports -> prng=0, gated=0
       - [PASS] G-16-GL021-03: GL021-03: Isolated Splat-Layer hides 100% of procedural geometry & runs >=14 settle cycles -> isolated=true, multiCycleSettle=true
       - [PASS] G-17-GL021-04: GL021-04: Rotunda Fit co-transforms Splat & all imported cameras with <1e-9m error -> maxCameraSpaceDeltaM=4.544e-15
       - [PASS] G-18-T03: T-03: Offline Engine refuses out-of-scope questions in plain words -> inScope=false
       - [PASS] G-19-T04: T-04: Zero-Cost Lock blocks paid models pre-network (0 calls) -> err=PAID_MODEL_REFUSED, calls=0
       - [PASS] G-20-T04B: T-04b: Explicit unlock transmits 1 authorized call -> calls=1
       - [PASS] G-21-T05-T02: T-05 mid-flight scope revocation discards response & T-02 hides key in closure -> revErr=NOT_CONFIGURED, keyHidden=true
       - [PASS] G-22-CLOSED: Purchasing CLOSED across all 423 stations -> allClosed=true
       - [PASS] G-23-LOD: Build 6: Phone (300k), Laptop (650k), Desktop (1.5M) & Low-Spec Inspection (120k) LoD tiers -> phone=300000, lowSpec=120000
       - [PASS] G-24-CINCAM531: #531 CinCamCore 30/60/120 FPS invariance (0m / 0deg delta) -> maxPosDelta=0m
       - [PASS] G-25-PERF10K: 10,000-frame (40,000-substep) 240Hz stress benchmark with 0 wall penetrations -> 10kFrames=675.05ms (67.5us/frame), inBounds=true
       - [PASS] G-26-WALKTHROUGH-TRAJ: Genuine 180-frame 240Hz walkthrough crosses Bridge, triggers #501 Surfer, flies Solnik & climbs Stairs -> endY=4.20m
[PASS] Static WebApp Audit (check_web_app.py): OK: no issues found.
[PASS] Genuine 12.0s 240Hz Engine Walkthrough MP4 Encoded: 4103590 bytes
OVERALL GATE VERDICT: PASS (26/26 GATES GREEN)
END-OF-DELIVERY

```

---
## ASSET_MANIFEST.json (verbatim)

```
{
  "package": "PROVADIA_GRAND_LIBRARY_SAMPLE_v0_3_0",
  "scope": "THE GRAND LIBRARY ALONE (WA02 / W02) \u2014 Single-World Sample",
  "purchasing": "CLOSED",
  "mainnet": "OFF",
  "targetSplatAsset": {
    "path": "splats/01-splats-1.spz",
    "expectedBytes": 32288880,
    "expectedSha256": "d0ad5915651e1c8cd892bc292e26cae9131f433cd20d04f9c996436f28ffd466",
    "untouchedLaw": "Preserved 100% untouched on bench via tools/stage_house_stack_and_capture.mjs"
  },
  "wiredHouseAssets": [
    "src/reused/05_CATALOGUE.json (423 canonical entries #501-#923 in strict ascending ID order)",
    "src/reused/listing-data-504.js (#504 Medieval Kingdom World Kit living listing data)",
    "src/reused/531.product.json + cinematic-camera-core.js (#531 Cinematic Camera Controller)",
    "src/reused/provadia-register.js (Universal Platform Register v0.1.1)",
    "src/real_library_media_bundle.js (Real keyframes from 7 banked Drive MP4s + 3 4K Founder Plates + 7 nested Guardian diagnostic camera records)"
  ],
  "quarantinedExcluded": [
    "#523",
    "#526",
    "#527",
    "#528"
  ]
}

```

---
## DEPENDENCY_LIST.json (verbatim)

```
{
  "package": "PROVADIA_GRAND_LIBRARY_SAMPLE_v0_3_0",
  "externalCdnUrls": 0,
  "pinnedLocalStack": {
    "three": "0.187.0 (staged locally to ./vendor/three-0.187.0/ via tools/stage_house_stack_and_capture.mjs)",
    "@sparkjsdev/spark": "2.4.0 (staged locally to ./vendor/spark-2.4.0/ via tools/stage_house_stack_and_capture.mjs)"
  },
  "selfContainedFallback": "Built-in zero-dependency WebGL2 EWA 2D Covariance Elliptical Gaussian & Perspective 3D Hall Shader (runs immediately in Canvas, phones, and laptops even before ./vendor/ is staged)"
}

```

---
## VERIFICATION_RESULTS_v0_3_0.json (verbatim)

```
{
  "suite": "PROVADIA Grand Library Sample v0.3.0 Verification Suite",
  "timestampUtc": "2026-12-02T04:25:02.343Z",
  "passedGates": 26,
  "totalGates": 26,
  "allPassed": true,
  "gates": [
    {
      "id": "G-01",
      "title": "Founder Check 1: Enter Grand Library from [3,0,4] along RUB spine",
      "pass": true,
      "details": "spawn=(3.0,0.0,4.0), spineS=9.27m"
    },
    {
      "id": "G-02",
      "title": "Founder Check 2: Freely walk, turn 360 deg, and pitch look",
      "pass": true,
      "details": "turn=360.0deg, pitch=0.56rad, steps=3"
    },
    {
      "id": "G-03",
      "title": "Founder Check 3: Solid walls, Librarian's Desk, River parapets & Mezzanine balustrades block passage",
      "pass": true,
      "details": "westU=-6.98, desk=librarian_desk_of_light, river=river_of_light_parapet, mezz=mezzanine_balustrade_rail"
    },
    {
      "id": "G-04",
      "title": "Spine River Bridge crown (+1.18m) & walkable Grand Staircase to +4.20m Mezzanine Ring",
      "pass": true,
      "details": "bridgeCrownY=1.18m, stairTopY=4.20m"
    },
    {
      "id": "G-05",
      "title": "All 423 product stations placed in strict ID order (#501 first, #501-#700 Ground, #701-#923 Mezzanine)",
      "pass": true,
      "details": "total=423, first=#501, last=#923, ground=200, mezzanine=223"
    },
    {
      "id": "G-06",
      "title": "Founder Check 5 & 6: Station #501 separates automatically on approach & reassembles on departure",
      "pass": true,
      "details": "sepOnApproach=1.000, sepAfterDeparture=0.000"
    },
    {
      "id": "G-07",
      "title": "Founder Check 4 & Build 2: Solnik starts at Rotunda Heart & flies to both Ground (#504) & Mezzanine (#750) stations",
      "pass": true,
      "details": "heartS=18.5, dist504=1.15m, mezz750Y=4.20m"
    },
    {
      "id": "G-08",
      "title": "Existing #504/#531 presentations wired & 6 Long-Wall Film Screens carry real banked MP4 frames",
      "pass": true,
      "details": "filmWalls=6"
    },
    {
      "id": "G-09-GL021-01A",
      "title": "GL021-01: Nested camera.extrinsics/intrinsics parsed accurately (Pose 01 FOV=51.79 deg, zero collapsed poses)",
      "pass": true,
      "details": "pose01Fov=51.79deg, pose03Fov=38.72deg, pose08Fov=56.96deg, distinctPos=6"
    },
    {
      "id": "G-10-GL021-01B",
      "title": "GL021-01: Legacy flat entry.position / hardcoded 60 deg fallback is strictly rejected",
      "pass": true,
      "details": "rejectedFlat=true"
    },
    {
      "id": "G-11-GL021-02A",
      "title": "GL021-02: SPZ v2 sh0 (16 + 19*N) anisotropic Gaussian covariance unpacker verified",
      "pass": true,
      "details": "ver=2, unpacked=500, quatLen=2000"
    },
    {
      "id": "G-12-GL021-02B",
      "title": "GL021-02: Zero THREE.Points / PointsMaterial / gl.POINTS anywhere in build",
      "pass": true,
      "details": "pointsHits=0"
    },
    {
      "id": "G-13-GL021-05",
      "title": "GL021-05: Zero external CDN script/module URLs anywhere in build",
      "pass": true,
      "details": "cdnHits=0"
    },
    {
      "id": "G-14-SCOPE",
      "title": "Single-World Scope: Grand Library ONLY (zero World 26 or extra worlds)",
      "pass": true,
      "details": "extraWorldHits=0"
    },
    {
      "id": "G-15-QUARANTINE",
      "title": "Zero non-cryptographic PRNG (G15) & zero reuse-gated (#523/#526/#527/#528) imports",
      "pass": true,
      "details": "prng=0, gated=0"
    },
    {
      "id": "G-16-GL021-03",
      "title": "GL021-03: Isolated Splat-Layer hides 100% of procedural geometry & runs >=14 settle cycles",
      "pass": true,
      "details": "isolated=true, multiCycleSettle=true"
    },
    {
      "id": "G-17-GL021-04",
      "title": "GL021-04: Rotunda Fit co-transforms Splat & all imported cameras with <1e-9m error",
      "pass": true,
      "details": "maxCameraSpaceDeltaM=4.544e-15"
    },
    {
      "id": "G-18-T03",
      "title": "T-03: Offline Engine refuses out-of-scope questions in plain words",
      "pass": true,
      "details": "inScope=false"
    },
    {
      "id": "G-19-T04",
      "title": "T-04: Zero-Cost Lock blocks paid models pre-network (0 calls)",
      "pass": true,
      "details": "err=PAID_MODEL_REFUSED, calls=0"
    },
    {
      "id": "G-20-T04B",
      "title": "T-04b: Explicit unlock transmits 1 authorized call",
      "pass": true,
      "details": "calls=1"
    },
    {
      "id": "G-21-T05-T02",
      "title": "T-05 mid-flight scope revocation discards response & T-02 hides key in closure",
      "pass": true,
      "details": "revErr=NOT_CONFIGURED, keyHidden=true"
    },
    {
      "id": "G-22-CLOSED",
      "title": "Purchasing CLOSED across all 423 stations",
      "pass": true,
      "details": "allClosed=true"
    },
    {
      "id": "G-23-LOD",
      "title": "Build 6: Phone (300k), Laptop (650k), Desktop (1.5M) & Low-Spec Inspection (120k) LoD tiers",
      "pass": true,
      "details": "phone=300000, lowSpec=120000"
    },
    {
      "id": "G-24-CINCAM531",
      "title": "#531 CinCamCore 30/60/120 FPS invariance (0m / 0deg delta)",
      "pass": true,
      "details": "maxPosDelta=0m"
    },
    {
      "id": "G-25-PERF10K",
      "title": "10,000-frame (40,000-substep) 240Hz stress benchmark with 0 wall penetrations",
      "pass": true,
      "details": "10kFrames=675.05ms (67.5us/frame), inBounds=true"
    },
    {
      "id": "G-26-WALKTHROUGH-TRAJ",
      "title": "Genuine 180-frame 240Hz walkthrough crosses Bridge, triggers #501 Surfer, flies Solnik & climbs Stairs",
      "pass": true,
      "details": "endY=4.20m"
    }
  ]
}

```

---
## SHA256SUMS (verbatim)

```
58f630fe97cb78ed2cea2f89febcfaafb5fffa78184303d5e18baaf0abc48774  ASSET_MANIFEST.json
3cd60cebf2f98bc210d44d562fe514ecbc8a51fc28fd114d94f1fb56d2742389  DELIVERY_GATE_OUTPUT.txt
83ae94a03ad3ea246f3bae8ff1868e015aeace554b54c4601de5c95250f5006b  DELIVERY_MANIFEST.md
428957bc465bf596c2cb62d43690ddca93317c7b7291a4a6b06491ba83d41e99  DEPENDENCY_LIST.json
a34c574011aa1876690e9b26f37238691dfa7b003910f525f644821c2bc72d68  GRAND_LIBRARY_SAMPLE_v0_3_0_WALKTHROUGH.mp4
816897a659e558383a1e2dc340164bbf1a923b63de9b4bb63a6e6c17d65007c3  README.md
040229df30595fbe091325a6f3bc6f788ad2e602bc733e161d289a933709600d  VERIFICATION_RESULTS_v0_3_0.json
ced26f6a9e6051a8baa359ab49406e1b1fcc3f315d72e10d9c8e75e1cf9298bd  index.html
f9d8385e5ba313049fd44c3f3784fcd13e4ab68666ead2d84567c6d921e3f536  serve_local.py
d7bb56b925f569b2f39ca81813b78da30dfcbe385b879e9c7dbe8afb05851814  src/catalogue_423_bundle.js
3339e9f1c1555879ba5fc498abda6ad3f8ee583af3927ea9768ca6fa40e7ea7e  src/gl021_atlas_schema_and_transforms.js
2a0de9b3da838e6e53d2021e5d5cd2905b9876dd6245adaa38258982a5ce9514  src/grand_library_v0_3_0_app.js
6c16cb15dec9e85d940f71eef7ddb048952e0d6b4e21ad2e2bd26aa9218eca6b  src/grand_library_v0_3_0_spark_and_webgl2.js
b10d4ec6dcc485d7957b59e013ad12e918c021daf71f04f9fbd5ad7bae0fbbd7  src/grand_library_v0_3_0_world.js
7703b55d96b00059f9a8a0578925e9aa5ff8af50e0ea4ef02c3deb0350a73984  src/real_library_media_bundle.js
9631e6399faf1778c3594f86690b6cd905d9ebe47f885e900c3400299b810e60  src/reused/05_CATALOGUE.json
4bf8b267fe214b2e5d63705e1568880db3f5ca19b45ef931d5d5f46001695fd7  src/reused/531.product.json
fd5066e692642a6e2b6ef0668fdf67d46b6c38c6fe55d6345cf90d70cfe06796  src/reused/camera-system.config.js
046a98078237f9a0147d43ffd387261c49e2560cc2d53ba2b0667a08192c96f8  src/reused/cincam-identity-qr.js
0a1f69d6ed592988fcf7b8b6933f862d47204062ca99ccb10e3fc575099191ef  src/reused/cinematic-camera-core.js
62ed9c1a7e80338eddf4e6242cc6019b95a92306ea765fed7f7401e7cc7db6fa  src/reused/listing-data-504.js
359e536013489563f20f9d1fd8a09e4225eda51e9a52f7d770669ba8bfdb099c  src/reused/provadia-register.js
cefa75a0e109badeb46825295a46d7b6e1369576d48a3040ede35c19a221dc4b  src/template_501_conduit.js
25050df9fb92b11d081e417b464dd089037e90c218f125e51a0669d3e612e869  standalone/provadia_grand_library_sample_v0_3_0.html
387abc4055813f22f046cf34181e3528b1823393176c0674f725404ddcb27d22  tests_verify_v0_3_0.mjs
135bc57a9b8be4440be40f52dbd6378cbd74a0648f165ddf8d463300fcf1febb  tools/stage_house_stack_and_capture.mjs

```
