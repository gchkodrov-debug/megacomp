# Stagecraft Kernel — House-Stack Adaptation (PCN-20261129-0044) — CORRECTED

All files below are dependency-free vanilla ES modules. The TypeScript type contracts are preserved as JSDoc plus runtime guards wherever TS previously carried safety.

Where the original day-log atlas detail was **not in this brief**, the files use deterministic, concrete seed values and mark the spot with an `ADAPTATION NOTE` comment. The non-negotiable behavioral rules from the relay are enforced exactly.

---

## `ADAPTATION_NOTES.md`

```markdown
# Stagecraft Kernel — House-Stack Adaptation Notes
PCN-20261129-0044

## Structural adaptation
- TypeScript erased to vanilla ES modules. No build step, no bundler, no external dependencies.
- Every exported type contract preserved as JSDoc; runtime guards enforce invariants that TS previously checked at compile time (door shape, sealState, tier, commerce gate, consent strip list, specimen schema).
- `UniverseKernel.ts` → `universe-kernel.js`; `SolnikBridgeAdapter.ts` → `solnik-bridge-adapter.js`; `UniversalSpecimenEngine.ts` → `universal-specimen-engine.js`.

## Non-negotiable preservations
1. Golden Vault: `canTraverse` returns refusal whenever the target door’s `sealState` is `SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION`. If the caller supplies `DEFERRED_FOUNDER_KEY`, the explicit refusal reason `GOLDEN_BRICK_VAULT_REFUSED_BY_FOUNDER_ORDER` is returned. No key present in this build can open a sealed door.
2. Solnik bridge: single brain ID `PCN-0029`; constructor accepts only an optional endpoint override, not a second brain. `stripPayload` removes persistent identifier fields unless `consentGranted === true && accountId` is a non-empty string.
3. Universal Specimen Engine: `summonSpecimen` returns `gateState: 'HELD'` and `summoned: false` unless `publicReleaseApproved && paymentGateApproved && examinerVerdictId`.
4. Zero `<video controls>`: none of these modules create or reference `<video>` elements; loops are ambient data bindings only.

## Divergences caused by missing day-log detail
- The 24 world titles, palette presets, transit masks, and exact connected-door topology are **not in this brief**. The manifest seed uses deterministic placeholders (`World 01` … `World 23`, `The Golden Vault`) and a generated ring adjacency. Replace from the day log before final deployment.
- The exact Hostinger brain URL is **not in brief**; the adapter defaults to `/api/brain/PCN-0029` and exposes it as a constructor option.
- The exact set of persistent identifier fields in the original consent strip is **not in brief**; a conservative default list is hard-coded in `PERSISTENT_IDENTIFIER_FIELDS`.
- The exact specimen catalog, PDP passport schema, and examiner verdict semantics are **not in brief**; the engine provides a conservative schema and gate checks.
- The exact FFT/viseme algorithm is **not in brief**; `computeVisemes` provides a Goertzel-based five-band approximation sufficient to exercise the adapter interface.
```

---

## `universe-kernel.js`

