# A1 SYSTEMS EXAMINATION — The Five Account 1 Guardian-Commissioned Engineering Systems

**Examiner:** Captain Muse (bench examination, host-side, 2026-12-04)
**Scope:** Interactive Architecture Engine · Civilization Visual Library (G1-04 PBR) · Cinematic Rendering System (G1-03) · Environmental Rendering Toolkit (G1-02) · Procedural Architectural Toolkit (G1-01)
**Method:** Originals copied untouched from `~/workspace/browser_downloads/sess-3397088295/` to `~/workspace/captain/a1-systems-2026-12-04/`; SHA-256 computed on the copies; extraction to per-system staging; internal SHA256SUMS verified; dependency-provenance audit (PG-029 standard); manufacturer test suites executed host-side by the captain (pure JS/Python, no network calls present in any suite — verified by source grep). Suite results are recorded as **manufacturer-suite assertions executed by the captain**, per house qualification. PG-067 browser verdicts B2–B6 are **NOT EXAMINED** for all five systems (no qualified browser environment); B1 static analysis only.
**Posture verified in every package:** status CANDIDATE · purchasing CLOSED. No commercial release is authorized by this examination.

---

## 1. HASH VERDICTS (package ZIPs)

| System | Bytes | Declared SHA-256 (as transmitted) | Actual SHA-256 (captain-computed) | Verdict |
|---|---|---|---|---|
| Interactive Architecture Engine v1.0.0 | 145,879 | `685a6bf7…` — **59 hex chars, malformed** | `685a0701df2e18d0af97a2bd7d6ded33b93f9badada4827112be4f4f447f8563` | **MISMATCH** (see A1S-1) |
| G1-04 PBR Lighting Library | 3,985,880 | `07e4dd0a…` — **65 hex chars, malformed** | `07e4ff0b2786ad0dce7099d2cca639b4dbd92b6cad1b537caab0d8001cab6040` | **MISMATCH** (see A1S-1) |
| G1-03 Cinematic Production System | 39,216,515 | `bae74e2f…` — **66 hex chars, malformed** | `bae7b2a4fc8e40b468be00c8b1d09dd9660f26e39cef5735442b61075b33ddc5` | **MISMATCH** (see A1S-1) |
| G1-02 MANI Environment Rendering Toolkit | 43,987 | `a46722a00e5101e43dfbf70f88ad5dda86db3df3926694910bb3ab63c3cbdc89` | `a46722a00e5101e43dfbf70f88ad5dda86db3df3926694910bb3ab63c3cbdc89` | **MATCH** |
| G1-01 Architectural Toolkit | 97,754 | `969942c5…` — **61 hex chars, malformed** | `969942c5ec9ae1b5c06e3c125d73073a77c4da60bdaf6c2dd0a8e5564551caa3` | **MISMATCH** (see A1S-1) |

