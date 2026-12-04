# CMS-001 SPECIFICATION — CHAT-TEXT EXTRACTION (captain's banking header)

- **Programme:** CMS-001 — Civilization Manufacturing Studio
- **Form of record:** this programme's specification exists in its Gemini conversation as **INLINE TEXT ONLY** — no canvas file was ever produced for it. This file is a **faithful chat-text extraction**, banked by the captain 2026-12-04.
- **Extraction discipline:** read-only. No message was sent in the conversation, no prompt-suggestion button was clicked, nothing was modified.
- **Rendering caveat:** Gemini's own chat rendering truncates some table cells with ellipses ("..."); those truncations are reproduced exactly as shown. The specification text below is byte-faithful to the extraction — no edits, no completions of truncated cells.
- **Provenance:** Gemini Account 2 (borledo77@gmail.com) · conversation "Warranty Tracking Documentation" — the CMS-001 specification is the response to the SECOND prompt in that conversation (the warranty material from the first prompt is not part of this specification) · https://gemini.google.com/app/2280b9a80c89294c

---

Commission CMS-001 establishes the PROVADIA Civilization Manufacturing Studio (PCMS)—a unified, offline-first, deterministic software factory engineered to construct, verify, preserve, and evolve 28 interconnected digital worlds, thousands of enterable architectural monuments, and 1,000+ interactive commercial software artifacts without visual homogenization or engine duplication. Per your directive, zero spending, installations, public deployments, destructive edits, or unapproved component builds have been executed; this document delivers the complete architecture and capability audit first so isolated modules can be cleared one by one.

I. Unified Civilization Manufacturing Architecture & Existing Candidate Synthesis

1. Complete Manufacturing Architecture (PCMS Six-Plane Sovereign Studio)

Analysis of PROVADIA's existing engineering codebase proves that the Native Architecture Construction Toolkit, Living Architecture Mechanism, Interactive Architecture Engine, Procedural Architectural Toolkit, Grand Library SPZ pipeline, and Platinum Genesis Generation I verification tools should not remain parallel standalone engines—nor should they be rewritten. In our recent PG-002 audit of seven unpacked environment kits (#504–#508, #510, #511), forked inline WebGL2 workbenches consumed 51.64 MB of duplicated renderer, raycaster, snap-grid, and .glb exporter code.

Yes—these existing candidates unify cleanly as strictly layered, single-responsibility packages inside one Six-Plane Civilization Manufacturing Studio, governed by canonical declarative scene-intent manifests (.provadia-manifest.json) rather than monolithic per-scene HTML scripts:

Code snippet
flowchart TB
  P0["Plane 0: Constitutional Canon, WorldStyleDNA (W01-W28) & Shot Registers"]
  P1["Plane 1: Parametric Synthesis (Urban, Modular Brick, Chambers, Biome, Manifold 3D, Ornament)"]
  P2["Plane 2: Sensory & Physical Look-Dev (Atelier PBR, Cinema Relics, Lumiere Lighting, HRTF Audio)"]
  P3["Plane 3: Spatial Intelligence & Sockets (BVH Walkability, Recast NavMesh, Horology, Solnik & W28 Sockets)"]
  P4["Plane 4: Signature Revelation Engine (PRESENT -> AWAKEN -> SEPARATE -> REVEAL -> EXPLAIN -> DEMONSTRATE -> REASSEMBLE)"]
  P5["Plane 5: Compilation, Optimization & Bridges (Component-Safe LOD, glTF-Transform/KTX2, MANI MCP Bridge)"]
  P6["Plane 6: Sovereign Provenance & Rollback (Guardian Gate, Veritas Hash-Chain, Crucible Static Audit, Nomos Rollback)"]

  P0 --> P1
  P1 --> P2
  P2 --> P3
  P3 --> P4
  P4 --> P5
  P5 --> P6

Core Architectural Laws Built Into the Studio

Anti-Homogenization (Kernel ≠ Grammar ≠ WorldStyleDNA): Procedural math (CSPRNG, BVH, LOD, kinematics, GLB serialization) is universal, but visual form is never allowed default parameters. Every build requires a signed WorldStyleDNA manifest (W01–W28) locking eight world-exclusive axes: structural proportion ratios, vault/span taxonomy, primary mineral/metal triad, 2D lathe/molding ornament profiles, street/courtyard topology, ACES atmospheric chromaticity, room acoustic impulse curve, and an automated cross-world similarity gate (G-IDENTITY) that blocks builds whose silhouette, palette, or ornament grammar drifts toward another world.