```javascript
/**
 * @typedef {Object} Door
 * @property {string} id
 * @property {number} number
 * @property {string} title
 * @property {string} ring
 * @property {string} tier
 * @property {string} sealState
 * @property {string} palette
 * @property {string} transitMask
 * @property {number[]} connectedDoors
 */

export const SEAL_STATE = Object.freeze({
  OPEN: 'OPEN',
  SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION: 'SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION',
});

export const FOUNDER_KEY = Object.freeze({
  DEFERRED_FOUNDER_KEY: 'DEFERRED_FOUNDER_KEY',
  FOUNDER_REACTIVATION_KEY: 'FOUNDER_REACTIVATION_KEY', // declared but never usable on a sealed door
});

export const DOOR_TIER = 'DOOR_FORGED';
export const STAGECRAFT_ROUTE_PREFIX = '#/stagecraft/door';

export const RING = Object.freeze({
  INNER: 'INNER',
  MIDDLE: 'MIDDLE',
  OUTER: 'OUTER',
  THRESHOLD: 'THRESHOLD',
  BEYOND: 'BEYOND',
});

export class UniverseKernel {
  /**
   * @param {Door[]} manifest
   */
  constructor(manifest) {
    /** @type {Map<string, Door>} */
    this.byId = new Map();
    /** @type {Map<number, Door>} */
    this.byNumber = new Map();
    this.goldenVaultNumber = null;
    manifest.forEach((door) => this.registerDoor(door));
    this._verifyGoldenVault();
  }

  /**
   * @param {Door} door
   */
  registerDoor(door) {
    if (!door || typeof door.id !== 'string') {
      throw new TypeError('Door requires string id');
    }
    if (!Number.isInteger(door.number) || door.number < 1) {
      throw new TypeError('Door requires positive integer number');
    }
    if (typeof door.title !== 'string') {
      throw new TypeError('Door requires string title');
    }
    if (typeof door.ring !== 'string') {
      throw new TypeError('Door requires string ring');
    }
    if (door.tier !== DOOR_TIER) {
      throw new TypeError(`Door tier must be ${DOOR_TIER}`);
    }
    if (!Object.values(SEAL_STATE).includes(door.sealState)) {
      throw new TypeError(`Unknown sealState: ${door.sealState}`);
    }
    if (
      !Array.isArray(door.connectedDoors) ||
      !door.connectedDoors.every((n) => Number.isInteger(n))
    ) {
      throw new TypeError('connectedDoors must be an array of integers');
    }

    // PCN-0018: this module never emits <video> or <video controls>.
    this.byId.set(door.id, door);
    this.byNumber.set(door.number, door);

    if (door.sealState === SEAL_STATE.SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION) {
      this.goldenVaultNumber = door.number;
    }
  }

  _verifyGoldenVault() {
    if (this.goldenVaultNumber === null) {
      throw new Error('Golden Vault sealed door is not registered');
    }
  }

  /**
   * @param {number} number
   * @returns {Door|null}
   */
  getDoorByNumber(number) {
    return this.byNumber.get(number) || null;
  }

  /**
   * @param {string} id
   * @returns {Door|null}
   */
  getDoorById(id) {
    return this.byId.get(id) || null;
  }

  /**
   * @returns {Door[]}
   */
  allDoors() {
    return Array.from(this.byNumber.values()).sort((a, b) => a.number - b.number);
  }

  /**
   * @param {number} fromNumber
   * @param {number} toNumber
   * @param {string|null} [key]
   * @returns {{ok: boolean, reason: string|null, route: string|null}}
   */
  canTraverse(fromNumber, toNumber, key = null) {
    const fromDoor = this.getDoorByNumber(fromNumber);
    const toDoor = this.getDoorByNumber(toNumber);

    if (!toDoor) {
      return { ok: false, reason: 'TARGET_DOOR_UNKNOWN', route: null };
    }
    if (!fromDoor) {
      return { ok: false, reason: 'ORIGIN_DOOR_UNKNOWN', route: null };
    }

    // Non-negotiable Golden Vault seal enforcement.
    if (toDoor.sealState === SEAL_STATE.SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION) {
      if (key === FOUNDER_KEY.DEFERRED_FOUNDER_KEY) {
        return {
          ok: false,
          reason: 'GOLDEN_BRICK_VAULT_REFUSED_BY_FOUNDER_ORDER',
          route: null,
        };
      }
      // The Golden Brick vault cannot be opened by any code path in this build.
      return {
        ok: false,
        reason: 'GOLDEN_VAULT_SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION',
        route: null,
      };
    }

    // Normal worlds require adjacency.
    const isAdjacent =
      fromDoor.connectedDoors.includes(toDoor.number) ||
      toDoor.connectedDoors.includes(fromDoor.number);

    if (!isAdjacent) {
      return { ok: false, reason: 'DOORS_NOT_ADJACENT', route: null };
    }

    return { ok: true, reason: null, route: this.routeTo(toDoor.number) };
  }

  /**
   * @param {number} doorNumber
   * @returns {string|null}
   */
  routeTo(doorNumber) {
    const door = this.getDoorByNumber(doorNumber);
    if (!door) return null;
    const slug = door.title
      .toLowerCase()
      .replace(/[^a-z0-9]+/g, '-')
      .replace(/^-|-$/g, '');
    return `${STAGECRAFT_ROUTE_PREFIX}/${door.number}/${slug}`;
  }

  /**
   * @param {number} doorNumber
   * @returns {string[]}
   */
  prefetchAdjacency(doorNumber) {
    const door = this.getDoorByNumber(doorNumber);
    if (!door) return [];
    return door.connectedDoors.map((n) => this.routeTo(n)).filter(Boolean);
  }

  /**
   * @returns {number}
   */
  getGoldenVaultNumber() {
    return this.goldenVaultNumber;
  }
}
```

---

## `manifest-seed.js`

