# PROVADIA_542_CHARACTER_CUSTOMIZATION_UI_ASSETS_v1_0_1.zip — Partner Delivery Transcription

Verbatim key-text transcription by the Partner Outbox Watch, 2026-12-01. Binary members (.glb, .png, .mp4) cannot be transcribed as text; their SHA-256 digests are in the SHA256SUMS section below, verified by the watch. Source code members were read in full by the watch (code read, NOT executed).

- Drive file id: 1NX4TY7eA7tyUKfqbpBTVT6RrEVOELLlF
- Landed (Drive createdTime): 2026-12-01T15:16:21.525Z (09:16:21 CT)
- ZIP size: 20,054,336 bytes · sha256: 5e8d244e475312b2712692a5072eae13e28c6670a0137175e031e855fd676748
- Members: 45 · SHA256SUMS verified by watch: 44/44 OK, 0 bad, 0 missing
- Walkthrough verified by watch (ffprobe): media/walkthrough.mp4 = 42.000 s, 960x540, 30 fps, 1260 frames, mpeg4 — matches MANIFEST/SPEC claims exactly

## WATCH FLAGS

1. Outer filename says v1_0_1, but no internal document carries a version string (docs state Build Date 2026-12-01, State CANDIDATE); the same pattern the watch flagged on #531 v1_0_1.
2. MANIFEST.txt printed sizes are stale for two files: src/layer2_engine.js printed 18,796 B vs actual 20,425 B; src/verification_suite.js printed 10,340 B vs actual 11,557 B. All other printed sizes match. SHA256SUMS matches the actual files (44/44), so package integrity is internally consistent — the manifest text, not the files, is out of date for those two entries.
3. The package contains no still screenshot/evidence plates — visual media is the walkthrough film (42.000 s) plus QR code media (media/qr_code.png / .svg) only.
4. No PCN id is cited in any text member of the package.

## MANIFEST.txt (verbatim)

```
PROVADIA DELIVERY MANIFEST
========================================================================
Product Number:          #542
Product Name:            CHARACTER CUSTOMIZATION UI + ASSETS
Catalogue / Sector:      Catalogue A1 · Sector D
State:                   CANDIDATE
Purchasing:              CLOSED
Price (On Its Face):     $149.00 USD
Build Date:              2026-12-01
Modular GLB Parts:       17 (19,975 verts, 35,576 tris)
Stylized Textures:       11 (512x512 PNG)
Default Assembled:       6,268 verts, 11,172 tris
Combination Space:       576 raw / 396 valid / 180 refused
Walkthrough Film:        media/walkthrough.mp4 (42.000 s, 1260 frames @ 30.0 FPS)
QR Code:                 media/qr_code.png & media/qr_code.svg (ISO 18004 V6-M, verified scan)
Integrity Note:          SHA256SUMS covers every delivered file (corruption detection only; not authentication).
========================================================================
DELIVERED FILES:
  assets/bundle/parts_bundle.js                      4,410,660 B
  assets/parts/acc_beret.glb                           221,484 B
  assets/parts/acc_scarf.glb                           228,496 B
  assets/parts/acc_visor_glasses.glb                   446,792 B
  assets/parts/body_athletic.glb                       115,772 B
  assets/parts/body_broad.glb                          115,760 B
  assets/parts/body_slender.glb                        115,768 B
  assets/parts/face_angular.glb                        127,736 B
  assets/parts/face_classic.glb                        124,028 B
  assets/parts/face_youthful.glb                       132,772 B
  assets/parts/hair_bob.glb                            124,284 B
  assets/parts/hair_buns.glb                           130,560 B
  assets/parts/hair_undercut.glb                       113,928 B
  assets/parts/hair_waves.glb                          148,100 B
  assets/parts/outfit_atelier_coat.glb                 280,500 B
  assets/parts/outfit_corset_vest.glb                  266,692 B
  assets/parts/outfit_draped_tunic.glb                 228,000 B
  assets/parts/outfit_street_bomber.glb                231,180 B
  assets/presets/default_combinations.json               3,171 B
  assets/textures/tex_accessory_knit.png               212,147 B
  assets/textures/tex_body_skin.png                     61,803 B
  assets/textures/tex_face_angular.png                  55,125 B
  assets/textures/tex_face_classic.png                  51,421 B
  assets/textures/tex_face_youthful.png                 60,160 B
  assets/textures/tex_hair_strands.png                  77,066 B
  assets/textures/tex_outfit_atelier.png               203,469 B
  assets/textures/tex_outfit_bomber.png                159,627 B
  assets/textures/tex_outfit_corset.png                204,846 B
  assets/textures/tex_outfit_tunic.png                 183,948 B
  assets/textures/tex_studio_floor.png                 145,079 B
  buyer_template.html                                    6,694 B
  docs/LICENCE.md                                        1,803 B
  docs/README.md                                         3,916 B
  docs/SPEC.md                                           7,192 B
  media/qr_code.png                                      2,483 B
  media/qr_code.svg                                     34,795 B
  media/walkthrough.mp4                             14,034,370 B
  src/layer1_assets.js                                  15,413 B
  src/layer2_engine.js                                  18,796 B
  src/layer3_renderer.js                                22,322 B
  src/layer4_studio_ui.js                               15,813 B
  src/verification_suite.js                             10,340 B
  workbench.html                                        17,861 B
  MANIFEST.txt                                      (this delivery manifest)
  SHA256SUMS                                        (SHA-256 digest list covering every file)
========================================================================
END-OF-DELIVERY
```

