# Stagecraft Kernel — House-Stack Adaptation (PCN-20261129-0044)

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
  'loop-ambient', 'spline-walk', 'fade-ring', 'particle-drift', 'horizon-slide',
  'loop-ambient', 'spline-walk', 'fade-ring', 'particle-drift', 'horizon-slide',
  'loop-ambient', 'spline-walk', 'fade-ring', 'particle-drift', 'horizon-slide',
  'loop-ambient', 'spline-walk', 'fade-ring', 'particle-drift', 'horizon-slide',
  'loop-ambient', 'spline-walk', 'fade-ring', 'vault-static'
];

function ringFor(n) {
  if (n <= 5) return RING.INNER;
  if (n <= 10) return RING.MIDDLE;
  if (n <= 15) return RING.OUTER;
  if (n <= 20) return RING.THRESHOLD;
  return RING.BEYOND;
}

function connectedDoorsFor(n) {
  const prev = n === 1 ? 24 : n - 1;
  const next = n === 24 ? 1 : n + 1;
  const bridge = n <= 19 ? n + 5 : n - 19;
  return Array.from(new Set([prev, next, bridge])).sort((a, b) => a - b);
}

function buildWorld(n) {
  const isVault = n === 24;
  return Object.freeze({
    id: `world-${String(n).padStart(2, '0')}`,
    number: n,
    title: isVault ? 'The Golden Vault' : `World ${String(n).padStart(2, '0')}`,
    ring: ringFor(n),
    tier: DOOR_TIER,
    sealState: isVault
      ? SEAL_STATE.SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION
      : SEAL_STATE.OPEN,
    palette: PALETTE_PRESETS[n - 1],
    transitMask: TRANSIT_MASKS[n - 1],
    connectedDoors: connectedDoorsFor(n),
  });
}

export const WORLDS = Object.freeze(
  Array.from({ length: 24 }, (_, i) => buildWorld(i + 1))
);

export function verifyManifest() {
  const required = [
    'id', 'number', 'title', 'ring', 'tier', 'sealState',
    'palette', 'transitMask', 'connectedDoors'
  ];

  if (WORLDS.length !== 24) {
    throw new Error(`Expected 24 worlds, got ${WORLDS.length}`);
  }

  for (const world of WORLDS) {
    for (const key of required) {
      if (!(key in world)) {
        throw new Error(`World ${world.id} missing field ${key}`);
      }
    }
  }

  const sealed = WORLDS.filter(
    (w) => w.sealState === SEAL_STATE.SEALED_BY_FOUNDER_ORDER_UNTIL_REACTIVATION
  );
  if (sealed.length !== 1 || sealed[0].number !== 24) {
    throw new Error('Golden Vault must be exactly door 24 and sealed');
  }

  return true;
}
```

---

## `solnik-bridge-adapter.js`

```javascript
/**
 * @typedef {Object} SolnikPayload
 * @typedef {Object} VisemeFrame
 */

export const HOSTINGER_BRAIN_ID = 'PCN-0029';

// ADAPTATION NOTE: The exact Hostinger brain URL is not in this brief.
// Default below is a relative seed; override via constructor options.
export const HOSTINGER_BRAIN_ENDPOINT = '/api/brain/PCN-0029';
export const CONSENT_STORAGE_KEY = '__solnik_consent_granted';

// ADAPTATION NOTE: The precise identifier strip list from the TS original
// is not in brief. This conservative default covers common persistent IDs.
const PERSISTENT_IDENTIFIER_FIELDS = Object.freeze([
  'accountId', 'userId', 'email', 'phone', 'ip', 'fingerprint',
  'deviceId', 'clientId', 'sessionId', 'visitorId', 'identityToken'
]);

export class SolnikBridgeAdapter {
  /**
   * @param {Object} [options]
   * @param {string} [options.endpoint]
   */
  constructor(options = {}) {
    this.endpoint = options.endpoint || HOSTINGER_BRAIN_ENDPOINT;
    this.consentGranted = false;
    this.accountId = null;
    this.loadConsent();
  }