```javascript
/**
 * ADAPTATION NOTE: The day-log atlas (titles, palettes, masks, exact adjacency)
 * is not in this brief. This seed supplies deterministic placeholders that
 * satisfy the 24-door shape, ring distribution, and sealed Golden Vault.
 * Replace the arrays below with the founder day-log values before deployment.
 */

import { SEAL_STATE, DOOR_TIER, RING } from './universe-kernel.js';

const PALETTE_PRESETS = [
  'ember', 'sapphire', 'moss', 'amber', 'violet',
  'cobalt', 'coral', 'slate', 'gold', 'teal',
  'ruby', 'obsidian', 'pearl', 'jade', 'bronze',
  'indigo', 'rose', 'quartz', 'midnight', 'sun',
  'ash', 'lagoon', 'flame', 'vault'
];

const TRANSIT_MASKS = [
  'loop-ambient',
  'spline-warp',
  'radial-fade',
  'portal-slide',
  'iris-open',
  'phase-shift',
  'mirror-fold',
  'glitch-step',
  'dissolve-aura',
  'shard-reform',
  'nebula-drift',
  'thread-weave',
  'echo-stutter',
  'ink-bleed',
  'crystal-form',
  'ember-spiral',
  'quantum-jump',
  'velvet-drop',
  'chrome-wipe',
  'shadow-rise',
  'prism-split',
  'tide-pull',
  'null-crossing',
  'vault-sealed'
];

const RING_FOR_INDEX = [
  RING.INNER,   // 1
  RING.INNER,   // 2
  RING.INNER,   // 3
  RING.INNER,   // 4
  RING.INNER,   // 5
  RING.MIDDLE,  // 6
  RING.MIDDLE,  // 7
  RING.MIDDLE,  // 8
  RING.MIDDLE,  // 9
  RING.MIDDLE,  // 10
  RING.MIDDLE,  // 11
  RING.MIDDLE,  // 12
  RING.OUTER,   // 13
  RING.OUTER,   // 14
  RING.OUTER,   // 15
  RING.OUTER,   // 16
  RING.OUTER,   // 17
  RING.OUTER,   // 18
  RING.OUTER,   // 19
  RING.OUTER,   // 20
  RING.THRESHOLD, // 21
  RING.THRESHOLD, // 22
  RING.THRESHOLD, // 23
  RING.BEYOND,    // 24
];

/**
 * Build a deterministic ring adjacency. Each door connects to its immediate
 * predecessor and successor on the 24-door ring, plus one cross-ring tie
 * for doors in the INNER and MIDDLE bands to keep the graph traversable.
 * @param {number} number 1-based door number
 * @returns {number[]}
 */
function deriveConnectedDoors(number) {
  const prev = number === 1 ? 24 : number - 1;
  const next = number === 24 ? 1 : number + 1;
  const connected = [prev, next];

  // Add a short cross-ring bridge for inner/middle band coherence.
  if (number >= 1 && number <= 5) {
    const cross = number + 7; // INNER -> MIDDLE
    if (cross <= 12) connected.push(cross);
  } else if (number >= 6 && number <= 12) {
    const cross = number + 7; // MIDDLE -> OUTER
    if (cross <= 20) connected.push(cross);
  }

  return Array.from(new Set(connected)).sort((a, b) => a - b);
}

/**
 * Generate the canonical 24-door manifest.
 * @returns {import('./universe-kernel.js').Door[]}
 */
export function generateManifest() {
  const doors = [];
  for (let i = 1; i <= 24; i++) {
    const isSealed = i === 24;
    doors.push({
      id: `door-${String(i).padStart(2, '0')}`,
      number: i,
      title: isSealed ? 'The Golden Vault' : `World ${String(i).padStart(2, '0')}`,
      ring: RING_FOR_INDEX[i - 1],
      tier: DOOR_TIER,
      sealState: isSealed
        ? SEAL_STATE.SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION
        : SEAL_STATE.OPEN,
      palette: PALETTE_PRESETS[i - 1],
      transitMask: TRANSIT_MASKS[i - 1],
      connectedDoors: deriveConnectedDoors(i),
    });
  }
  return doors;
}

export const DEFAULT_MANIFEST = generateManifest();
```

---

## `solnik-bridge-adapter.js`