## docs/README.md (verbatim)

```
# PROVADIA #542 — CHARACTER CUSTOMIZATION UI + ASSETS

- **Product Number:** `#542`
- **Product Name:** `CHARACTER CUSTOMIZATION UI + ASSETS`
- **Catalogue / Sector:** `Catalogue A1 · Sector D`
- **Lifecycle State:** `CANDIDATE` (promoted from `RESEARCHED` upon delivery)
- **Purchasing Status:** `CLOSED`
- **Price (On Its Face):** `$149.00 USD`
- **Build Date:** `2026-12-01`

## Overview

PROVADIA `#542` is a complete, fully offline stylized character customization studio and modular glTF 2.0 (`.glb`) asset package. Opening `workbench.html` launches an interactive lit fitting-room studio where buyers customize body archetypes, sculpted faces, modular hairstyles, multi-material outfits, accessories, and six live PBR colour channels, inspect the four-layer separation presentation, save and reload fail-closed JSON snapshots, run the 11-check live verification suite, and export the assembled character as a standalone binary `.glb` file.

## Quick Start (100% Offline)

1. Extract this archive to any local directory.
2. Open `workbench.html` directly in any modern browser (supports `file://` with zero external requests and zero server setup).
3. Use the **Layer Separation** slider or **Play Separation Reveal** button to inspect how modular `.glb` assets separate cleanly along shared attachment sockets.
4. Customize **Body**, **Face**, **Hair**, **Outfit**, **Accessory**, and **PBR Colour Channels**; attempt an incompatible combination (such as *High-Collar Atelier Trench* + *Long Flowing Waves*) to observe fail-closed refusal before state mutation.
5. Click **Export Finished Character (.GLB)** to download a freshly serialized standalone binary glTF 2.0 snapshot, or open `buyer_template.html` for a minimal drop-in integration example.

## Measured Build Figures

| Metric | Measured Value |
| :--- | ---: |
| Modular glTF 2.0 Parts (`.glb`) | `17` |
| Stylized Texture Maps (`512x512` PNG) | `11` |
| Shared Attachment Sockets | `7` |
| Catalog Total Vertices | `19,975` |
| Catalog Total Triangles | `35,576` |
| Catalog Total `.glb` Binary Bytes | `3,151,852` |
| Default Assembled Character Vertices | `6,268` |
| Default Assembled Character Triangles | `11,172` |
| Total Raw Slot Combinations (`3 x 3 x 4 x 4 x 4`) | `576` |
| Valid Combinations | `396` |
| Refused Combinations (Fail-Closed) | `180` |
| Incompatibility Rules | `5` |
| Live PBR Colour Channels | `6` |
| Walkthrough Film Duration (`media/walkthrough.mp4`) | `42.000 s` (`1260` frames @ `30.0` FPS) |