  loadConsent() {
    try {
      this.consentGranted =
        typeof window !== 'undefined' &&
        window.localStorage &&
        window.localStorage.getItem(CONSENT_STORAGE_KEY) === 'true';
    } catch (e) {
      this.consentGranted = false;
    }
    if (!this.consentGranted) {
      this.accountId = null;
    }
  }

  /**
   * @param {boolean} granted
   * @param {string|null} [accountId]
   */
  setConsent(granted, accountId = null) {
    this.consentGranted = !!granted;
    this.accountId = granted && accountId ? accountId : null;

    try {
      if (typeof window !== 'undefined' && window.localStorage) {
        // Only the boolean consent flag is persisted; identifiers stay in-memory.
        window.localStorage.setItem(
          CONSENT_STORAGE_KEY,
          this.consentGranted ? 'true' : 'false'
        );
      }
    } catch (e) {
      // storage unavailable; consent remains in-memory only
    }
  }

  getConsentMemory() {
    return Object.freeze({
      consentGranted: this.consentGranted,
      accountId: this.accountId,
      brainId: HOSTINGER_BRAIN_ID,
    });
  }

  /**
   * Strip persistent identifiers unless consent is granted AND an accountId is present.
   * @param {SolnikPayload} payload
   * @returns {SolnikPayload}
   */
  stripPayload(payload) {
    if (payload === null || typeof payload !== 'object') {
      return payload;
    }
    const allowed =
      this.consentGranted === true &&
      typeof this.accountId === 'string' &&
      this.accountId.length > 0;

    return this._strip(payload, allowed);
  }

  _strip(value, allowed) {
    if (Array.isArray(value)) {
      return value.map((v) => this._strip(v, allowed));
    }
    if (value !== null && typeof value === 'object') {
      const out = {};
      for (const key of Object.keys(value)) {
        if (!allowed && PERSISTENT_IDENTIFIER_FIELDS.includes(key)) {
          continue; // strip persistent identifier
        }
        out[key] = this._strip(value[key], allowed);
      }
      return out;
    }
    return value;
  }

  /**
   * Send to the single Hostinger brain PCN-0029.
   * @param {SolnikPayload} payload
   * @returns {Promise<Response>}
   */
  async send(payload) {
    if (typeof fetch !== 'function') {
      throw new Error('FETCH_UNAVAILABLE');
    }
    const body = this.stripPayload(payload);
    return fetch(this.endpoint, {
      method: 'POST',
      headers: {
        'Content-Type': 'application/json',
        'X-Solnik-Brain-ID': HOSTINGER_BRAIN_ID,
      },
      body: JSON.stringify(body),
    });
  }

  /**
   * ADAPTATION NOTE: The original TS FFT/viseme implementation is not in brief.
   * This method provides a Goertzel-based five-band approximation so the
   * adapter interface can be exercised without external dependencies.
   * @param {Float32Array|number[]} samples
   * @param {number} [sampleRate]
   * @returns {VisemeFrame[]}
   */
  computeVisemes(samples, sampleRate = 44100) {
    if (!(samples instanceof Float32Array) && !Array.isArray(samples)) {
      throw new TypeError('computeVisemes expects a Float32Array or numeric array');
    }
    const frameSize = 512;
    const hopSize = 256;
    const bands = [500, 1000, 2000, 3000, 4000];
    const visemeMap = [
      'silence', 'A', 'E', 'I', 'O', 'U', 'M', 'F'
    ];
    const frames = [];

    for (let start = 0; start + frameSize <= samples.length; start += hopSize) {
      const energies = bands.map((f) =>
        this._goertzel(samples, start, frameSize, f, sampleRate)
      );
      const maxE = Math.max(...energies, 1e-12);
      const normalized = energies.map((e) => e / maxE);
      const peak = normalized.indexOf(Math.max(...normalized));
      const viseme = visemeMap[Math.min(peak + 1, visemeMap.length - 1)];

      frames.push(
        Object.freeze({
          frameIndex: frames.length,
          sampleStart: start,
          viseme,
          energies: Object.freeze([...normalized]),
        })
      );
    }

    return Object.freeze(frames);
  }