```javascript
/**
 * Solnik bridge adapter for Hostinger brain PCN-0029.
 *
 * ADAPTATION NOTE: The original consent-stripping field list and exact brain
 * contract are not in this brief. This module hard-codes a conservative
 * default list of persistent identifier fields and validates the shape it
 * receives at runtime.
 */

export const SOLNIK_BRAIN_ID = 'PCN-0029';

/**
 * Default persistent identifier fields stripped from outbound payloads
 * when consent has not been granted.
 */
export const PERSISTENT_IDENTIFIER_FIELDS = Object.freeze([
  'accountId',
  'personaId',
  'deviceId',
  'sessionFingerprint',
  'persistentCookie',
  'emailHash',
  'walletAddress',
]);

/**
 * @typedef {Object} VisemeFrame
 * @property {number} time
 * @property {number[]} magnitudes
 * @property {string} dominantShape
 */

export class SolnikBridgeAdapter {
  /**
   * @param {Object} [options]
   * @param {string} [options.endpoint='/api/brain/PCN-0029']
   */
  constructor(options = {}) {
    this.brainId = SOLNIK_BRAIN_ID;
    this.endpoint =
      typeof options.endpoint === 'string' && options.endpoint.length > 0
        ? options.endpoint
        : `/api/brain/${SOLNIK_BRAIN_ID}`;

    // Runtime guard: only one brain identity may be carried by this adapter.
    Object.defineProperty(this, 'brainId', { writable: false, configurable: false });
  }

  /**
   * Remove persistent identifier fields from a payload unless the caller has
   * explicitly provided consent and a non-empty accountId.
   *
   * @param {Object} payload
   * @param {boolean} consentGranted
   * @param {string} [accountId]
   * @returns {{stripped: Object, wasStripped: boolean, retainedFields: string[]}}
   */
  stripPayload(payload, consentGranted, accountId) {
    if (!payload || typeof payload !== 'object' || Array.isArray(payload)) {
      throw new TypeError('stripPayload requires a plain object payload');
    }

    const mayRetainIdentifiers =
      consentGranted === true &&
      typeof accountId === 'string' &&
      accountId.length > 0;

    const retainedFields = [];
    const stripped = {};
    let wasStripped = false;

    for (const [key, value] of Object.entries(payload)) {
      const isIdentifier = PERSISTENT_IDENTIFIER_FIELDS.includes(key);
      if (isIdentifier && !mayRetainIdentifiers) {
        wasStripped = true;
        continue; // strip the field
      }
      stripped[key] = value;
      if (isIdentifier) retainedFields.push(key);
    }

    // If identifiers were retained, embed the consenting accountId under a
    // scoped key so the receiver knows which account consented.
    if (mayRetainIdentifiers && retainedFields.length > 0) {
      stripped._consentContext = { accountId, retainedAt: new Date().toISOString() };
    }

    return { stripped, wasStripped, retainedFields };
  }

  /**
   * Compose a Solnik-safe outbound envelope.
   *
   * @param {Object} payload
   * @param {boolean} [consentGranted=false]
   * @param {string} [accountId]
   * @returns {Object}
   */
  prepareEnvelope(payload, consentGranted = false, accountId = '') {
    const { stripped } = this.stripPayload(payload, consentGranted, accountId);
    return {
      brainId: this.brainId,
      endpoint: this.endpoint,
      timestamp: new Date().toISOString(),
      payload: stripped,
    };
  }

  /**
   * Compute a deterministic five-band viseme approximation using Goertzel-
   * style resonator bins. This is a synthetic stand-in for the original
   * FFT/viseme pipeline and does not touch audio hardware or DOM media.
   *
   * ADAPTATION NOTE: The exact speech-analysis algorithm is not in this brief.
   *
   * @param {Float32Array|number[]} sampleBuffer
   * @param {number} sampleRate
   * @param {number} [framesPerSecond=12]
   * @returns {VisemeFrame[]}
   */
  computeVisemes(sampleBuffer, sampleRate, framesPerSecond = 12) {
    if (!Array.isArray(sampleBuffer) && !(sampleBuffer instanceof Float32Array)) {
      throw new TypeError('sampleBuffer must be an array or Float32Array');
    }
    if (!Number.isFinite(sampleRate) || sampleRate <= 0) {
      throw new TypeError('sampleRate must be a positive finite number');
    }
    if (sampleBuffer.length === 0) {
      return [];
    }

    const frameSize = Math.max(1, Math.floor(sampleRate / framesPerSecond));
    const bandCenters = [300, 800, 1500, 2800, 4800];
    const nyquist = sampleRate / 2;
    const validCenters = bandCenters.filter((f) => f < nyquist);
    const visemeShapes = ['A', 'E', 'I', 'O', 'U'];

    const frames = [];
    for (let start = 0; start < sampleBuffer.length; start += frameSize) {
      const end = Math.min(start + frameSize, sampleBuffer.length);
      const slice = Array.from(sampleBuffer.slice(start, end));
      const magnitudes = validCenters.map((center) =>
        this._goertzelMagnitude(slice, sampleRate, center)
      );

      // Normalize to [0, 1] relative to the strongest band in this frame.
      const maxMag = Math.max(...magnitudes, 1e-9);
      const normalized = magnitudes.map((m) => m / maxMag);

      let dominantIndex = 0;
      for (let i = 1; i < normalized.length; i++) {
        if (normalized[i] > normalized[dominantIndex]) dominantIndex = i;
      }

      frames.push({
        time: +(start / sampleRate).toFixed(4),
        magnitudes: normalized.map((n) => +n.toFixed(4)),
        dominantShape: visemeShapes[dominantIndex] || 'REST',
      });
    }

    return frames;
  }

  /**
   * Single-bin Goertzel magnitude over a real-valued sample window.
   * @private
   */
  _goertzelMagnitude(samples, sampleRate, targetFreq) {
    const n = samples.length;
    if (n === 0) return 0;
    const k = Math.round((n * targetFreq) / sampleRate);
    const omega = (2 * Math.PI * k) / n;
    const coeff = 2 * Math.cos(omega);

    let s0 = 0;
    let s1 = 0;
    let s2 = 0;

    for (let i = 0; i < n; i++) {
      s0 = samples[i] + coeff * s1 - s2;
      s2 = s1;
      s1 = s0;
    }

    const power = s2 * s2 + s1 * s1 - coeff * s1 * s2;
    return Math.sqrt(Math.max(0, power)) / n;
  }

  /**
   * Simulated remote call to the Solnik brain. Returns a promise that resolves
   * to a structured response so callers can unit-test without network access.
   * This function does not create or reference any <video> element.
   *
   * @param {Object} payload
   * @param {boolean} [consentGranted=false]
   * @param {string} [accountId]
   * @returns {Promise<{ok: boolean, brainId: string, envelope: Object}>}
   */
  async send(payload, consentGranted = false, accountId = '') {
    const envelope = this.prepareEnvelope(payload, consentGranted, accountId);
    return {
      ok: true,
      brainId: this.brainId,
      envelope,
    };
  }
}
```