## Four-Layer Separation Architecture

1. **Layer 1 (`src/layer1_assets.js` + `assets/`):** Immutable modular glTF 2.0 `.glb` assets, `512x512` stylized PNG textures, 7 shared attachment sockets, binary `.glb` parser, and standalone binary `.glb` snapshot exporter.
2. **Layer 2 (`src/layer2_engine.js`):** Fail-closed validation engine, CSPRNG-only RFC 4122 v4 unique ID generator (throws `CSPRNG_UNAVAILABLE` if cryptographic randomness is absent; zero non-cryptographic fallback), synchronous FIPS 180-4 SHA-256 integrity hashing, and deterministic 120 Hz fixed-step simulation clock.
3. **Layer 3 (`src/layer3_renderer.js`):** Lit architectural fitting-room WebGL PBR renderer with three-point studio lighting, interactive exploded layer-separation stage, socket tether overlay, and automatic latched-input clearing on focus or visibility loss.
4. **Layer 4 (`src/layer4_studio_ui.js`, `workbench.html`, `buyer_template.html`):** Text-safe buyer customization interface (`textContent` only, never HTML injection), deep-copy snapshot serialization, and integrated live verification deck (`src/verification_suite.js`).

## Integrity & Snapshot Notice

SHA-256 checksums in `SHA256SUMS` and exported character snapshots detect accidental corruption only; a checksum is not cryptographic authentication. All JSON and `.glb` exports are freshly serialized deep copies and never expose live internal state references.
```

## docs/SPEC.md (verbatim)

```
# PROVADIA #542 — TECHNICAL SPECIFICATION

**Product:** `#542 · CHARACTER CUSTOMIZATION UI + ASSETS`  
**Catalogue / Sector:** `Catalogue A1 · Sector D` · **State:** `CANDIDATE` · **Purchasing:** `CLOSED` · **Price:** `$149.00 USD`  
**Build Date:** `2026-12-01`

## 1. Shared Attachment Socket Rig (Y-Up, Right-Handed Meters)

All 17 modular glTF 2.0 `.glb` parts share a unified anatomical coordinate space and attach cleanly to 7 canonical sockets:

| Socket Name | Position `[X, Y, Z]` (m) | Bound Slots |
| :--- | :--- | :--- |
| `socket_root` | `[0.000, 0.000, 0.000]` | Body frames (`body_*`) |
| `socket_feet` | `[0.000, 0.000, 0.000]` | Footwear / turntable contact plane |
| `socket_pelvis` | `[0.000, 0.920, 0.000]` | Lower-body trouser & hip rig |
| `socket_torso` | `[0.000, 1.180, 0.000]` | Multi-material outfits (`outfit_*`) |
| `socket_neck` | `[0.000, 1.435, 0.004]` | Sculpted faces (`face_*`), neck scarf (`acc_scarf`) |
| `socket_crown` | `[0.000, 1.625, -0.004]` | Modular hairstyles (`hair_*`), wool beret (`acc_beret`) |
| `socket_eyes` | `[0.000, 1.545, 0.098]` | Rimless glasses (`acc_visor_glasses`) |

## 2. Modular Asset Catalog (Measured Binary Counts)

Every count below is measured directly from the delivered binary `.glb` accessors and verified at runtime by `src/verification_suite.js`:

| Part ID | Slot | Label | Attach Socket | Vertices | Triangles | Binary Size (Bytes) |
| :--- | :--- | :--- | :--- | ---: | ---: | ---: |
| `body_athletic` | `body` | Athletic Frame | `socket_root` | 1,203 | 2,232 | 115,772 |
| `body_slender` | `body` | Slender Frame | `socket_root` | 1,203 | 2,232 | 115,768 |
| `body_broad` | `body` | Broad Frame | `socket_root` | 1,203 | 2,232 | 115,760 |
| `face_classic` | `face` | Classic Stylized | `socket_neck` | 1,608 | 3,024 | 124,028 |
| `face_angular` | `face` | Angular Editorial | `socket_neck` | 1,608 | 3,024 | 127,736 |
| `face_youthful` | `face` | Soft Rounded | `socket_neck` | 1,608 | 3,024 | 132,772 |
| `hair_bob` | `hair` | Layered Studio Bob | `socket_crown` | 1,064 | 1,848 | 124,284 |
| `hair_waves` | `hair` | Long Flowing Waves | `socket_crown` | 1,622 | 2,840 | 148,100 |
| `hair_undercut` | `hair` | Textured Swept Quiff | `socket_crown` | 818 | 1,432 | 113,928 |
| `hair_buns` | `hair` | High Double Buns + Bangs | `socket_crown` | 1,209 | 2,120 | 130,560 |
| `outfit_atelier_coat` | `outfit` | High-Collar Atelier Trench | `socket_torso` | 1,730 | 2,944 | 280,500 |
| `outfit_corset_vest` | `outfit` | Tailored Corset & Pleated Trousers | `socket_torso` | 1,376 | 2,304 | 266,692 |
| `outfit_street_bomber` | `outfit` | Studio Utility Bomber Set | `socket_torso` | 1,610 | 2,672 | 231,180 |
| `outfit_draped_tunic` | `outfit` | Draped Silk Tunic & Wide Culottes | `socket_torso` | 947 | 1,624 | 228,000 |
| `acc_beret` | `accessory` | Sculpted Wool Beret | `socket_crown` | 171 | 296 | 221,484 |
| `acc_visor_glasses` | `accessory` | Studio Rimless Glasses | `socket_eyes` | 663 | 1,124 | 446,792 |
| `acc_scarf` | `accessory` | Knit Draped Scarf | `socket_neck` | 332 | 604 | 228,496 |
| **TOTAL** | **5 slots** | **17 modular parts** | **7 sockets** | **19,975** | **35,576** | **3,151,852** |

- **Default Assembled Character** (`body_athletic`, `face_classic`, `hair_bob`, `outfit_atelier_coat`, `acc_visor_glasses`): **6,268 vertices**, **11,172 triangles**.
- **Texture Atlas Set (11 files, all `512x512` RGB PNG):** `tex_body_skin.png`, `tex_face_classic.png`, `tex_face_angular.png`, `tex_face_youthful.png`, `tex_hair_strands.png`, `tex_outfit_atelier.png`, `tex_outfit_corset.png`, `tex_outfit_bomber.png`, `tex_outfit_tunic.png`, `tex_accessory_knit.png`, `tex_studio_floor.png`.

## 3. Fail-Closed Incompatibility Ruleset

Across `3 x 3 x 4 x 4 x 4 = 576` raw combinations, **396** are valid and **180** are refused fail-closed before any state mutation:

| Rule ID | Conflicting Pair | Refusal Code | Refused Combos | Physical Reason |
| :--- | :--- | :--- | ---: | :--- |
| `RULE_COLLAR_WAVES` | `outfit_atelier_coat` + `hair_waves` | `COLLAR_STRAND_COLLISION` | 36 | Collar-strand intersection: High-Collar Atelier Trench (+14.2 cm storm collar above socket_neck) collides with Long Flowing Waves back cascade. |
| `RULE_CORSET_BROAD` | `outfit_corset_vest` + `body_broad` | `TORSO_ENVELOPE_EXCEEDED` | 48 | Torso rig clearance exceeded: Tailored Corset & Pleated Trousers is graded for Athletic and Slender chest envelopes (max 1.04x); Broad Frame exceeds seam tolerance (1.16x). |
| `RULE_BERET_BUNS` | `acc_beret` + `hair_buns` | `CROWN_VOLUME_COLLISION` | 36 | Crown volume collision: Sculpted Wool Beret cavity conflicts with High Double Buns (+11.8 cm above socket_crown). |
| `RULE_SCARF_TRENCH` | `acc_scarf` + `outfit_atelier_coat` | `NECKLINE_OVERLAP` | 36 | Neckline overlap: Knit Draped Scarf occupies the same socket_neck envelope as High-Collar Atelier Trench storm collar. |
| `RULE_SCARF_TUNIC` | `acc_scarf` + `outfit_draped_tunic` | `ASYMMETRIC_DRAPE_CLASH` | 36 | Asymmetric drape clash: Knit Draped Scarf obstructs the left-shoulder cowl line of Draped Silk Tunic & Wide Culottes. |

