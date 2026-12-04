# #595 FILM RE-RENDER SPECIMEN — RESULT: BLOCKED (two product-level blockers, precisely named)

Date: 2026-12-04 · Bench: captain's VM · Subject: `595-corrected-v1` (canonical Solnik integrated, v1.0.1)
Mandate: Founder's Final Completion Order §§2–3 — determine BY DOING whether this bench can re-render the
corrected scene into a compliant film (3840×2160 · 24 fps · 42.000 s / 1008 frames · audio stream passing
the house sound gate, peak above −30 dB), and produce it if possible.

## VERDICT

**A compliant film CANNOT be produced from the corrected package as it stands.** Not because the bench
cannot render — the render pipeline works and is proven below — but because of two defects in the product
itself. Both are named, measured, and evidenced. Nothing in this report is a claim without a measurement
behind it. The corrected package was NOT modified by this specimen (this report file is the only addition);
the original package was never touched; nothing was published.

## 1. THE BASELINE (measured)

Shipped film `film/PROVADIA_595_WALKTHROUGH_4K.mp4` (identical bytes in the original and corrected
packages, SHA-256 `2d9b8f094a8328fd6c70ddfff38e7651ec3a3a5163f594e205ab4c84cc083ce2`):
one h264 video stream, 3840×2160, 24 fps, 1008 frames, 42.000 s, ≈4.05 Mb/s — **and no audio stream at
all** (ffprobe: video only). D-595-1 confirmed at the container level.

## 2. BLOCKER ONE — D-595-1 (audio) STANDS, UNFIXABLE FROM THE PACKAGE

- Audio asset files in the corrected package (mp3/wav/ogg/m4a/aac/flac/opus): **0**.
- Audio code in the scene (`AudioContext`, `speechSynthesis`): **0 references**.
- The product therefore contains nothing genuine to mux. Per the specimen's honesty rules, no music was
  fabricated and no silent stream was dressed up as a fix. **A compliant audio leg does not exist until a
  genuine audio asset is commissioned for this product.**

## 3. BLOCKER TWO — NEW DEFECT D-595-3: THE TOUR'S OWN CAMERA PATH FLIES THROUGH A COLUMN

A faithful re-render of the corrected scene's 42 s Living Tour opens with ≈2.1 s of black. Root cause is
in the product's choreography, proven three independent ways:

**(a) Geometry (exact, from the product's own modules).** The colonnade `warroom_fluted_columns` stands at
orbit angles 0, ±0.393, ±1.178, ±1.964, ±2.749 rad (every 45°, each column spanning ±0.058 rad), radial
band **10.030–11.270 m**, height 0–6.80 m. Act I of the tour (`applyTourTargetsAtTime`, t < 8.4 s) targets
camera orbit **−0.46 → −0.10 rad** at distance **11.4 → 9.1 m** — the lane passes through the column at
**−0.393 rad** while the camera is inside the columns' radial band. Simulating the product's own clock +
camera from **seven different start states** (every stage preset, boot, no-snap) puts the camera eye
inside the column band on the collision heading in all seven (frames 0–88 of the eye-path test). No start
state the product's own UI offers avoids it.

**(b) Browser capture (the corrected scene, this bench).** Per-frame brightness sampled from the drawing
buffer (gl.readPixels, 84-point grid, frames 0–129, `tour_brightness.csv`): frames 0–3 healthy
(mean ≈148), frame 4 transitional (74.4), **frames 5–54 black (mean ≈27)**, frames 55–59 emerging
(70 → 135), frame 60+ fully recovered (≥147). Screenshots confirm: frame 3 shows the camera closing on
the colonnade; frame 10 is the inside of a fluted column at point-blank range; frame 60 and frame 129 are
clean views. The same collapse reproduces identically in the **original** v1.0 scene under the same
driving (48-frame control run) — it is not introduced by the Solnik correction.

**(c) Ray-cast ownership maps** (all 35 original-scene meshes, exact triangle intersection, correct
boot sequence incl. `snapToStage(1)`): at the collapse states the screen is owned by
`warroom_fluted_columns` — 100% of sampled rays by tour frame 5.

**Consequence for the shipped film's provenance (recorded, not adjudicated here):** the manufacturer's
film shows NO blackout, a closer framing, and a dark richly-populated board texture, where a fresh
capture of the shipped scene shows the pale board and the column collision. The shipped film therefore
was not captured from the shipped scene + clock via the product's own tour control as they stand in the
package. The film and the code in the same package do not correspond.

**What a fix requires (a product correction, outside this specimen's mandate — NOT done here):** amend
the Act I camera targets in `fixed-step-clock.js` (e.g., cap Act I distance below the colonnade's inner
radius 10.03, or move the Act I orbit lane into a gap between columns), as a new revision with its own
correction record, suite re-run, and re-examination. This specimen did not alter the choreography:
silently re-choreographing the product inside a re-render would falsify the specimen.

## 4. WHAT THE BENCH PROVED IT CAN DO (the pipeline works)

- **Renderer:** Playwright headless-shell Chromium (`chromium_headless_shell-1255`, SwiftShader WebGL2,
  `--use-angle=swiftshader --enable-unsafe-swiftshader`) driven over raw CDP. The scene's clock is purely
  rAF-driven; an injected rAF queue (`Page.addScriptToEvaluateOnNewDocument`) steps it deterministically
  at exactly 24 fps (dt = 1000/24 ms per presented frame, 5 fixed steps of 1/120 s each). The viewport is
  pinned to a true 3840×2160 fullscreen via CSS override; device metrics 3840×2160, scale factor 1.
  WebGL2 context confirmed; all 29 scene meshes draw every frame (draw-call count constant, no GL errors).
  `/opt/meta-chromium/chrome` refuses to start on this VM ("Hatch WebGL domain policy is required for
  browser startup") — the headless shell is the working route. **This is an UNQUALIFIED media environment
  in PG-066 terms** (software rendering only; no qualified media environment exists yet) — recorded as
  such; it does not change the verdict, which rests on the product's own geometry.
- **Speed:** ≈6.6 s per 4K frame in the 48-frame pilot (549 s for the original-scene control run) →
  a full 1008-frame capture ≈ **1.9 hours**. Mechanically feasible; not run to completion because
  Blockers One and Two already determine non-compliance — the full render would be 2.1 s of black
  opening and silence, at 4K.
- **Encode leg proven:** `SPECIMEN_PARTIAL_clip_frames0000-0010.mp4` — 11 consecutive captured frames
  encoded with ffmpeg (libx264, yuv420p, CRF 18): measured 3840×2160, 24 fps, 11 frames, 0.458 s.
  Labelled PARTIAL; it is pipeline evidence, **not** a product film, and it was NOT placed in the package.
- **Plates (corrected scene, this bench, 3840×2160 JPEG captures of the five stage presets):**
  stage 1 overview · stage 2 drilldown · stage 3 layer separation with callouts · stage 4 price reveal ·
  stage 5 covenant close — all render correctly. **The canonical Solnik portrait (MCR-0150) is visibly
  present in the alcove** in stages 1/3/5 and in tour frames 60/129 — the D-595-2 correction renders as
  intended (visual evidence for the PG-067 B3 examination, which remains the examiner's to close).
  The package's six plate angles map to the five stage presets plus the alcove view; the alcove is
  visible in the stage-1/2/5 framings. No dedicated alcove camera control exists in the product's UI.

## 5. EVIDENCE (working folder `~/workspace/captain/595-rerender-work/`, 45 MB, retained)

| File | Content | SHA-256 |
|---|---|---|
| `final/plate_stage1.jpg` | Stage-1 plate, corrected scene, 4K | `77a441afed921cca385600a6b79a3a3c8a04cec4688690ebee3dcbbd0189663b` |
| `final/plate_stage3.jpg` | Stage-3 separation plate, 4K | `2698c2b3d8c62fb4672bee55330407c7a102ec9956e47927541caf25e493d741` |
| `final/plate_stage5.jpg` | Stage-5 covenant plate, 4K | `7199ee5282b063a19e4c840fbe215cb724b3c98163c575454e2c5e82d47e193f` |
| `final/tour_brightness.csv` | Per-frame brightness, tour frames 0–129 | `93bc0d16ee61a1d8885f1b6dafcc1941f57003accebfcb44c0d123ecdccb29d0` |
| `final/tour3_0060.jpg` | Tour frame 60 — recovered view, 4K | `e39172f537790cd644bdc3fd80c06d1dd1cb421fb1d479bfbca4ea75a109ac83` |
| `final/tour3_0129.jpg` | Tour frame 129 — clean Act I view, 4K | `dc2400e8636feb18fa9c8289ad17c0e09d7d4f9168b991eace8218e1de01fd4c` |
| `final/SPECIMEN_PARTIAL_clip_frames0000-0010.mp4` | Encode-leg proof, 11 frames, PARTIAL | `64bd82aa6259e6a7cfad3a8eb6b69bb5a668271d5411d89a7fa8f9b116289f4c` |
| `final/tour_0000…0010.jpg`, `pilot/`, `origpilot/` | Consecutive tour frames (corrected + original control) | — |
| `analyze3.js`, `drive*.js`, `diag*.js` | The full diagnostic + capture tooling | — |

## 6. REPEATABLE PROCEDURE (for the day both blockers are corrected)

1. Serve/open the corrected `index.html` in headless-shell Chromium (SwiftShader flags above), CDP
   attached to the page target.
2. Inject the rAF-queue override before navigation; set device metrics 3840×2160; pin
   `#warroom-viewport` fullscreen by CSS; hide `.viewport-top-overlay`.
3. Step 30 warm-up frames (dt = 1000/24 ms), click `#btn-tour-toggle`, then step + capture 1008 frames
   via `Page.captureScreenshot` (JPEG q88–92, clip = full frame).
4. Encode: `ffmpeg -framerate 24 -i frame_%04d.jpg -c:v libx264 -pix_fmt yuv420p -crf 18 out.mp4`;
   mux the product's genuine audio asset; verify with ffprobe (streams, 1008 frames, 42.000 s) and
   `volumedetect` (peak above −30 dB).
5. Capture the five stage plates the same way (stage buttons + 24 settle frames each).

## 7. DEFECT STATE AFTER THIS SPECIMEN

- **D-595-1 (film has no audio): OPEN** — no audio asset exists in the product; a genuine asset must be
  commissioned. Nothing fabricated.
- **D-595-2 (Solnik figurine): corrected at code level; NOW VISUALLY EVIDENCED** by this specimen's
  plates/frames (canonical portrait renders in the alcove). Closure still requires the PG-067 B3
  live-render examination by the examiner.
- **D-595-3 (NEW — Act I camera path intersects the colonnade; faithful tour capture opens with
  frames 5–54 black): OPEN** — product choreography correction required (see §3), then re-render by §6.
- #595 remains **REQUIRING COMPLETION**. No film in the package was replaced; the shipped (silent) film
  remains byte-identical in place, and its non-correspondence with the shipped scene is recorded in §3.