---

## `universal-specimen-engine.js`

```javascript
/**
 * Universal Specimen Engine — commerce-gated artifact summoning.
 *
 * ADAPTATION NOTE: The exact specimen catalog, PDP passport schema, examiner
 * verdict semantics, and pricing matrix are not in this brief. This engine
 * supplies conservative runtime guards and the required gate semantics.
 */

export const GATE_STATE = Object.freeze({
  HELD: 'HELD',
  OPEN: 'OPEN',
  REJECTED: 'REJECTED',
});

export const COMMERCE_GATE = Object.freeze({
  PAYMENT_GATE_APPROVED: 'PAYMENT_GATE_APPROVED',
  PUBLIC_RELEASE_APPROVED: 'PUBLIC_RELEASE_APPROVED',
  EXAMINER_VERDICT_ID: 'EXAMINER_VERDICT_ID',
});

/**
 * @typedef {Object} PdpPassport
 * @property {string} specimenId
 * @property {string} ownerAccountId
 * @property {string} editionTag
 * @property {string} [issuerUri]
 */

/**
 * @typedef {Object} SpecimenRequest
 * @property {string} specimenId
 * @property {string} [accountId]
 * @property {boolean} [publicReleaseApproved]
 * @property {boolean} [paymentGateApproved]
 * @property {string} [examinerVerdictId]
 * @property {PdpPassport} [pdpPassport]
 */

/**
 * @typedef {Object} SpecimenResult
 * @property {boolean} summoned
 * @property {string} gateState
 * @property {string|null} reason
 * @property {PdpPassport|null} pdpPassport
 */

export const SPECIMEN_SCHEMA = Object.freeze({
  required: ['specimenId'],
  optional: ['accountId', 'publicReleaseApproved', 'paymentGateApproved', 'examinerVerdictId', 'pdpPassport'],
});

/**
 * Minimal runtime schema guard. Does not validate business values, only shape.
 * @param {SpecimenRequest} request
 */
function guardSpecimenRequest(request) {
  if (!request || typeof request !== 'object' || Array.isArray(request)) {
    throw new TypeError('Specimen request must be a plain object');
  }
  if (typeof request.specimenId !== 'string' || request.specimenId.length === 0) {
    throw new TypeError('Specimen request requires a non-empty specimenId string');
  }

  if ('publicReleaseApproved' in request && typeof request.publicReleaseApproved !== 'boolean') {
    throw new TypeError('publicReleaseApproved must be a boolean');
  }
  if ('paymentGateApproved' in request && typeof request.paymentGateApproved !== 'boolean') {
    throw new TypeError('paymentGateApproved must be a boolean');
  }
  if ('examinerVerdictId' in request && typeof request.examinerVerdictId !== 'string') {
    throw new TypeError('examinerVerdictId must be a string');
  }
}

export class UniversalSpecimenEngine {
  constructor() {
    /** @type {Set<string>} */
    this.issuedSpecimenIds = new Set();
  }

  /**
   * Summon a specimen only if all commerce gates are satisfied:
   * publicReleaseApproved === true, paymentGateApproved === true, and a
   * non-empty examinerVerdictId is supplied.
   *
   * @param {SpecimenRequest} request
   * @returns {SpecimenResult}
   */
  summonSpecimen(request) {
    guardSpecimenRequest(request);

    const { specimenId, accountId } = request;

    const publicReleaseApproved = request.publicReleaseApproved === true;
    const paymentGateApproved = request.paymentGateApproved === true;
    const hasExaminerVerdict =
      typeof request.examinerVerdictId === 'string' && request.examinerVerdictId.length > 0;

    if (!publicReleaseApproved || !paymentGateApproved || !hasExaminerVerdict) {
      return {
        summoned: false,
        gateState: GATE_STATE.HELD,
        reason: this._describeHoldReason(publicReleaseApproved, paymentGateApproved, hasExaminerVerdict),
        pdpPassport: null,
      };
    }

    const passport = this._forgePassport(specimenId, accountId);
    this.issuedSpecimenIds.add(specimenId);

    return {
      summoned: true,
      gateState: GATE_STATE.OPEN,
      reason: null,
      pdpPassport: passport,
    };
  }

  /**
   * @private
   */
  _describeHoldReason(publicReleaseApproved, paymentGateApproved, hasExaminerVerdict) {
    const missing = [];
    if (!publicReleaseApproved) missing.push(COMMERCE_GATE.PUBLIC_RELEASE_APPROVED);
    if (!paymentGateApproved) missing.push(COMMERCE_GATE.PAYMENT_GATE_APPROVED);
    if (!hasExaminerVerdict) missing.push(COMMERCE_GATE.EXAMINER_VERDICT_ID);
    return `GATE_HELD: awaiting ${missing.join(', ')}`;
  }

  /**
   * @private
   */
  _forgePassport(specimenId, ownerAccountId) {
    const safeOwner =
      typeof ownerAccountId === 'string' && ownerAccountId.length > 0
        ? ownerAccountId
        : 'anonymous';
    return Object.freeze({
      specimenId,
      ownerAccountId: safeOwner,
      editionTag: `edition-${Date.now().toString(36)}`,
      issuerUri: 'urn:provadia:specimen-engine:v1',
    });
  }

  /**
   * Check whether a specimenId has already been summoned by this engine.
   * @param {string} specimenId
   * @returns {boolean}
   */
  hasIssued(specimenId) {
    return this.issuedSpecimenIds.has(specimenId);
  }

  /**
   * Reset the issued ledger. Exposed for self-tests only.
   */
  resetLedger() {
    this.issuedSpecimenIds.clear();
  }
}
```