## 4. Frame-Rate Determinism Proof (30 / 60 / 120 FPS)

Layer 2 runs an integer fixed-step accumulator (`1,200` units/second, fixed step `10` units = `120 Hz`). Over `5.0` simulated seconds (`600` fixed ticks), 30, 60, and 120 FPS produce identical floating-point states (`maxAbsDiff = 0.0`):

| Frame Rate | Frames | Fixed Ticks | `turntableRad` | `separationFactor` | `breathOffsetM` |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 30 FPS | 150 | 600 | `3.14159265359` | `0.904472354593` | `-0.003464101615` |
| 60 FPS | 300 | 600 | `3.14159265359` | `0.904472354593` | `-0.003464101615` |
| 120 FPS | 600 | 600 | `3.14159265359` | `0.904472354593` | `-0.003464101615` |

## 5. Standing-Law Engineering Contracts

- **CSPRNG-Only Unique IDs:** `Layer2Engine.generateUniqueId(prefix)` invokes `crypto.getRandomValues(new Uint8Array(16))` exclusively. If the cryptographic source is absent or fails, execution throws `CSPRNG_UNAVAILABLE` with zero fallback.
- **Input Safety:** `Layer3Renderer` binds `window.blur`, `document.visibilitychange`, `pointerup`, and `pointercancel` to `clearLatchedInput()`, immediately releasing pointer drag and keyboard latches.
- **Text Safety:** All dynamic strings render via DOM `textContent` and never via HTML parsing.
- **Snapshot Isolation & Checksum Scope:** Exported JSON and `.glb` outputs are freshly serialized deep copies. SHA-256 digests verify accidental corruption only and are not cryptographic authentication.
- **Zero Network Footprint:** All 17 `.glb` binaries, 11 PNG textures, QR media, and scripts run offline with zero external requests.

## 6. Media & QR Verification

- **Walkthrough Film:** `media/walkthrough.mp4` — `960x540`, `30.0` FPS, `1,260` frames, exact duration `42.000` seconds (MP4 `mvhd` timescale `1000`, duration `42000`).
- **Scannable QR Code:** `media/qr_code.png` (`490x490` px) and `media/qr_code.svg` — ISO/IEC 18004 Version `6-M` (`41x41` modules, Mask `6`), verified exact decode:
  `PROVADIA|#542|CHARACTER CUSTOMIZATION UI + ASSETS|CAT-A1|SEC-D|CANDIDATE|CLOSED|$149.00 USD|2026-12-01`
```

## docs/LICENCE.md (verbatim)

```
# PROVADIA COMMERCIAL EVALUATION & CANDIDATE LICENCE

**Product:** `#542 · CHARACTER CUSTOMIZATION UI + ASSETS`  
**Catalogue:** `Catalogue A1 · Sector D`  
**State:** `CANDIDATE`  
**Purchasing Status:** `CLOSED`  
**Listed Face Price:** `$149.00 USD`  
**Effective Date:** `2026-12-01`

## 1. Status & Bench Review Grant

This package is delivered in **CANDIDATE** state with purchasing **CLOSED**. Upon receipt, the PROVADIA Captain and authorized bench engineers are granted full rights to inspect, execute, audit, verify, patch code defects, and shelve this build as a `CANDIDATE` product at its stated face price of `$149.00 USD`.

## 2. Commercial Buyer Rights (Effective Upon Purchasing Opening)

When purchasing is opened by PROVADIA and a commercial licence is purchased at `$149.00 USD`:

1. **Permitted Use:** Buyers receive a non-exclusive, perpetual, worldwide commercial licence to embed the customization UI (`src/`, `buyer_template.html`), modular 3D assets (`assets/parts/*.glb`), textures (`assets/textures/*.png`), and exported customized `.glb` characters in games, interactive studios, film/video pipelines, and commercial software products.
2. **Modification:** Buyers may modify source code, textures, shaders, part catalogs, and validation rules for integration into their own products.
3. **Restrictions:** Buyers may not resell, redistribute, or sublicense the raw standalone asset pack or workbench as a competing stock asset bundle or template marketplace item.

