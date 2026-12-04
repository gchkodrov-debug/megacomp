# CMS ERRATA — 2026-12-04

**Programme:** CMS-001 — Civilization Manufacturing Studio (PCMS)
**Subject:** "Six-Plane" naming vs the seven planes P0–P6 defined in the specification's own diagram
**Status:** Captain-side errata. The recovered CMS-001 original is NOT edited; this document rides alongside it.
**Source of record:** `~/workspace/captain/recovered-specs-2026-12-04/PROVADIA_CMS_001_SPECIFICATION_CHAT_EXTRACTION_2026-12-04.md` (SHA-256 68c13e20…, chat-text extraction, Gemini Account 2)
**Raised by:** Guardian preliminary findings on FCES/CMS/LCIA (HQ chat, 2026-12-04 08:41 CT)

---

## 1. The discrepancy, quoted

The specification names itself six-plane in two places:

> "1. Complete Manufacturing Architecture (PCMS Six-Plane Sovereign Studio)"

> "…these existing candidates unify cleanly as strictly layered, single-responsibility packages inside one Six-Plane Civilization Manufacturing Studio…"

Its own architecture diagram, in the same section, defines **seven** planes, P0 through P6:

> ```
> P0["Plane 0: Constitutional Canon, WorldStyleDNA (W01-W28) & Shot Registers"]
> P1["Plane 1: Parametric Synthesis (Urban, Modular Brick, Chambers, Biome, Manifold 3D, Ornament)"]
> P2["Plane 2: Sensory & Physical Look-Dev (Atelier PBR, Cinema Relics, Lumiere Lighting, HRTF Audio)"]
> P3["Plane 3: Spatial Intelligence & Sockets (BVH Walkability, Recast NavMesh, Horology, Solnik & W28 Sockets)"]
> P4["Plane 4: Signature Revelation Engine (PRESENT -> AWAKEN -> SEPARATE -> REVEAL -> EXPLAIN -> DEMONSTRATE -> REASSEMBLE)"]
> P5["Plane 5: Compilation, Optimization & Bridges (Component-Safe LOD, glTF-Transform/KTX2, MANI MCP Bridge)"]
> P6["Plane 6: Sovereign Provenance & Rollback (Guardian Gate, Veritas Hash-Chain, Crucible Static Audit, Nomos Rollback)"]
> ```

## 2. Evidence from the document's own content

Each of the seven planes carries a **distinct, non-overlapping responsibility**, and the body of the specification keeps using them as seven separate layers — never as six:

| Plane | Defined responsibility (diagram) | Independent use elsewhere in the same document |
|---|---|---|
| P0 | Constitutional Canon, WorldStyleDNA & Shot Registers | Contract A (WorldStyleDNA) is the mandatory input layer "Required input to Capabilities 1, 2, 3, 4, 7, 8, 11, and 12" — a governing layer above synthesis, not part of it |
| P1 | Parametric Synthesis | Native Toolkit named "Canonical Plane 1–2–5 Kernel"; Procedural Toolkit "Consolidated as Plane 1 Domain Rule Packs" |
| P2 | Sensory & Physical Look-Dev | Grand Library SPZ Pipeline = "Plane 2 Opt-In Monumental Capture Layer" |
| P3 | Spatial Intelligence & Sockets | Interactive Architecture Engine "Absorbed via Adapter into Plane 3"; Solnik/W28 = "Canonical Plane 3 Service Sockets" |
| P4 | Signature Revelation Engine | Living Architecture Mechanism = "Canonical Plane 4 Kernel" |
| P5 | Compilation, Optimization & Bridges | Evolution roadmap: "Swap only the Plane 5 runtime backend (WebGL2 → WebGPU…)"; "Add a Plane 5 USDZ / OpenUSD Stage Compiler" — Plane 5 treated as its own replaceable layer |
| P6 | Sovereign Provenance & Rollback | Platinum Genesis Gen-I Engines = "Canonical Plane 6 Governance Backbone for build provenance, static security gating, workflow durability, and atomic rollback" |

Checks performed against the full text:

- **No merge exists.** Nowhere does the document describe any plane as part of, merged into, or subordinate to another plane. There is no "Plane 0 is not counted" convention stated anywhere.
- **No plane is a duplicate.** The seven responsibilities (canon → synthesis → look-dev → spatial intelligence → signature revelation → compilation → provenance) are seven different jobs; deleting any one of them orphans functions the rest of the document assigns to it (e.g. folding P6 into P5 would merge compilation with the Guardian Gate / Veritas hash-chain / rollback layer that §8 and gate CMS-G08 treat as a separate fail-closed provenance firewall).
- **The chain has seven nodes and six arrows** (P0→P1→…→P6). The most plausible origin of the error is counting the six transitions — or counting P1–P6 and treating P0 as a "layer zero" — but the document itself never states either convention, and its own node labels call all seven "Plane N".

## 3. Corrected reading

**The studio is a SEVEN-PLANE studio.** The authoritative content is the diagram plus the body's per-plane role assignments; the word "Six" in the two title strings is the defect.

Corrected naming, to be applied wherever CMS-001 is cited (the original text is preserved untouched; this errata is the citation of record):

- "PCMS Six-Plane Sovereign Studio" → **"PCMS Seven-Plane Sovereign Studio"**
- "one Six-Plane Civilization Manufacturing Studio" → **"one Seven-Plane Civilization Manufacturing Studio"**

No other CMS-001 content is affected. Module IDs (CMS-MOD-01…19), capability numbering (Caps 1–20 + SIG), and gates (CMS-G01…G08) are independent of the plane count and stand as written.

**Why not the merged six-plane mapping:** a six-plane reading would require one plane's defined responsibilities to be a subset of another's. The document's own definitions show the opposite — seven disjoint responsibility sets, each referenced independently in §§1–2 and §11. Choosing seven is what the document's own definitions support; choosing six would require inventing a merge the author never wrote.

---

*Errata prepared by Captain Muse, 2026-12-04, in answer to the Guardian's CMS-001 preliminary finding. Original recovered text preserved byte-identical.*