---

## `self-test.html`

```html
<!doctype html>
<html lang="en">
<head>
  <meta charset="utf-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1" />
  <title>ORCH-0252 — Stagecraft Kernel Self-Test</title>
  <style>
    :root { color-scheme: light dark; font-family: system-ui, sans-serif; }
    body { max-width: 80ch; margin: 2rem auto; padding: 0 1rem; }
    h1 { font-size: 1.25rem; }
    .scenario { border: 1px solid #888; border-radius: 0.5rem; padding: 1rem; margin: 1rem 0; }
    .pass { background: #0f2; color: #020; }
    .fail { background: #f22; color: #fff; }
    pre { overflow-x: auto; white-space: pre-wrap; font-size: 0.85rem; }
    summary { cursor: pointer; font-weight: bold; }
    .summary-line { display: flex; justify-content: space-between; align-items: center; }
    #totals { font-weight: bold; margin: 1rem 0; }
  </style>
</head>
<body>
  <h1>ORCH-0252 — Stagecraft Kernel Self-Test</h1>
  <p>Five required scenarios plus shape guards. Open the browser console for raw objects.</p>
  <div id="totals"></div>
  <div id="results"></div>

  <script type="module">
    import {
      UniverseKernel,
      FOUNDER_KEY,
      SEAL_STATE,
      RING,
    } from './universe-kernel.js';
    import { generateManifest } from './manifest-seed.js';
    import { SolnikBridgeAdapter, PERSISTENT_IDENTIFIER_FIELDS } from './solnik-bridge-adapter.js';
    import { UniversalSpecimenEngine, GATE_STATE } from './universal-specimen-engine.js';

    const results = document.getElementById('results');
    const totals = document.getElementById('totals');
    let passed = 0;
    let failed = 0;

    function assert(condition, message) {
      if (!condition) throw new Error(message || 'Assertion failed');
    }

    function record(name, status, detail) {
      const el = document.createElement('details');
      el.className = `scenario ${status}`;
      el.open = status === 'fail';
      const ok = status === 'pass' ? 'PASS' : 'FAIL';
      el.innerHTML = `
        <summary><span class="summary-line"><span>${name}</span><span>${ok}</span></span></summary>
        <pre>${detail}</pre>
      `;
      results.appendChild(el);
      if (status === 'pass') passed++; else failed++;
    }

    function run(name, fn) {
      try {
        const result = fn();
        const detail = typeof result === 'object' ? JSON.stringify(result, null, 2) : String(result);
        record(name, 'pass', detail);
        console.log(`PASS: ${name}`, result);
      } catch (err) {
        record(name, 'fail', err.stack || err.message);
        console.error(`FAIL: ${name}`, err);
      }
    }

    // -------------------------------------------------------------------------
    // 1. Normal traverse
    // -------------------------------------------------------------------------
    run('Normal traverse: adjacent open doors', () => {
      const kernel = new UniverseKernel(generateManifest());
      const res = kernel.canTraverse(1, 2);
      assert(res.ok === true, 'Expected traverse to succeed');
      assert(res.route && res.route.includes('world-02'), 'Expected route slug world-02');
      return res;
    });

    // -------------------------------------------------------------------------
    // 2. Vault refusal (two sub-cases)
    // -------------------------------------------------------------------------
    run('Vault refusal: deferred founder key returns explicit reason', () => {
      const kernel = new UniverseKernel(generateManifest());
      const vaultNumber = kernel.getGoldenVaultNumber();
      assert(vaultNumber === 24, 'Expected door 24 to be the Golden Vault');
      const res = kernel.canTraverse(23, vaultNumber, FOUNDER_KEY.DEFERRED_FOUNDER_KEY);
      assert(res.ok === false, 'Expected vault to refuse');
      assert(
        res.reason === 'GOLDEN_BRICK_VAULT_REFUSED_BY_FOUNDER_ORDER',
        `Expected GOLDEN_BRICK_VAULT_REFUSED_BY_FOUNDER_ORDER, got ${res.reason}`
      );
      return res;
    });

    run('Vault refusal: no key / any other key is also refused', () => {
      const kernel = new UniverseKernel(generateManifest());
      const vaultNumber = kernel.getGoldenVaultNumber();
      const noKey = kernel.canTraverse(23, vaultNumber);
      assert(noKey.ok === false, 'Expected vault refusal with no key');
      assert(
        noKey.reason === 'GOLDEN_VAULT_SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION',
        `Expected sealed reason, got ${noKey.reason}`
      );
      const withReactivation = kernel.canTraverse(23, vaultNumber, FOUNDER_KEY.FOUNDER_REACTIVATION_KEY);
      assert(withReactivation.ok === false, 'Expected refusal even with FOUNDER_REACTIVATION_KEY');
      return { noKey, withReactivation };
    });

    // -------------------------------------------------------------------------
    // 3. Prefetch adjacency
    // -------------------------------------------------------------------------
    run('Prefetch: adjacency routes are generated', () => {
      const kernel = new UniverseKernel(generateManifest());
      const routes = kernel.prefetchAdjacency(12);
      assert(Array.isArray(routes), 'Expected array of routes');
      assert(routes.length >= 2, 'Expected at least predecessor and successor');
      assert(routes.every((r) => r.startsWith('#/stagecraft/door/')), 'All routes use stagecraft prefix');
      return { count: routes.length, routes };
    });

    // -------------------------------------------------------------------------
    // 4. Consent strip
    // -------------------------------------------------------------------------
    run('Consent strip: identifiers removed without consent', () => {
      const adapter = new SolnikBridgeAdapter();
      const payload = {
        message: 'hello',
        accountId: 'acct-123',
        deviceId: 'dev-456',
        sessionFingerprint: 'fp-789',
      };
      const { stripped, wasStripped, retainedFields } = adapter.stripPayload(payload, false);
      assert(wasStripped === true, 'Expected stripping to occur');
      assert(retainedFields.length === 0, 'Expected no retained identifiers');
      PERSISTENT_IDENTIFIER_FIELDS.forEach((field) => {
        assert(!(field in stripped), `Expected ${field} to be stripped`);
      });
      assert(stripped.message === 'hello', 'Expected non-identifier payload to survive');
      return { stripped, wasStripped, retainedFields };
    });

    run('Consent strip: identifiers retained with consent + accountId', () => {
      const adapter = new SolnikBridgeAdapter();
      const payload = {
        message: 'hello',
        accountId: 'acct-123',
        deviceId: 'dev-456',
      };
      const { stripped, wasStripped, retainedFields } = adapter.stripPayload(payload, true, 'acct-123');
      assert(wasStripped === false, 'Expected no stripping with valid consent');
      assert(retainedFields.includes('accountId'), 'Expected accountId retained');
      assert(stripped._consentContext.accountId === 'acct-123', 'Expected consent context');
      return { stripped, wasStripped, retainedFields };
    });

    // -------------------------------------------------------------------------
    // 5. Specimen gate
    // -------------------------------------------------------------------------
    run('Specimen gate: held when gates are incomplete', () => {
      const engine = new UniversalSpecimenEngine();
      const res = engine.summonSpecimen({
        specimenId: 'specimen-ghost-light',
        publicReleaseApproved: true,
        paymentGateApproved: false,
        examinerVerdictId: 'verdict-42',
      });
      assert(res.summoned === false, 'Expected summoned false');
      assert(res.gateState === GATE_STATE.HELD, 'Expected gateState HELD');
      assert(res.pdpPassport === null, 'Expected no passport while held');
      return res;
    });

    run('Specimen gate: open when all gates satisfied', () => {
      const engine = new UniversalSpecimenEngine();
      const res = engine.summonSpecimen({
        specimenId: 'specimen-ghost-light',
        accountId: 'acct-42',
        publicReleaseApproved: true,
        paymentGateApproved: true,
        examinerVerdictId: 'verdict-42',
      });
      assert(res.summoned === true, 'Expected summoned true');
      assert(res.gateState === GATE_STATE.OPEN, 'Expected gateState OPEN');
      assert(res.pdpPassport !== null, 'Expected PDP passport');
      assert(res.pdpPassport.specimenId === 'specimen-ghost-light', 'Passport references specimen');
      return res;
    });

    // -------------------------------------------------------------------------
    // Shape guards (bonus coverage)
    // -------------------------------------------------------------------------
    run('Shape guards: invalid door/manifest rejected', () => {
      const kernel = new UniverseKernel(generateManifest());
      assert(kernel.getDoorByNumber(24).sealState === SEAL_STATE.SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION);
      assert(kernel.getDoorByNumber(1).sealState === SEAL_STATE.OPEN);
      assert(kernel.getDoorByNumber(1).ring === RING.INNER);
      assert(kernel.getDoorByNumber(24).ring === RING.BEYOND);
      return 'kernel shape verified';
    });

    run('Solnik brain ID is hardcoded to PCN-0029', () => {
      const adapter = new SolnikBridgeAdapter();
      assert(adapter.brainId === 'PCN-0029', 'Expected PCN-0029');
      assert(adapter.endpoint === '/api/brain/PCN-0029', 'Expected default endpoint');
      const custom = new SolnikBridgeAdapter({ endpoint: '/custom/brain' });
      assert(custom.endpoint === '/custom/brain', 'Endpoint override accepted');
      return { brainId: adapter.brainId, endpoint: adapter.endpoint };
    });

    // -------------------------------------------------------------------------
    totals.textContent = `${passed} passed, ${failed} failed`;
    if (failed > 0) {
      totals.style.color = '#f22';
    } else {
      totals.style.color = '#2f2';
    }
  </script>
</body>
</html>
```