## 3. Warranty & Integrity Disclaimer

All checksums (`SHA256SUMS` and snapshot digests) are provided solely to detect accidental file or data corruption and do not constitute cryptographic authentication or digital signatures. Software and assets are provided "AS IS" for bench verification and integration.
```

## assets/presets/default_combinations.json (verbatim)

```
{
  "productNumber": "#542",
  "presets": [
    {
      "snapshotId": "SNAP-1f60f521-d550-4513-a915-3c49ab43cc55",
      "productNumber": "#542",
      "schemaVersion": "1.0.0",
      "characterName": "Atelier Default",
      "parts": {
        "body": "body_athletic",
        "face": "face_classic",
        "hair": "hair_bob",
        "outfit": "outfit_atelier_coat",
        "accessory": "acc_visor_glasses"
      },
      "colours": {
        "skin": "#F0C9B2",
        "eyes": "#4A8BA8",
        "hair": "#3D2B24",
        "primary": "#2C4257",
        "secondary": "#D8CFC2",
        "accent": "#C89B54"
      },
      "checksumNote": "SHA-256 checksum detects accidental corruption only; it is not cryptographic authentication.",
      "sha256": "6a209bbd8103bb5ae38ce110c6abc957acaf6d69818320cfbb64c755e2eeba85"
    },
    {
      "snapshotId": "SNAP-0ded8e4b-1a98-4c5c-96a6-a79a9e6c4fa6",
      "productNumber": "#542",
      "schemaVersion": "1.0.0",
      "characterName": "Editorial Corset",
      "parts": {
        "body": "body_slender",
        "face": "face_angular",
        "hair": "hair_bob",
        "outfit": "outfit_corset_vest",
        "accessory": "acc_beret"
      },
      "colours": {
        "skin": "#C68E68",
        "eyes": "#3C8C68",
        "hair": "#241C1E",
        "primary": "#6E2E3A",
        "secondary": "#E5DDD0",
        "accent": "#D4AF5A"
      },
      "checksumNote": "SHA-256 checksum detects accidental corruption only; it is not cryptographic authentication.",
      "sha256": "53e90786cd7b889d4c21c2d46a4509737bbb31286575381645fa62906a98400e"
    },
    {
      "snapshotId": "SNAP-66e3e231-ff6e-438b-8c70-4e341266b70a",
      "productNumber": "#542",
      "schemaVersion": "1.0.0",
      "characterName": "Studio Streetwear",
      "parts": {
        "body": "body_broad",
        "face": "face_angular",
        "hair": "hair_undercut",
        "outfit": "outfit_street_bomber",
        "accessory": "acc_scarf"
      },
      "colours": {
        "skin": "#8C5A3C",
        "eyes": "#B88438",
        "hair": "#1C1B22",
        "primary": "#2D5248",
        "secondary": "#C9BEB0",
        "accent": "#D6B06C"
      },
      "checksumNote": "SHA-256 checksum detects accidental corruption only; it is not cryptographic authentication.",
      "sha256": "179bace58f67f00a97d90441250603a718ce411f537ff0cb196b4973ab9c041f"
    },
    {
      "snapshotId": "SNAP-e2132a23-e885-4cf1-b9fc-589876e0478d",
      "productNumber": "#542",
      "schemaVersion": "1.0.0",
      "characterName": "Silk Pavilion",
      "parts": {
        "body": "body_slender",
        "face": "face_youthful",
        "hair": "hair_buns",
        "outfit": "outfit_draped_tunic",
        "accessory": "acc_visor_glasses"
      },
      "colours": {
        "skin": "#E6B99E",
        "eyes": "#6A5A9E",
        "hair": "#7B3A2A",
        "primary": "#4A3E68",
        "secondary": "#EFE6D8",
        "accent": "#D6A85C"
      },
      "checksumNote": "SHA-256 checksum detects accidental corruption only; it is not cryptographic authentication.",
      "sha256": "2c2c68bb521eb2e79748d82e9357635d3cc11162a71d876e668de11902a5758b"
    }
  ]
}
```

## SHA256SUMS (verbatim)

```
cef1ab790f7127ba07abe63b15744d851c1cfffb6a6b2327def3e5f55e5dd6a6  MANIFEST.txt
c510e852e06cdc2473b84a12b5743bc33df89d110997cb02b04d856aada272ef  assets/bundle/parts_bundle.js
f25dfddafcc7e21896c6f9aaf9ab2e6045c53315314e962ee19ec6195d0e953d  assets/parts/acc_beret.glb
36bc267ae1ba389301ee6c106882db9b7d502ec1d63534b2aaa72a1541e714b6  assets/parts/acc_scarf.glb
c8b7c92169f70bb618f3f173c8455b04863121c1cd5cce723ee2a9b9af805557  assets/parts/acc_visor_glasses.glb
c6f2616efca748736a92316246f93f94958baf6ad24e80772b79424f260ec93e  assets/parts/body_athletic.glb
33bdb0255757efd1a512135761ff68e673798730c8da7be33066a6e7510d3af7  assets/parts/body_broad.glb
a91565ad84736a580b9e280d68666c97c656125c385fc9fd4150700361b93cf2  assets/parts/body_slender.glb
b159247cd1e52145a11f77bf782cdecfcbfd446c9a63a14732a475cdecc0e400  assets/parts/face_angular.glb
247a8a4401e0577e2c63c6d307b52508e8a88507206ee0b1bb7e5e198ee299b4  assets/parts/face_classic.glb
565245c2e80e078b474aec9d6274a16d9f2f5725ba0c8234e89509b3619dc774  assets/parts/face_youthful.glb
a2d71b0034139f0ce4030cb5adfee3b34c72d2d9dac314292ee51d1f2ee2b672  assets/parts/hair_bob.glb
3b19c359a9d52ca8f2a09f0d9065d2071af93dcce2d36eecd11fcffc1a05fd31  assets/parts/hair_buns.glb
6a3208b2db7096fdec1c66dd032693f229583b88ee797c26ee9008a4040d66c7  assets/parts/hair_undercut.glb
ca44f78c0a26b54b8285d33a581a761622cb7193b8e15e4e7588078ced542ed6  assets/parts/hair_waves.glb
ba1760fc2173897e87f66221b9fa59f90f9ad26b95e5ee23797f8c292804e7b8  assets/parts/outfit_atelier_coat.glb
a8314bba42010bae60c984d5327835e4d71b7dc10c7f137e23e60a56b240da24  assets/parts/outfit_corset_vest.glb
497edd5cf9813eae7cc7928a329dc4deda6d2001d035ce27f3f5d874c2181ba7  assets/parts/outfit_draped_tunic.glb
843c47533e553a8291e2ba2a3e8436a223bf4e9bce08afc1b40dd25991afa628  assets/parts/outfit_street_bomber.glb
543ea71c8b768494cf639971f259d108c23939e84ddf7242cae1c25b0b51fb7c  assets/presets/default_combinations.json
c2e15ef85dcb9bfbfd2f0edfcbec86f66cf4fe9f203378b58d587f21fbf7b70b  assets/textures/tex_accessory_knit.png
434722ad08b4894de52ec06b8462b4da12bae39a27c86996d9c81aa2cca4a948  assets/textures/tex_body_skin.png
4a6959814bafdd5602a81907fa63f954319a77370cc3f7b506e3364769a23380  assets/textures/tex_face_angular.png
955bc65a7fc2397c75dbd242a9cac71d1ff8d9b276f06ca5ae081e5f2b4778ae  assets/textures/tex_face_classic.png
cd1485197c3797b6358744332a06054746ebbc7ccb700c848719621bb0d64530  assets/textures/tex_face_youthful.png
8224217f9a306d9e31e1edea41287c7785cd35151934dae01148f93eb29eee23  assets/textures/tex_hair_strands.png
8029adc0059d5a5afd480e0430ab6fac2893abe1ff234bfdcbf5feee2489970b  assets/textures/tex_outfit_atelier.png
72e3bdf28caf50593bfcc2a5a28aa42f05526a5be78381ade7b79a398c1e3d63  assets/textures/tex_outfit_bomber.png
787e9480ef14a548801ce082a73d1313334289729f3850e69055095c20442986  assets/textures/tex_outfit_corset.png
fd0eb8e910a48df972712bff34e10d3724c3aac563ca70dffff60b9315a83401  assets/textures/tex_outfit_tunic.png
65323bac3ba4c6216b9c2f2eb3e70519f09fa74a1dc9c01f557089b591d1cbfe  assets/textures/tex_studio_floor.png
d1d1c71447c268415f1768a7af7e9d4c4ed693b3fb32300fe6fbc7ad18e33b0e  buyer_template.html
a8fde9a42974414c70354b07963c528c3526e74870d47c8d156452c6c19410cf  docs/LICENCE.md
c8d766e18aae41b9d8b9e5ea055d0cc7cdbea712c31cbad6811655968f81946c  docs/README.md
99eebf762835b2cfd30de43b6060e0701bb5e62ad83a2a47f0fa4e397b1be7ce  docs/SPEC.md
41ad63473759c7e7a48a69c22ceb764d03aa12d086cea69d0b33ef434afbb515  media/qr_code.png
e05a587395169970a1a5bf8b5df0527f61bb23a4a21e0a8fe76ffa77aa869b19  media/qr_code.svg
57639c5c443a69b1cb3d0ee1eebebe99f3cc35b22d8c7ddd9206b23da5866462  media/walkthrough.mp4
d43d157c32a9228ccdd30a0e7bfc0ec47e735070d98f642c4512bd838e0eb7b2  src/layer1_assets.js
544d8471e4919d5371d04aa28b1d1950c57234334180994ad18212a789bcd68f  src/layer2_engine.js
efd9fd83ad803de4edbe0ed5fd484740298442936502f3115e083668a99fbd25  src/layer3_renderer.js
6dd94e94d0ca16eaa5177d78f7556fa2a6bc220a327b3f4e24e0d0fda1258d89  src/layer4_studio_ui.js
2b91e2ac150c8c893398f8862bcb4b9fd1169f914e52258bce6b6eededd450fe  src/verification_suite.js
1ffbb3dbaa67474da2c366bf6568ead3578b36970d255d766ac962baebf157b4  workbench.html
```

## Source members read in full by the watch (code read, NOT executed)

- src/layer1_assets.js (15,413 B) — Layer 1: immutable modular asset registry, glTF 2.0 binary parser & snapshot GLB exporter
- src/layer2_engine.js (20,425 B) — Layer 2: fail-closed validation engine, CSPRNG-only IDs (throws CSPRNG_UNAVAILABLE), SHA-256, 120 Hz fixed-step clock
- src/layer3_renderer.js (22,322 B) — Layer 3: lit fitting-room WebGL renderer, layer-separation stage, fail-safe latched-input clearing
- src/layer4_studio_ui.js (15,813 B) — Layer 4: buyer-facing customization studio UI, save/load, GLB export, verification deck
- src/verification_suite.js (11,557 B) — in-page verification suite, 11 automated standing-law checks (FIGURES_LAW, VALIDATION_RULES, VALIDATION_CHECKSUM, CSPRNG_IDS, FRAME_RATE_LAW, LAYER_ARCHITECTURE, GLB_EXPORT, SNAPSHOT_ISOLATION, INPUT_LAW, TEXT_SAFETY, OFFLINE_ZERO_NET)
- workbench.html (17,861 B) — title: 'PROVADIA #542 · CHARACTER CUSTOMIZATION UI + ASSETS ($149.00 USD)'
- buyer_template.html (6,694 B) — title: 'PROVADIA #542 · Buyer Integration Template ($149.00 USD)'
- assets/bundle/parts_bundle.js (4,410,660 B) — Layer 1 offline binary asset bundle, header states byte-identical to assets/parts/*.glb
- media/qr_code.svg (34,795 B) — QR per SPEC §6, decode claimed: PROVADIA|#542|CHARACTER CUSTOMIZATION UI + ASSETS|CAT-A1|SEC-D|CANDIDATE|CLOSED|$149.00 USD|2026-12-01