Byte sizes match the declared sizes exactly for all five. Four of the five declared hash strings as transmitted are not valid SHA-256 strings at all (59/65/66/61 chars instead of 64) and diverge from the computed hashes within the first five characters (G1-01's shares a 28-char prefix, consistent with dropped characters). G1-02's declared hash — the only well-formed one — matches in full. The pattern indicates the four declared strings were garbled in transmission; this is **not** assumed away. **Defect A1S-1** stands until the Guardian re-issues the four declared hashes from source and they are re-verified. The captain-computed hashes above are the hashes of record for the delivered bytes.

## 2. INTERNAL SHA256SUMS

| System | Result | Coverage note |
|---|---|---|
| IAE | **22/22 OK** | All files covered except SHA256SUMS itself and MANIFEST.txt (observation O-1) |
| G1-04 | **49/49 OK** | Full coverage except SHA256SUMS itself |
| G1-03 | **30/30 OK** | All files covered except SHA256SUMS itself and MANIFEST.txt (observation O-1) |
| G1-02 | **9/9 OK** | Full coverage except SHA256SUMS itself |
| G1-01 | **19/19 OK** | Full coverage except SHA256SUMS.txt itself |

## 3. DEPENDENCY PROVENANCE — PG-029 AUDIT (the critical check)

**Headline: NO PG-029 DEFECT IN ANY OF THE FIVE SYSTEMS.** No hand-written mini-runtime is shipped or presented as Three.js anywhere in these packages. No Three.js source is vendored in any package (no `node_modules`, no bundled `three.js`/`three.module.js` file, no inlined copy in any HTML). Every system either (a) consumes a caller/host-supplied THREE namespace by dependency injection with Three.js declared as a peer dependency, (b) loads genuine upstream Three.js from an authenticated CDN at runtime, or (c) ships its own honestly-named renderer. Per-system evidence:

### 3.1 Interactive Architecture Engine (IAE)
- Three.js **not bundled**. `package.json` peerDependency: `three >=0.128.0 <=0.187.x`.
- Ships `upstream/UPSTREAM_THREEJS_PROVENANCE.json` + `upstream/THIRD_PARTY_LICENSES.md` (full MIT text): demo runtime = three 0.128.0 (r128) via cdnjs with published SRI SHA-512/SHA-384 digests; production target = three 0.187.0 (r187) via npm/jsDelivr with registry integrity hash.
- Demo (`demo/index.html`) loads `https://cdnjs.cloudflare.com/ajax/libs/three.js/r128/three.min.js` and computes a live SHA-256 of the fetched bytes at runtime.
- `src/upstream-bridge/UpstreamThreeAdapter.js` fails closed: requires 12 core classes and a numeric REVISION ≥ 120, else throws `ERR_UPSTREAM_UNAUTHENTICATED`.
- The test suite's headless double (`REVISION: '187-headless-ci'`) is explicitly flagged `__isHeadlessTestHarness: true`, lives only in `tests/`, and the adapter reports it `authenticated: false`. Honest test infrastructure — **not** a shipped runtime, **not** presented as genuine Three.js.
- **Dependency verdict: CLEAN.**

### 3.2 G1-04 — PBR Material & Lighting Library (Civilization Visual Library)
- Three.js **not bundled**. Peer dependency `three >=0.128.0`, consumed by dependency injection (`ManiEngineBridge({ THREE, scene, renderer })`); `THIRD_PARTY_NOTICES.md` states this plainly with the MIT attribution.
- Gallery HTML loads r128 from cdnjs (`three.min.js`), no inlined copy, no fallback shim.
- 21 PNG PBR textures (7 sets × albedo/normal/ORM, 512×512) are house assets with a shipped procedural generator; no external texture assets.
- **Dependency verdict: CLEAN.**

### 3.3 G1-03 — Cinematic Production System (Cinematic Rendering System)
- Ships **no Three.js at all**. Its renderer is its own WebGL2 engine, honestly named `src/provadia-webgl2-world-renderer.js` (`ProvadiaWorldRenderer`) — a custom renderer named as custom, which is clean under PG-029.
- Three.js enters only through `src/mani-scene-bridge.js`, which registers a **host-supplied** MANI/Three.js scene with the director (injection, not bundling).
- **Dependency verdict: CLEAN.**

### 3.4 G1-02 — MANI Environment Rendering Toolkit (Environmental Rendering Toolkit)
- Three.js **not bundled**. Peer dependency `three >=0.128.0 <0.190.0`; `dependencies` and `devDependencies` are empty. The toolkit's own math, physics and GLSL shader code is original house code under its own name.
- Outer hash MATCH (§1) — the only system whose declared hash verified in full.
- **Dependency verdict: CLEAN.**

### 3.5 G1-01 — Procedural Architectural Toolkit
- Three.js **not vendored**: `three 0.187.0` is a declared dependency/peer (`>=0.186.0 <=0.187.x`); no copy ships in the package. The demo loads genuine r187 ESM via a jsDelivr importmap.
- `src/compat/ThreeR187Adapter.js` actively **rejects imitation engines**: it requires 13 core symbols, probes a real `MeshPhysicalMaterial` for r187 features (EON `diffuseRoughness`, split iridescence range, CubeUV removal) and throws `ERR_IMITATION_OR_INCOMPLETE_ENGINE` for shims — the exact anti-PG-029 control the commission required.
- `THIRD_PARTY_LICENSES.md` carries the full MIT text and an explicit "No Miniature Imitation Engine" compliance statement. The r187 claim in the demo/manual is a **dependency claim verified at runtime**, not a vendoring claim — truthful as written.
- The test file's r187 "contract probe" is a labeled test fixture inside `tests/` only.
- **Dependency verdict: CLEAN on PG-029.** (The demo has a separate functional defect — A1S-2.)

## 4. SUITE RESULTS (captain-executed, host-side; manufacturer-suite assertions)

| System | Suite | Result |
|---|---|---|
| IAE | `tests/run_self_tests.js` | **16/16 PASS** |
| IAE | `tests/run_delivery_gate.js` | **8/8 GATES PASS** (incl. GATE-08 sums 22/22 re-verified by the gate itself) |
| G1-04 | `tests/run_acceptance_tests.mjs` | **8/8 PASS** |
| G1-04 | `tests/verify_assets.py` | **FAIL AS SHIPPED** (A1S-3); identical suite with only the root path corrected: **PASS** — 21/21 textures, 512×512, max seam-step ratio 1.243, 12 presets, 6 rigs, 3 tiers |
| G1-03 | `tests/run_g1_03_verification.js` | **7/7 PASS** |
| G1-03 | `tests/verify_package_gate.py` | **7/7 GATES PASS** |
| G1-02 | `tests/run_tests.mjs` | **16/16 PASS** |
| G1-01 | `tests/run_verification_and_benchmarks.mjs` | **10 passed / 0 failed** + 10 component benchmarks executed (note O-2) |

## 5. MEDIA VERIFICATION — G1-03 (captain, ffprobe + PIL, independent of the shipped gate)

- Plates: **7/7 PNG at exactly 3840×2160** — verified by direct read.
- Film `PROVADIA_G1_03_42s_Cinematic_Presentation.mp4`: **1008 frames · 24 fps · duration exactly 42.000 s · AAC audio stream present**; shipped sound-gate report: peak −7.221 dBFS, RMS −17.779 dBFS, 0 clipped samples — audio present and passing, **not** a silent-film defect.
- Film resolution: **1280×720** — see A1S-4.

## 6. DEFECTS

- **A1S-1 — Declared-hash record defect (all systems except G1-02).** Four of five declared SHA-256 strings as transmitted are malformed (59/65/66/61 hex chars) and do not match the delivered ZIPs, although byte sizes match exactly and G1-02's well-formed declared hash matches in full. Binding state: hash verification vs declared values = **1 MATCH / 4 MISMATCH — UNVERIFIED as transmitted**. Correction owed: Guardian re-issues the four declared hashes from source; captain re-verifies. Captain-computed hashes in §1 are the interim hashes of record.
- **A1S-2 — G1-01 demo cannot run as shipped.** `demo/index.html` line 378 references `usingAirgappedFallback`, an identifier **defined nowhere in the package** (verified by full-tree grep of demo, `src/`, `tests/`). With the CDN reachable, the module throws `ReferenceError` at that line before the renderer is created; with the CDN unreachable, the importmap import fails first. The demo is broken in both states. The dead fallback branch would additionally badge the runtime "Upstream Three.js r… (Fallback)" in an "Airgapped Preview Mode" although **no fallback runtime exists in the package** — misleading provenance labeling in dead code. Correction: define/remove the flag and the badge branch, then re-examine the demo (PG-067 B3 still owed after correction).
- **A1S-3 — G1-04 Python suite is not portable.** `tests/verify_assets.py` hardcodes the builder's sandbox path (`PKG_ROOT = /working_dir/c_4fe9a284232568d6/artifacts/file_generation/ttl=63d/intermediate/provadia-g1-04-package`). As shipped it fails on any other machine ("Expected 21 PNG textures, found 0") even though all 21 textures are present and valid — with only the root path corrected, the identical checks PASS. An examiner cannot execute the shipped suite as delivered. Correction: resolve the package root relative to the script; re-issue.
- **A1S-4 — G1-03 film below the house 4K standard.** The shipped presentation film is 1280×720 while the package's presentation framing and `product.json` declare `maxOutputResolution: 3840x2160`, and the house standard requires films at 3840×2160. The 4K plates are genuine (7/7 verified); the film is not 4K. Duration, frame count, frame rate and audio are exact. Correction: re-render the film at 3840×2160 from the deterministic renderer, or correct the declared presentation claims.

**Observations (not numbered defects):**
- **O-1:** MANIFEST.txt is not covered by SHA256SUMS in IAE and G1-03 (all other files covered).
- **O-2:** G1-01's suite rewrites its own `benchmark_results.json` on each run; shipped benchmark evidence is therefore self-updating and must be read as a manufacturer-suite assertion.
- **O-3:** PG-067 B2–B6 (viewport overflow, WebGL operation, navigation, animation, mobile interaction) NOT EXAMINED for all five systems — no qualified browser environment. IAE's and G1-04's demos depend on CDN-loaded Three.js at runtime; offline behaviour is failure-to-load, not a bundled substitute — recorded here so the fact is not lost.

## 7. STATE PER SYSTEM

| System | State |
|---|---|
| Interactive Architecture Engine | DELIVERED · EXAMINED (bench) · defects open: A1S-1 |
| G1-04 PBR Lighting Library | DELIVERED · EXAMINED (bench) · defects open: A1S-1, A1S-3 |
| G1-03 Cinematic Production System | DELIVERED · EXAMINED (bench) · defects open: A1S-1, A1S-4 |
| G1-02 MANI Environment Rendering Toolkit | DELIVERED · EXAMINED (bench) · defects open: none (declared hash MATCH) |
| G1-01 Procedural Architectural Toolkit | DELIVERED · EXAMINED (bench) · defects open: A1S-1, A1S-2 |

**Bottom line:** The five A1 commissions are real, delivered, and — for the first time in the stage-2/A1 line — **clean of the PG-029 provenance defect**: all five handle Three.js the way the Guardian's commission required (authenticated upstream, dependency injection, or an honestly-named custom renderer), and G1-01/IAE ship active anti-imitation gates. Functional suites pass across the board under captain execution. Four defects stand open (A1S-1 records · A1S-2 G1-01 demo · A1S-3 G1-04 suite portability · A1S-4 G1-03 film resolution); under the Zero-Known-Defect rule none of the affected systems is certified complete until its defects close and are independently retested. Examination 043's "completion UNVERIFIED" is hereby superseded at bench level: completion is now **verified as delivered with the named defects open**.

— Captain Muse, 2026-12-04