One Design, Three Lives: Every commercial artifact (#501–#1000+) compiles from one canonical source definition into (a) its standalone offline buyer software package (PG-010 exact USD face price, PG-011 complete Built-in Mind), (b) its collectible artifact/edition form, and (c) an enterable or plinth-mounted 3D architectural presence inside its home world.

Cinematic Assets as Production Resources (Reuse First): Following STUDIO_BIBLE.md and CHUNKS_MANIFEST.txt, approved 4K Flow films and 4K Founder plates serve four non-destructive manufacturing roles without ever baking generated readable text into frames:

Chromatic & Lighting Reference Extraction: Offline Python/WebGL samplers extract linear-sRGB key/fill ratios, specular gold highlights, and fog curves from approved 4K plates (FOUNDER_PLATE3, FOUNDER_PLATE4) directly into WorldStyleDNA presets.

PBR & Architectural Relief Derivation: Approved high-resolution stills feed normal/height/roughness relief synthesis for carved tympanums, frescoes, mosaics, and tapestries.

Diegetic Environmental Installations: Approved -30.0 dB Sound-Gated 4K films mount inside worlds only where architecturally truthful—observatory oculus projections, portal threshold memory pools, and curatorial chambers—streamed locally or via range-cached WebCodecs.

Previz Camera & Trajectory Seeding: cameras.json RUB poses (proven in Grand Library WA02 Pose 01–20) and Shot Register trajectories compile directly into CameraDirector keyframes so 4K 42.000s walkthroughs and interactive camera flights share identical framing.

Hardware Tier Elasticity (Mobile Today to Spatial 2046): One scene graph compiles into tiered delivery profiles—Tier M (Mobile WebGL2) (<= 150K active scene tris, quantized .glb, 1K BasisU/KTX2 textures, screen-space fallback reflections, 320–430 px touch UI), Tier D (Desktop WebGL2 / WebGPU) (500K–1.5M tris, planar reflections, volumetric threshold shafts, 2M-splat hybrid backdrops where authorized), and Tier S (Future OpenXR / Spatial / Lightfield) via neutral scene-intent manifests.

2. Existing Capability & Overlap Matrix

Per Guardian's epistemic separation standard, the matrix below distinguishes Seat-2 binary-verified packages from cross-seat candidates awaiting archive intake in PROVADIA_P0_GEMINI2_MUSE_BRIDGE, defining each system's exact permanent role so zero capabilities are duplicated:

Existing System / Candidate | Verification Posture | Verified Core Capabilities | Overlap Identified | Unified Studio Role (PCMS)
Native Architecture Construction Toolkit (v0.1.0, Exam 028) | Binary Verified (SHA256 0edd8e52..., 12/12 Node + 5/5 Python gates) | Parametric columns, capitals, arches, cornices, domes, stairs, chambers; 6 PBR materials; 240 Hz waterfalls; planar reflection; 1.65m BVH walk/portals; ComponentIdentityRegistry + EditableGLBExporter (75.5% mobile reduction keeping 21/21 nodes). | Overlaps inline geometry/GLB exporters in #504–#511 workbenches and ManiSceneAdapter stub. | Canonical Plane 1–2–5 Kernel for modular architecture, physical materials, water hydraulics, interior walkability, and identity-safe .glb export.
Living Architecture Mechanism (v1.0.1, Exam 027) | Binary Verified (SHA256 fb46149f..., 16/16 gates PG-046–049) | Non-destructive attachToSceneGraph, nested Matrix4 TRS separation/reassembly (0.00e+0 error across 25 cycles), SafeDOMRenderer (0 innerHTML), satellites, cubic-Bezier SVG leaders, 3D beacons, Möller–Trumbore ray pick, ManiSanctuaryIntegrationCandidate. | Overlaps ad-hoc per-product separation scripts in #519, #530, #576, #612, #636, and W28. | Canonical Plane 4 Kernel; preserved unchanged at v1.0.1 and wrapped upward by the 7-state AWAKEN / DEMONSTRATE / Parchment extensions.
Interactive Architecture Engine | Cross-Seat Intake Slot (pre-Exam 028 / Account 1 / Codex lineage) | Interactive architectural state transitions, visitor trigger zones, door/portal actuation, and scene-level camera/interaction routing. | Overlaps WalkableInteriorSystem portals (Exam 028) and CameraDirector (Exam 027). | Absorbed via Adapter into Plane 3 (@provadia/service-socket-binder) upon ZIP intake; retire duplicate render/camera loops, retain unique trigger-state graphs.
Procedural Architectural Toolkit (+ #503–#512 world_brick_adapter.v2) | Partial Binary Audit (#504–#508, #510, #511 unpacked; standalone toolkit slot cross-seat) | Grid/socket snap rules (4m/1m), domain adjacency grammars (curtain walls, stations, dungeons, villages), #530 OBB PlacementEngine, #636 plot-by-plot town rise. | 51.64 MB of duplicated WebGL2 renderer/UI/GLB code across 7 kits + custom .kingdom504/.city508 schemas. | Consolidated as Plane 1 Domain Rule Packs (world_brick_adapter.v3) running atop Native Architecture Toolkit; all shipped kit ZIPs remain banked untouched.
Grand Library SPZ Pipeline (WA02 v0.3.0) | Binary Verified (01-splats-1.spz, 2M Gaussians, 28/28 gates) | Untouched .spz v2 streaming, 20 RUB camera poses (75.8–93.3 dB PSNR), 423 station anchors, mezzanine/nave walk topology. | None with Native Toolkit (Exam 028 excludes splats by design). | Plane 2 Opt-In Monumental Capture Layer for hybrid splat+polygonal worlds (WA02 and cleared heritage halls).
Platinum Genesis Gen-I Engines (Jobs 01–10, PCN-20261203-0010) | Binary Verified (10/10 offline builds & gates) | VERITAS-PROVER (Job 02 hash-chain), CRUCIBLE-ADVERSARY (Job 05 static permission audit), NOMOS-HYPERVISOR (Job 06 durable journal & reverse compensation), ORICHALCUM-PROVENANCE (Job 10 reserve/asset consistency). | None—currently isolated single-job artifacts. | Canonical Plane 6 Governance Backbone for build provenance, static security gating, workflow durability, and atomic rollback.
Solnik Inside (MCR-0150) & World 28 (W28-01..08) | Binary Verified (World 28 Dossier, #519 v2.0.0) | Offline Built-in Mind + optional Zero-Cost-Locked BYOK conduit (MCR-0150, Scene 2+ only); non-custodial Devnet/synthetic simulation modules (W28-01..08). | Inlined shared-intelligence/ copies (7 × 133.7 KB) caused #531 Gate G05 URL false-positives. | Canonical Plane 3 Service Sockets, split into pure offline runtime (0 URLs) + isolated optional Connected adapter.
P0 Autonomous Worker Bridge (v1.0.0) | Binary Verified (Worker ZIP, 10/10 chaos gates) | Lease-locked inbox/leases/outbox/deadletter M2M coordination in PROVADIA_P0_GEMINI2_MUSE_BRIDGE + headless -30 dB FFmpeg loudnorm. | None. | Inter-Seat Manufacturing Bus coordinating Founder, Captain Muse, Guardian, Gemini, and Codex/MANI seats at $0.00/mo extra spend.

3. Missing Component Register (Capabilities 1–20 Coverage Audit)

Cross-referencing all 20 commissioned capabilities against our verified baseline shows 2 capabilities production-ready (READY), 6 partially covered (EXTEND), and 12 requiring isolated net-new studio modules (MISSING — NEW):

Cap # | Manufacturing Capability | Baseline Status | Existing Foundation Reused | Registered Missing Module ID
1 | Procedural city construction | MISSING — NEW | #530 PlacementEngine + #636 plot-rise math | CMS-MOD-01 @provadia/urban-parcel-weaver
2 | Modular architectural construction | READY (Extend v3) | @provadia/native-architecture-toolkit v0.1.0 + world_brick_adapter.v2 | Schema harmonization only (brick_adapter.v3)
3 | Interior and room assembly | MISSING — NEW | Native Toolkit WalkableInteriorSystem + #511/#574 rooms | CMS-MOD-02 @provadia/interior-chamber-composer
4 | Intelligent materials and textures | EXTEND | Native Toolkit 6 PBR materials + #519 512x512 micro-maps | CMS-MOD-03 @provadia/material-atelier
5 | Native editable 3D object manufacturing | MISSING — NEW | Native Toolkit ComponentIdentityRegistry + EditableGLBExporter | CMS-MOD-04 @provadia/manifold-artifact-forge
6 | Mechanical assembly and animation | MISSING — NEW | Native Toolkit 240 Hz clock + KHR_animation_pointer + #612 | CMS-MOD-05 @provadia/horology-kinematics-engine
7 | Architectural ornamentation | MISSING — NEW | Native Toolkit cornice/capital profile sweeps | CMS-MOD-06 @provadia/ornament-grammar-loom
8 | Environmental construction | EXTEND | Native Toolkit 240 Hz waterfalls + #530 TerrainField | CMS-MOD-07 @provadia/biome-hydrology-engine
9 | Interactive product exhibition manufacturing | MISSING — NEW | #519 Configurator + #573/#576 plinths + PG-010/011 | CMS-MOD-08 @provadia/exhibition-pedestal-factory
10 | Cinematic decoration integration | MISSING — NEW | STUDIO_BIBLE.md + WA02 cameras.json | CMS-MOD-09 @provadia/cinema-relic-integrator
11 | Spatial audio placement | MISSING — NEW | P0 -30 dB loudnorm gate (offline audio only today) | CMS-MOD-10 @provadia/acoustic-sanctuary-weaver
12 | Lighting and atmosphere assembly | EXTEND | Native Toolkit planar reflection & rig + Scene 1 lighting rules | CMS-MOD-11 @provadia/lumiere-atmosphere-rig
13 | Collision and navigation generation | EXTEND | Native Toolkit Möller–Trumbore stair/wall BVH (no AI navmesh yet) | CMS-MOD-12 @provadia/nav-collision-foundry
14 | Functional object & service attachment | EXTEND | Solnik Inside MCR-0150, #501/#502 shims, W28-01..08 | CMS-MOD-13 @provadia/service-socket-binder
15 | Automated LOD generation | EXTEND | Native Toolkit desktop/mobile preset (75.5% reduction) | CMS-MOD-14 @provadia/lod-hierarchy-forge
16 | Asset optimization | EXTEND | Native Toolkit EditableGLBExporter deduplication/quantization | Unified into CMS-MOD-14 (KTX2 + dynamic unbatching)
17 | Native MANI import, export & integration | MISSING — NEW | ManiSanctuaryIntegrationCandidate (PG-049/054, unverified live) | CMS-MOD-15 @provadia/mani-scene-compiler
18 | Automated construction validation | READY (Unify) | guardian_delivery_gate.py + CRUCIBLE-ADVERSARY (Job 05) | CMS-MOD-16 @provadia/guardian-forge-validator
19 | Version preservation and rollback | MISSING — NEW | VERITAS-PROVER (Job 02) + NOMOS-HYPERVISOR (Job 06) | CMS-MOD-17 @provadia/chrono-archive-ledger
20 | Reusable component & architectural libraries | MISSING — NEW | ComponentIdentityRegistry + WorldStyleDNA | CMS-MOD-18 @provadia/civilization-canon-library
SIG | Signature 7-State Presentation + Parchment | EXTEND | @provadia/living-architecture-mechanism v1.0.1 (4-state base) | CMS-MOD-19 @provadia/signature-revelation-director

II. Module Specifications, Integration Contracts & Signature Presentation Choreography

4. Module Specifications (Capabilities 1–20 + Signature Revelation Director)

Every module in PCMS is a zero-network ESM package (Node >= 18.20 and browser WebGL2/WebGPU compatible) with deterministic WebCrypto-seeded CSPRNG and strict TypeScript/JSON-Schema input/output contracts:

Procedural City Construction (@provadia/urban-parcel-weaver, Cap #1): Generates deterministic multi-district urban fabrics from a WorldStyleDNA seed—hierarchical ceremonial avenues, radial sanctuary plazas, canal/bridge networks, OBB-validated plot subdivisions, sightline cones preserving landmark visibility (such as the Golden Coin entrance axis or Grand Library dome), and elevation-aware retaining walls/terraces. Outputs declarative parcel graphs consumed by Modular Architectural Construction without instantiating a single generic box.

Modular Architectural Construction (@provadia/native-architecture-toolkit + world_brick_adapter.v3, Cap #2): Extends Exam 028's verified parametric generators with typed male/female SnapSocket descriptors (colonnade_bay, arch_springing, vault_rib, stair_landing, curtain_crenellation, pressurized_collar), rotational symmetry constraints, and structural load-path checks (forbidding floating unsupported upper tiers unless WorldStyleDNA declares suspended/celestial physics as in #507).

Interior & Room Assembly (@provadia/interior-chamber-composer, Cap #3): Solves multi-room interior floorplans inside outer building shells using constraint-based adjacency graphs (vestibule → nave → side alcoves → mezzanine → sanctum), guaranteeing >= 2.2m clear doorway widths, 1.65m eye-height sightlines, natural skylight/oculus shafts, and stair riser/run ergonomics (riser <= 0.19m, tread >= 0.28m) verified by Exam 028's step-probe raycaster.

Intelligent Materials & Textures (@provadia/material-atelier, Cap #4): Builds procedural, resolution-independent (512px mobile to 4096px 4K cinema) PBR texture sets (albedo, normal, roughness, metalness, ambient occlusion, clearcoat/iridescence, height) with curvature-driven edge wear (struck-gold relief polish vs. recessed matte field), world-specific mineral veining, triplanar world-space projection to eliminate UV seams across modular bricks, and AcademySoftwareFoundation/MaterialX (Apache-2.0) look-dev export.

Native Editable 3D Object Manufacturing (@provadia/manifold-artifact-forge, Cap #5): Wraps elalish/manifold (manifold-3d@3.5.1, Apache-2.0) with bevel-safe lathe, spline extrusion, boolean CSG, and computeSafeTangents (PG-051) to manufacture watertight scientific instruments, astrolabes, furniture, doors, and commercial product forms (0 non-manifold edges, 0 NaN tangents). Every sub-part registers in ComponentIdentityRegistry (PG-053) so exported .glb files remain individually selectable and editable by node name and pivot.

Mechanical Assembly & Animation (@provadia/horology-kinematics-engine, Cap #6): Declarative kinematic solver for geared orreries, counterweighted portal halves (Scene 1's 15° rotational unsealing + thick-cast parting doors), drawbridges, pendulums, and instrument strata. Runs on a fixed 240 Hz integer micro-tick accumulator (0.00e+0 FPS drift) and serializes to standard glTF 2.0 keyframe channels + KHR_animation_pointer (PG-051).

Architectural Ornamentation (@provadia/ornament-grammar-loom, Cap #7): Parametric spline-sweep and relief-instancing engine placing dentils, acanthus/lotus/geometric capitals, fluting, keystones, mosaic borders, and brass inlays along structural edges tagged by Plane 1. Strictly bound to WorldStyleDNA ornament profiles so Classical, Sovereign-Gold, Subterranean, Maritime, and Futuristic worlds never share molding silhouettes.

Environmental Construction (@provadia/biome-hydrology-engine, Cap #8): Generates analytical signed-distance/heightfield terrain, carved cliff basins, sunken reflective plazas, terraced gardens, and Exam 028's 240 Hz animated waterfalls and water-circulation channels, using GPU-instanced botanical/mineral clusters culled by frustum and distance.

Interactive Product Exhibition Manufacturing (@provadia/exhibition-pedestal-factory, Cap #9): Compiles any registered PROVADIA commercial product (#501–#1000+) into an interactive exhibition station—sculpted plinth or standalone pavilion, floating PG-010 exact USD price face (Status: CANDIDATE, Purchasing: CLOSED), live 7-state functional demonstration, and Solnik MCR-0150 Built-in Mind explanation path (PG-011).

Cinematic Decoration Integration (@provadia/cinema-relic-integrator, Cap #10): Connects STUDIO_BIBLE.md's Shot Register and CHUNKS_MANIFEST.txt masters to 3D worlds: extracts verified color/lighting palettes from 4K plates, maps text-free 4K artwork onto reliefs/murals, mounts Sound-Gated (>= -30.0 dB) 4K video textures onto diegetic portals/projections, and validates 0 OCR-readable generated glyphs in every frame.

Spatial Audio Placement (@provadia/acoustic-sanctuary-weaver, Cap #11): Built directly on W3C Web Audio API PannerNode (panningModel: 'HRTF') and procedural ConvolverNode impulse responses synthesized from chamber volume and wall absorption coefficients (stone, marble, water, timber, open night plaza)—deliberately avoiding resonance-audio/resonance-audio-web-sdk, which was archived read-only on April 19, 2026 with unresolved browser mono-reverb bugs. Supports proximity harmonic swells (Scene 1 coin approach), portal acoustic occlusion, mechanical gear/stone Foley locked to 240 Hz kinematic phase, and prefers-reduced-motion/mute accessibility.

Lighting & Atmosphere Assembly (@provadia/lumiere-atmosphere-rig, Cap #12): Physically calibrated lighting compiler enforcing grazing key-to-fill contrast, roughness-modulated wet-basalt/marble planar reflections, threshold-first volumetric light seams, exponential height fog, AcademySoftwareFoundation/OpenColorIO (BSD-3-Clause) ACES Filmic tone-mapping curves, and strict emissive clamping so gold surfaces never blow out bloom passes.

Collision & Navigation Generation (@provadia/nav-collision-foundry, Cap #13): Dual-layer spatial solver pairing gkjohnson/three-mesh-bvh (MIT, 0.9.16) Möller–Trumbore capsule/stair-riser collision (1.65m visitor walkability, zero snagging) with offline-baked isaac-mason/recast-navigation-js (@recast-navigation/core + @recast-navigation/wasm, MIT) navigation meshes for Solnik MCR-0150 pathfinding, station-to-station tour routing (WA02's 423 stations), and automated unreachable-island detection.

Functional Object & Service Attachment (@provadia/service-socket-binder, Cap #14): Declarative capability bus binding 3D nodes to live offline engines—Solnik Inside (MCR-0150, disabled by hard lock in Scene 1, active from Scene 2 onward with ZERO-COST LOCK: ON), World 28 non-custodial simulation sockets (W28 Coordination Spec), inter-world portal transitions, and product workbench instruments. Separates pure zero-URL offline bundles from optional off-by-default Connected BYOK adapters so static URL gates (G05) never fail.

Automated LOD Generation & Asset Optimization (@provadia/lod-hierarchy-forge, Caps #15 & #16): Orchestrates donmccurdy/glTF-Transform (@gltf-transform/core@4.5.1, MIT), zeux/meshoptimizer (meshoptimizer@1.1.1, MIT), and KhronosGroup/KTX-Software / BinomialLLC/basis_universal (Apache-2.0) across 4 automatic tiers: LOD0 (4K Cinema / Inspection 100%), LOD1 (Desktop Walkable ~45%), LOD2 (Mobile ~20–25%, proven at 75.5% reduction in PG-052), and LOD3 (City Horizon ~5% HLOD). Crucially, it locks node hierarchy boundaries on every extras.provadiaComponent stratum—batching static draw calls while intact, then seamlessly swapping to discrete LOD0/LOD1 component nodes the instant AWAKEN begins.

Native MANI Scene Compiler (@provadia/mani-scene-compiler, Cap #17): Compiles multi-module PCMS packages into MANI's single-file Three.js HTML contract and parses pulled MANI HTML scenes back into structured PCMS manifests without clobbering manual artist edits (detailed in Section 6).

Automated Construction Validator (@provadia/guardian-forge-validator, Cap #18): Unified headless Python + Node gate harness running geometry, walkability, determinism, XSS/URL purity, 4K resolution, -30.0 dB audio, mobile viewport, license SPDX, PG-009 hash-preservation, and CRUCIBLE-ADVERSARY static security checks in an isolated clean-room temp unpack.

Version Preservation & Rollback (@provadia/chrono-archive-ledger, Cap #19): Content-addressed immutable release store (releases/vX.Y.Z/ never overwritten, matching Exam 027's preservation of v1.0.0 inside v1.0.1) backed by VERITAS-PROVER (Job 02) SHA-256 hash chains and NOMOS-HYPERVISOR (Job 06) journaled reverse-order rollback pointers.

Reusable Component & Architectural Libraries (@provadia/civilization-canon-library, Cap #20): Indexed vault of approved parametric modules, horological sub-assemblies, plinths, acoustic impulses, and WorldStyleDNA packs—queryable by MCR ID, polygon budget, socket type, and world compatibility.

Signature Revelation Director (@provadia/signature-revelation-director, Signature Presentation): Wraps @provadia/living-architecture-mechanism v1.0.1 (PG-046–049) to execute the complete 7-state signature choreography and magical parchment UI without duplicating or altering v1.0.1's verified core.

5. Integration Contracts & Signature Seven-State Choreography

All twenty modules communicate exclusively through four versioned JSON/ESM contracts, eliminating tight coupling between geometry generation, interactive services, presentation choreography, and MANI export:

Code snippet
stateDiagram-v2
  [*] --> PRESENT
  PRESENT --> AWAKEN : Visitor Touch / Proximity / Trigger
  AWAKEN --> SEPARATE : Seam Light & Harmonic Unlock Complete
  SEPARATE --> REVEAL : 240Hz Quintic Strata Trajectory Settled
  REVEAL --> EXPLAIN : Ray-Verified Inner Focus + Tip Dots Locked
  EXPLAIN --> DEMONSTRATE : Satellites, Leader Lines & Magical Parchment Unfurled
  DEMONSTRATE --> REASSEMBLE : Live Functional Proof Executed / Visitor Command
  EXPLAIN --> REASSEMBLE : Direct Reassemble Command
  REASSEMBLE --> PRESENT : 0.00e+0 Matrix4 Restoration + Static Draw-Call Re-Batch

Contract A — WorldStyleDNA (provadia.world_style_dna.v1)

Required input to Capabilities 1, 2, 3, 4, 7, 8, 11, and 12; forbids unstyled procedural generation:

JSON
{
  "schema": "provadia.world_style_dna.v1",
  "worldId": "W28",
  "worldTitle": "Sovereign Finance Citadel",
  "proportionSystem": { "columnSlenderness": 8.5, "bayModuleMeters": 6.0, "plinthElevationMeters": 1.2 },
  "vaultTaxonomy": ["coffered_oculus_dome", "milled_barrel_portal"],
  "materialTriad": ["satin_struck_gold", "wet_polished_basalt", "travertine_ashlar"],
  "ornamentProfileSetId": "ORN-W28-MILLED-REEDED-V1",
  "atmospherePreset": { "acesExposure": 0.95, "maxEmissiveClamp": 1.35, "fogDensity": 0.014, "fogHex": "#07090e" },
  "acousticImpulsePreset": "stone_rotunda_rt60_2_4s",
  "solnikAllowed": true,
  "splatBackdropPolicy": "prohibited_polygonal_only"
}

Contract B — ComponentIdentityEnvelope (extras.provadiaComponent inside .glb & SceneGraph)

Preserved losslessly across CSG, LOD simplification, mesh deduplication (PG-053), and MANI export:

JSON
{
  "schema": "provadia.component_identity.v2",
  "componentId": "S03_LIQUIDITY_PRISM_ASTROLABE",
  "mcrId": "MCR-PENDING",
  "stratumIndex": 3,
  "separationVector": [0.0, 4.8, 0.0],
  "separationTwistRad": 0.261799,
  "tipDotLocalAnchor": [0.85, 0.42, 0.30],
  "lodLockBoundary": true,
  "serviceSocketId": "SOCK-W28-04-ROUTER",
  "demonstrationActionId": "DEMO_EXECUTE_SYNTHETIC_ROUTE"
}

Contract C — Signature 7-State & Magical Parchment Presentation (provadia.signature_revelation.v2)

Extends @provadia/living-architecture-mechanism v1.0.1 (SafeDOMRenderer, zero innerHTML) with the five required visual explanation instruments:

Illuminated Tip Dots: Dual-layer 3D world-space contact jewel + crisp SVG halo locked at tipDotLocalAnchor (0.00e+0 projection lag), brightening on occlusion clearance (REVEAL).

Animated Leader Lines: Cubic-Bezier SVG paths (createElementNS) routing from each tip dot to non-overlapping left/right viewport rails with advancing golden dash phase (static solid lines when prefers-reduced-motion: reduce).

Explanatory Satellites: Compact floating brass-and-obsidian callout plaques displaying the component's real software stratum title, live telemetry badge, and interactive focus trigger.

Elegant Bullet Points: Structured 3–5 item functional specifications rendered strictly via .textContent from the artifact's offline Built-in Mind—stating real algorithmic mechanics, never filler decoration.

Magical Parchment Presentations: When a visitor selects a stratum in EXPLAIN or DEMONSTRATE, an illuminated vellum-and-burnished-gold parchment scroll unfurls smoothly (240 Hz spring curve, or instant settle under reduced motion) presenting deep architectural lore, exact PG-010 USD pricing (on commercial products), Solnik's offline Built-in Mind commentary (in Scene 2+), and the interactive "Demonstrate Mechanism" control that triggers DEMONSTRATE live on the separated 3D layer before REASSEMBLE.

Contract D — ServiceSocketContract (provadia.service_socket.v1)

Binds 3D components to offline engines (invokeOffline(action, payload)), enforcing PG-011 (connectedMode: false by default, ZERO-COST LOCK: ON) and deterministic state hashes for automated playback verification.

6. Native MANI Compatibility Assessment

Based on verified primary evidence from THE ENTRANCE, SCENE 1 (proven live on George's local machine via Claude Code Opus 5.5 + MANI Engine MCP's 17 tools: pull, edit, push, validate scene, validate playback, publish) and Guardian Examinations 027 (PG-049) and 028 (PG-054), our compatibility assessment separates verified facts from live-host integration requirements:

Assessment Dimension | Verified Fact Today | Technical Friction / Gap | PCMS Engineering Resolution (@provadia/mani-scene-compiler)
Scene Packaging Format | MANI builds and validates single scenes as one standalone Three.js HTML file. | PCMS authors modular ESM repositories (src/, schemas/, .glb buffers) for reuse and unit testing. | Deterministic Single-File Rollup: Compiles selected PCMS modules + quantized base64/data-URI .glb buffers into one clean MANI HTML file while embedding a reversible /* @provadia-manifest-sha256 */ source map for lossless pull -> unpack -> edit -> push.
Three.js Revision Alignment | Living Architecture v1.0.1 pins three@0.128.0 (PG-047); Native Architecture Toolkit v0.1.0 targets three@0.187.0 (PG-050). | r128 (Geometry/legacy color management, sRGBEncoding) vs. r152+/0.187.0 (ColorManagement, outputColorSpace = SRGBColorSpace, MeshPhysicalMaterial iridescence uniforms). | Thin ThreeCompatShim.mjs Adapter: Inspects THREE.REVISION at boot inside MANI's host window and maps color-space, WebGLRenderTarget, and material properties cleanly across r128 through 0.187.0 without bundling a second conflicting THREE copy.
Host Camera, Controls & Loop | MANI scenes own WASD/look/run/jump physics, active cameras, and the primary requestAnimationFrame loop. | Naive embedded widgets hijack PointerLockControls, wheel zoom, or overwrite camera.position. | Enforces PG-049 ManiSanctuaryIntegrationCandidate invariants: cameraMode: 'preserve-host', passive <6px pointer-tap listener, dynamic getActiveCamera(), and a single non-blocking beforeRender(dt) hook (0.0 host camera drift proven over 180 frames).
Scene 1 vs. Scene 2+ Law | Founder's Directive (2026-12-02): Golden Coin IS Scene 1; Solnik (MCR-0150) and UI chrome are strictly forbidden in Scene 1 and join in Scene 2. | Generic studio templates risk injecting Solnik badges or "Press E" HUD prompts into Scene 1. | WorldStyleDNA carries sceneIndex and solnikAllowed flags; when sceneIndex === 1, the compiler strips MCR-0150 and all HUD text at build time—leaving only physical coin kinematics, threshold light, and proximity audio.
Live Verification Honesty | Both PG-049 and PG-054 remain liveManiVerified: false in cloud sandboxes lacking George's local MANI MCP daemon. | Cloud sandboxes cannot directly invoke local MANI MCP validate scene + validate playback. | Every MANI export stays stamped CANDIDATE_AWAITING_LIVE_MANI_MCP_VALIDATION (liveManiVerified: false) until Claude Code executes MANI's validate scene + validate playback on George's machine and logs the green receipt back to PROVADIA_P0_GEMINI2_MUSE_BRIDGE.

III. Manufacturing Workflow, Security Provenance & Reference Implementations

7. Civilization Manufacturing Workflow (10-Stage Deterministic Pipeline)

This workflow fuses STUDIO_BIBLE.md's 12-Step Cinema Discipline (Previz before production, Reuse first) with the Seven-Stage Software Discipline (PG-009–PG-011) and the P0 Drive M2M Bridge:

Canonical Intake & Non-Collision Stamp (Captain Muse): Assign MCR / World / Product ID against canonical_register_423.json, lock authoritative USD price (PG-010, if commercial), and select or author the world's WorldStyleDNA (W01–W28).

Reuse Audit & Previz Layout: Query @provadia/civilization-canon-library and CHUNKS_MANIFEST.txt first; assemble a rough previz blockout and name only genuine missing asset/shot gaps before spending engineering or Flow cycles.

Stage-1 Functional & Parametric Synthesis: Generate deterministic city parcels, modular architecture, interior chambers, manifold-3d editable components, and pure offline functional software (PG-011); bank Stage-1 SHA256SUMS manifest (PG-009).

Sensory Look-Dev & Acoustic Binding: Apply WorldStyleDNA procedural PBR materials, cinema-derived relief/palette references, ACES lighting/reflections, and Web Audio HRTF spatial emitters + room impulse zones.

Spatial Baking & Socket Wiring: Bake three-mesh-bvh 1.65m collision meshes, @recast-navigation/wasm AI navmeshes, 240 Hz horological kinematics, and ServiceSocketContract bindings (Solnik MCR-0150 for Scene 2+, W28 simulation sockets, or commercial workbench controls), keeping Stage-1 hashes bit-identical (PG-009).

Stage-2 Signature Revelation Assembly: Attach @provadia/signature-revelation-director non-destructively (preserveMaterialsStrictly: true) to configure PRESENT → AWAKEN → SEPARATE → REVEAL → EXPLAIN → DEMONSTRATE → REASSEMBLE, tip dots, leader lines, satellites, bullet specs, and magical parchment scrolls.

Multi-Tier Optimization & Target Compilation: Generate component-locked LOD0–LOD3 hierarchies, quantize .glb + KTX2 assets while verifying 100% ComponentIdentityRegistry round-trip (PG-053), and compile target artifacts (standalone Buyer ZIP, provadiacoin.com shelf bundle, or MANI single-HTML candidate).

4K Evidence & Sound-Gated Cinema Capture: Render native 3840x2160 PNG evidence plates and exact 42.000s (1,008 frames @ 24/1 fps) 3840x2160 walkthrough film from the live scene with >= -30.0 dB integrated loudness (loudnorm verified).

Clean-Room Mechanical Gate & Guardian Audit: Unpack final archive in an isolated zero-network temp directory; run @provadia/guardian-forge-validator, CRUCIBLE-ADVERSARY, and VERITAS-PROVER hash-chaining. Any single [FAIL] blocks delivery.

Immutable Archival & MANI Live Promotion: Bank versioned release under releases/vX.Y.Z/ with NOMOS-HYPERVISOR rollback pointer; only after Guardian PASS + Founder approval does local Claude Code push the MANI candidate through MANI MCP validate scene + validate playback.

8. Security, Licensing & Dependency Provenance

To protect PROVADIA's commercial and sovereign IP across decades, PCMS enforces a Fail-Closed Provenance & Security Firewall across every build:

A. Lawful Open-Source Dependency Allowlist (Exact Semver + SRI Required)

Every runtime or build dependency must carry a verified permissive SPDX license (MIT, Apache-2.0, BSD-2-Clause, BSD-3-Clause, Zlib, or ISC), be pinned to exact X.Y.Z semver without ^/~ ranges (PG-047, PG-050), and stage offline in vendor/ with SHA-512 SRI verification:

Cleared Permissive Core: mrdoob/three.js (MIT), elalish/manifold (Apache-2.0), gkjohnson/three-mesh-bvh (MIT), donmccurdy/glTF-Transform (MIT), zeux/meshoptimizer (MIT), isaac-mason/recast-navigation-js (MIT), KhronosGroup/KTX-Software (Apache-2.0), BinomialLLC/basis_universal (Apache-2.0), AcademySoftwareFoundation/MaterialX (Apache-2.0), AcademySoftwareFoundation/OpenTimelineIO (Apache-2.0), and AcademySoftwareFoundation/OpenColorIO (BSD-3-Clause).

B. Explicit License & Abandonware Quarantine List (Blocked by Gate)

Copyleft / Source-Available Contamination Blocked: GPL-3.0 (@raydium-io/raydium-sdk-v2, pancake-frontend, Uniswap interface), LGPL-2.1+/LGPL-3.0 static browser bundling (donalffons/opencascade.js, safe-smart-account—use manifold-3d Apache-2.0 instead for solid CAD), and BUSL-1.1 (v4-core).

Academic Non-Commercial Repos Blocked: Inria graphdeco-inria/gaussian-splatting, naver/dust3r, and SMPL-X are strictly barred from commercial manufacturing (use clean-room SPZ v2 / gsplat Apache-2.0 / three-vrm MIT).

Modified Custom Licenses Flagged for Tooling Isolation: PixarAnimationStudios/OpenUSD uses the Tomorrow Open Source Technology License 1.0 (a modified Apache-style license with custom Section 6 trademark terms); keep OpenUSD strictly as an offline studio interchange/archival format rather than embedding C++ USD libraries into buyer web packages.

Archived Dependencies Blocked: resonance-audio/resonance-audio-web-sdk (archived read-only April 19, 2026) is excluded in favor of native W3C Web Audio PannerNode/ConvolverNode DSP.

C. Runtime Security & Supply-Chain Controls

Zero-innerHTML & Prototype-Pollution Lock (PG-048): All satellite, leader-line, bullet, and parchment UI renders exclusively through SafeDOMRenderer.mjs (createElement, createElementNS, .textContent, strict /^#[0-9A-Fa-f]{6}$/ color regex, recursive __proto__/constructor stripping).

Zero-Network Offline Purity (PG-011 & G05): Shipped worlds and Stage-1/Stage-2 packages execute with 0 external http:///https:// requests, 0 CDN <script> tags, and 0 telemetry beacons.

Static Capability & Custody Firewall: Every build passes CRUCIBLE-ADVERSARY (Job 05) static AST scanning (blocking eval, new Function, unauthorized storage/network sinks) and preserves World 28's non-custodial Mainnet Kill-Switch.

9. Proposed Isolated Reference Implementations (Awaiting Clearance)

No manufacturing has been started. Upon your review and Guardian/Muse sign-off, we recommend clearing four isolated, high-leverage reference implementations in sequence—each reusing Exam 027 and Exam 028 without duplication:

Candidate RI-01 — @provadia/signature-revelation-director (v0.1.0): Wraps @provadia/living-architecture-mechanism v1.0.1 (fb46149f... preserved hash-identical) to complete the 7-state signature sequence (PRESENT → AWAKEN → SEPARATE → REVEAL → EXPLAIN → DEMONSTRATE → REASSEMBLE), adding illuminated world-anchored tip dots, structured bullet drawers, interactive DEMONSTRATE live callbacks, and the XSS-safe Magical Parchment renderer.

Candidate RI-02 — @provadia/world-style-dna-and-canon-registry (v0.1.0): Implements WorldStyleDNA schemas for three contrasting benchmark worlds (Scene 1 Entrance Plaza, WA02 Grand Library, and W28 Sovereign Finance Citadel), the world_brick_adapter.v3 socket validator, and the automated G-IDENTITY anti-homogenization similarity gate proving two worlds built by the same studio remain visually unmistakable.

Candidate RI-03 — @provadia/mani-scene-compiler (v0.1.0): Standalone offline compiler + ThreeCompatShim (r128 ↔ 0.187.0) that bundles any Native Architecture Toolkit + Signature Revelation Director scene into a single zero-error MANI HTML candidate (cameraMode: 'preserve-host', Scene 1 Solnik-exclusion lock, reversible manifest hash) ready for live MANI MCP test validation on your workstation.

Candidate RI-04 — @provadia/nav-acoustic-interior-pack (v0.1.0): Combines @provadia/interior-chamber-composer, @provadia/nav-collision-foundry (BVH 1.65m walk + offline @recast-navigation/wasm navmesh baking), and @provadia/acoustic-sanctuary-weaver (native Web Audio HRTF + room impulse synthesis) on a multi-chamber test sanctuary.

IV. Examination Standards & Twenty-Year Generational Evolution

10. Examination & Acceptance Standards (Mechanical Delivery Gate CMS-GATE-v1)

No PCMS module, world structure, or commercial exhibition clears examination without 100% automated [PASS] verdicts from an isolated clean-room unpack:

Gate ID | Examination Domain | Measurable Acceptance Threshold
CMS-G01 | Function Before Decoration & Determinism | Every interactive stratum executes real computation in DEMONSTRATE; 240 Hz substep state hash matches across 24 / 30 / 60 / 120 FPS (0.00e+0 max float drift).
CMS-G02 | 7-State Signature & Exact Restoration | Full traversal PRESENT → AWAKEN → SEPARATE → REVEAL → EXPLAIN → DEMONSTRATE → REASSEMBLE across 25 cycles restores all nested Matrix4 elements within 0.00e+0 (PG-046) with 0 px satellite/parchment collision.
CMS-G03 | Component Identity & Watertight Geometry | 0 non-manifold edges on solid artifacts, 0 NaN tangents (PG-051), 0 glTF 2.0 validator errors, and 100% of extras.provadiaComponent nodes/pivots preserved across LOD0–LOD3 .glb round-trip (PG-053).
CMS-G04 | Walkability, Portal & NavMesh Integrity | Continuous 1.65m capsule traversal from entrance threshold through all interior chambers/stairs (0 riser snags, 0 void falls) + 100% connected navmesh graph across all visitor/Solnik stations.
CMS-G05 | Anti-Homogenization (WorldStyleDNA) | Signed WorldStyleDNA present; cross-world silhouette, material-triad EMD, and ornament-profile overlap stay strictly below G-IDENTITY collision thresholds; Scene 1 enforces 0 Solnik/UI presence.
CMS-G06 | 4K Visual, Text-Free Cinema & -30 dB Audio | Evidence plates and exact 42.000s (24/1 fps) walkthrough film verified via ffprobe at 3840x2160, 0 OCR-detected generated text/QR artifacts in video frames, and integrated audio loudness >= -30.0 dBFS.
CMS-G07 | Mobile Elasticity & Accessibility | 0 px horizontal/vertical UI overflow across 320 / 375 / 390 / 430 / 1440 px viewports; mobile LOD2 triangle reduction >= 65%; prefers-reduced-motion instant settle; WCAG >= 4.5:1 parchment contrast.
CMS-G08 | Security, Provenance & Hash Preservation | 0 innerHTML/eval sinks (PG-048), 0 external URLs (PG-011), 100% pinned permissive SPDX licenses + SRI hashes (PG-047/050), PG-009 prior-version SHA256SUMS bit-identical, and END-OF-DELIVERY manifest complete.

11. Five-, Ten- & Twenty-Year Evolution Architecture (2026–2046)

Because canonical authority lives in declarative PCMS manifests, parametric solid recipes, MaterialX graphs, and hash-chained provenance ledgers—not in transient browser APIs—PROVADIA's 28 worlds will outlive every rendering engine generation without manual asset reconstruction:

Horizon | Computing & Media Substrate | How PCMS Adapts Without Rebuilding Worlds or Products
Years 1–5 (2026–2031) WebGPU, Hybrid Splats & Autonomous M2M Production | Universal WebGPU compute shaders, mobile hardware raytracing, compressed dynamic 3DGS/SPZ v3, and local multi-agent MCP workstations. | Swap only the Plane 5 runtime backend (WebGL2 → WebGPU compute culling & hardware ray-traced gold/water reflections) and compile existing CivilizationAssetManifest packages to WebXR headsets and mobile browsers unchanged.
Years 5–10 (2031–2036) OpenUSD Interoperability, Spatial Glasses & Neural PBR | Lightweight everyday AR/spatial eyewear, OpenUSD + MaterialX universal spatial web transports (MOQT / Iroh content-addressed P2P), and real-time neural radiance/relighting caches. | Add a Plane 5 USDZ / OpenUSD Stage Compiler reading the exact same WorldStyleDNA, ComponentIdentityEnvelope, and ServiceSocketContract manifests—turning every existing monument and product into a room-scale spatial artifact with zero re-modeling.
Years 10–20 (2036–2046) Holographic Lightfields, Tactile Interfaces & Sovereign Archival Permanence | Volumetric lightfield displays, direct neural/eye-gaze spatial interfaces, post-quantum cryptographic ledgers, and multi-decade cultural archival standards. | Parametric manifold-3d CSG recipes and spline ornament grammars tessellate to arbitrary sub-micron or lightfield densities on demand; VERITAS-PROVER / W28 envelopes upgrade cleanly to post-quantum signatures (ML-DSA); and zero-dependency ESM/WASM sources remain deterministically executable under any standards-compliant VM.

(Workspace check on your queued starter prompt from 00:10:25: your Devices & Appliances Warranty Log is already current with 36 items logged from Gmail, 0 warranties expiring in the next few months—only the FOSSiBOT F2400 remains active through 2029-07-06, with per-device serial-number locations noted in Column D—and zero new receipts since yesterday; say the word if you want a Calendar reminder added before 2029-07-06.)

Which isolated reference implementation—RI-01 (@provadia/signature-revelation-director 7-state + Magical Parchment engine), RI-02 (WorldStyleDNA + G-IDENTITY anti-homogenization registry), RI-03 (@provadia/mani-scene-compiler), or a downloadable PROVADIA_CMS_001_ARCHITECTURE.md archive—do you want cleared first?

Complete