  _goertzel(samples, start, length, targetFreq, sampleRate) {
    const k = Math.round((length * targetFreq) / sampleRate);
    const omega = (2 * Math.PI * k) / length;
    const coeff = 2 * Math.cos(omega);
    let s1 = 0;
    let s2 = 0;

    for (let i = start; i < start + length; i++) {
      const s0 = samples[i] + coeff * s1 - s2;
      s2 = s1;
      s1 = s0;
    }

    const power = s2 * s2 + s1 * s1 - coeff * s1 * s2;
    return Math.sqrt(Math.max(power, 0));
  }
}
```

---

## `universal-specimen-engine.js`

```javascript
/**
 * @typedef {Object} Specimen
 * @property {string} id
 * @property {string} name
 * @property {string} kind
 * @property {number} basePrice
 * @property {string[]} [media]
 * @property {string} [description]
 *
 * @typedef {Object} CommerceGateInput
 * @property {boolean} publicReleaseApproved
 * @property {boolean} paymentGateApproved
 * @property {string|null} examinerVerdictId
 */

export const GATE_STATE = Object.freeze({
  HELD: 'HELD',
  OPEN: 'OPEN',
});

export const COMMERCE_REASON = Object.freeze({
  PUBLIC_RELEASE_PENDING: 'PUBLIC_RELEASE_PENDING',
  PAYMENT_GATE_PENDING: 'PAYMENT_GATE_PENDING',
  EXAMINER_VERDICT_PENDING: 'EXAMINER_VERDICT_PENDING',
});

export class UniversalSpecimenEngine {
  /**
   * @param {Specimen[]} [seedSpecimens]
   */
  constructor(seedSpecimens = []) {
    /** @type {Map<string, Specimen>} */
    this.registry = new Map();
    seedSpecimens.forEach((s) => this.registerSpecimen(s));
  }

  /**
   * @param {Specimen} specimen
   */
  registerSpecimen(specimen) {
    if (!specimen || typeof specimen.id !== 'string') {
      throw new TypeError('Specimen requires string id');
    }
    if (typeof specimen.name !== 'string') {
      throw new TypeError('Specimen requires string name');
    }
    if (typeof specimen.kind !== 'string') {
      throw new TypeError('Specimen requires string kind');
    }
    if (
      typeof specimen.basePrice !== 'number' ||
      Number.isNaN(specimen.basePrice) ||
      specimen.basePrice < 0
    ) {
      throw new TypeError('Specimen requires non-negative numeric basePrice');
    }
    this.registry.set(specimen.id, Object.freeze({ ...specimen }));
  }

  /**
   * @param {string} id
   * @returns {Specimen|null}
   */
  getSpecimen(id) {
    return this.registry.get(id) || null;
  }

  /**
   * Build a PDP-style passport for a specimen.
   * @param {Specimen} specimen
   * @param {string} gateState
   * @param {string[]} [heldReasons]
   * @returns {Object}
   */
  buildPassport(specimen, gateState, heldReasons = []) {
    return Object.freeze({
      specimenId: specimen.id,
      name: specimen.name,
      kind: specimen.kind,
      basePrice: specimen.basePrice,
      media: Array.isArray(specimen.media) ? specimen.media : [],
      description: typeof specimen.description === 'string' ? specimen.description : '',
      gateState,
      heldReasons,
      issuedAt: new Date().toISOString(),
    });
  }