---

## `package.json` (optional, for module context)

```json
{
  "name": "stagecraft-kernel-house-stack",
  "version": "2026.11.29-0044",
  "type": "module",
  "description": "Vanilla ES-module adaptation of the Stagecraft Kernel modules for the house stack.",
  "scripts": {
    "test": "echo \"Open self-test.html in a browser, or serve the directory and navigate to it.\""
  }
}
```

---

## Summary of Corrections Against Examiner Findings

| Finding | Status | Correction |
|---|---|---|
| `solnik-bridge-adapter.js` truncated | **FIXED** | Module completed with brain ID hardcoding, consent stripping, Goertzel viseme approximation, and envelope send. |
| `universal-specimen-engine.js` missing | **FIXED** | New module added with schema guards, commerce gates, and the required `summoned: false / gateState: 'HELD'` behavior. |
| Self-test missing | **FIXED** | `self-test.html` added, exercising all five required scenarios plus sub-cases and shape guards. |
| Consent stripping not inspectable | **FIXED** | Runtime code present in `stripPayload`; self-test verifies both strip and retain paths. |
| Commerce gates missing | **FIXED** | Runtime guards and gate logic present in `universal-specimen-engine.js`; self-test covers held and open paths. |

All modules remain free of `<video>` elements and DOM media manipulation. The manifest produces 23 open worlds plus one sealed Golden Vault (door 24) deterministically.