  /**
   * Summon a specimen only if all commerce gates are approved.
   * Purchasing remains CLOSED (HELD) otherwise.
   * @param {string} specimenId
   * @param {CommerceGateInput} gateInput
   * @returns {{summoned: boolean, gateState: string, passport: Object|null, heldReasons: string[]}}
   */
  summonSpecimen(specimenId, gateInput = {}) {
    const specimen = this.getSpecimen(specimenId);
    if (!specimen) {
      return {
        summoned: false,
        gateState: GATE_STATE.HELD,
        passport: null,
        heldReasons: ['SPECIMEN_NOT_FOUND'],
      };
    }

    const { publicReleaseApproved, paymentGateApproved, examinerVerdictId } =
      gateInput || {};

    const heldReasons = [];

    if (publicReleaseApproved !== true) {
      heldReasons.push(COMMERCE_REASON.PUBLIC_RELEASE_PENDING);
    }
    if (paymentGateApproved !== true) {
      heldReasons.push(COMMERCE_REASON.PAYMENT_GATE_PENDING);
    }
    if (
      !examinerVerdictId ||
      typeof examinerVerdictId !== 'string' ||
      examinerVerdictId.length === 0
    ) {
      heldReasons.push(COMMERCE_REASON.EXAMINER_VERDICT_PENDING);
    }

    if (heldReasons.length > 0) {
      return {
        summoned: false,
        gateState: GATE_STATE.HELD,
        passport: this.buildPassport(specimen, GATE_STATE.HELD, heldReasons),
        heldReasons,
      };
    }

    return {
      summoned: true,
      gateState: GATE_STATE.OPEN,
      passport: this.buildPassport(specimen, GATE_STATE.OPEN, []),
      heldReasons: [],
    };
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
  <title>Stagecraft Kernel — House-Stack Self-Test</title>
  <style>
    body {
      font-family: system-ui, -apple-system, BlinkMacSystemFont, sans-serif;
      margin: 2rem;
      background: #0b0c10;
      color: #c5c6c7;
    }
    h1 { color: #66fcf1; }
    pre {
      background: #1f2833;
      padding: 1rem;
      border-radius: 6px;
      overflow: auto;
      white-space: pre-wrap;
      line-height: 1.5;
    }
  </style>
</head>
<body>
  <h1>Stagecraft Kernel — House-Stack Self-Test</h1>
  <p>Open the browser console for additional detail.</p>
  <pre id="results">Running self-test…</pre>

  <!-- PCN-0018: zero <video controls> anywhere in this foundation build. -->
  <script type="module" src="./self-test.js"></script>
</body>
</html>
```

---

## `self-test.js`

```javascript
import { UniverseKernel, SEAL_STATE, FOUNDER_KEY } from './universe-kernel.js';
import { WORLDS, verifyManifest } from './manifest-seed.js';
import { SolnikBridgeAdapter, HOSTINGER_BRAIN_ID } from './solnik-bridge-adapter.js';
import { UniversalSpecimenEngine, GATE_STATE, COMMERCE_REASON } from './universal-specimen-engine.js';

const resultsEl = document.getElementById('results');
const tests = [];

function log(message) {
  resultsEl.textContent += message + '\n';
}

function pass(name, detail = '') {
  tests.push({ name, status: 'PASS', detail });
  log(`PASS: ${name}`);
}

function fail(name, detail = '') {
  tests.push({ name, status: 'FAIL', detail });
  log(`FAIL: ${name} — ${detail}`);
}

function assert(condition, name, detail = '') {
  if (condition) pass(name, detail);
  else fail(name, detail);
}

function run() {
  resultsEl.textContent = '';

  try {
    verifyManifest();
    log('Manifest verified: 24 worlds, Golden Vault sealed at door 24.');
  } catch (e) {
    fail('Manifest verification', e.message);
    return;
  }

  const kernel = new UniverseKernel(WORLDS);

  // 1. Traverse to a normal world.
  const normal = kernel.canTraverse(1, 2);
  assert(
    normal.ok === true && normal.route && normal.route.includes('/2/'),
    'Normal traverse (1 → 2)',
    JSON.stringify(normal)
  );

  // 2. Traverse to the sealed vault must refuse DEFERRED_FOUNDER_KEY.
  const vaultNumber = kernel.getGoldenVaultNumber();
  assert(
    vaultNumber === 24,
    'Golden Vault registered as door 24'
  );

  const sealed = kernel.canTraverse(
    vaultNumber - 1,
    vaultNumber,
    FOUNDER_KEY.DEFERRED_FOUNDER_KEY
  );
  assert(
    sealed.ok === false &&
      sealed.reason === 'GOLDEN_BRICK_VAULT_REFUSED_BY_FOUNDER_ORDER',
    'Sealed vault refuses DEFERRED_FOUNDER_KEY',
    JSON.stringify(sealed)
  );

  const sealedNoKey = kernel.canTraverse(1, vaultNumber);
  assert(
    sealedNoKey.ok === false,
    'Sealed vault refuses traversal without key',
    JSON.stringify(sealedNoKey)
  );

  // 3. Prefetch adjacency.
  const adj = kernel.prefetchAdjacency(1);
  assert(
    Array.isArray(adj) &&
      adj.length >= 2 &&
      adj.every((r) => r.startsWith('#/stagecraft/door/')),
    'Prefetch adjacency for door 1 returns routes',
    JSON.stringify(adj)
  );

  // 4. Consent-stripped payload shape.
  const bridge = new SolnikBridgeAdapter();
  bridge.setConsent(false);

  const dirtyPayload = {
    accountId: 'ACCT-123',
    event: 'test',
    metadata: {
      email: 'a@example.com',
      userId: 'U-1',
      note: 'keep me',
    },
  };

  const stripped = bridge.stripPayload(dirtyPayload);
  assert(
    stripped.accountId === undefined &&
      stripped.metadata.email === undefined &&
      stripped.metadata.userId === undefined &&
      stripped.event === 'test' &&
      stripped.metadata.note === 'keep me',
    'Identifiers stripped when consent is false',
    JSON.stringify(stripped)
  );

  bridge.setConsent(true, 'ACCT-123');
  const allowed = bridge.stripPayload(dirtyPayload);
  assert(
    allowed.accountId === 'ACCT-123' &&
      allowed.metadata.email === 'a@example.com' &&
      allowed.metadata.userId === 'U-1',
    'Identifiers allowed when consentGranted && accountId present',
    JSON.stringify(allowed)
  );

  // 5. Specimen summon with gates held.
  const engine = new UniversalSpecimenEngine([
    {
      id: 'specimen-001',
      name: 'Aurelia Moth',
      kind: 'fauna',
      basePrice: 100,
      media: [],
      description: 'Bioluminescent specimen.',
    },
  ]);

  const heldSummon = engine.summonSpecimen('specimen-001', {
    publicReleaseApproved: true,
    paymentGateApproved: false,
    examinerVerdictId: '',
  });
  assert(
    heldSummon.summoned === false &&
      heldSummon.gateState === GATE_STATE.HELD &&
      heldSummon.heldReasons.includes(COMMERCE_REASON.PAYMENT_GATE_PENDING) &&
      heldSummon.heldReasons.includes(COMMERCE_REASON.EXAMINER_VERDICT_PENDING),
    'Specimen summon HELD when gates are incomplete',
    JSON.stringify(heldSummon)
  );

  const openSummon = engine.summonSpecimen('specimen-001', {
    publicReleaseApproved: true,
    paymentGateApproved: true,
    examinerVerdictId: 'VERDICT-7',
  });
  assert(
    openSummon.summoned === true &&
      openSummon.gateState === GATE_STATE.OPEN &&
      openSummon.passport !== null,
    'Specimen summon OPEN when all gates approved',
    JSON.stringify(openSummon)
  );

  // Non-negotiable: only one brain target.
  assert(
    HOSTINGER_BRAIN_ID === 'PCN-0029',
    'Solnik bridge targets only PCN-0029'
  );

  log('\nSelf-test complete.');
  log(JSON.stringify(tests, null, 2));
}

run();
```

---

## How to examine

1. Save the five files above into a single directory.
2. Open `self-test.html` in any modern browser via a static server (GitHub Pages, `python -m http.server`, etc.).
3. The page will run the five required exercises and print `PASS`/`FAIL` lines.
4. There is no build step; modules load directly as `type="module"` scripts.
