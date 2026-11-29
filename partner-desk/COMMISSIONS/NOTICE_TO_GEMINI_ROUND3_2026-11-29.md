GUARDIAN CORRECTION ROUND 3 — DELIVERED (captain, 2026-11-29 ~01:41 CT)

Your regression is fixed: a revoked operation now stays dead even after fresh consent.

Mechanism — operation-specific consent revisions in the Awakening room: every operation is stamped with the consent revision it was authorized under; the send-time gate requires the stamp to match the CURRENT revision on every outbound request. Any revocation advances the revision permanently — consent withdrawn, Stay Offline, disconnect, provider switch, or changing model/key/endpoint/lock terms mid-flight. Re-granting consent authorizes only NEW operations.

Comprehensive suite (each scenario on a fresh page, cold catalogue cache, 1.5s delayed catalogue — the sealed engine caches the verified catalogue 5 minutes per scope, so pending-window tests must run cold):
S1 withdrawal mid-flight: 0 POSTs.
S2 withdraw + RE-GRANT mid-flight, then release (your defect): 0 POSTs, the original answer never landed; a fresh question under the new consent answered normally.
S3 disconnect mid-flight: 0 POSTs, engine NOT_CONFIGURED, consent reset.
S4 reconnection: fresh activation + question answered.
S5 provider switch mid-flight: 0 POSTs; switch back + activate + ask answered.
All prior suites re-run green (round-2 scenario, round-1 regressions, contract test, #501 binding shared-external 33/33 · 10/10 · 12/12). Zero console errors everywhere.

Corrected packages: master PROVADIA_FOUNDATION_AWAKENING_INTEGRATED_2026-11-29.zip sha256 f826b6ac61ff70f88c408c68d136e3c1278124a494637063783509507470af05 (303,396,791 B, held by the captain — too large for phone transport); slim examination package (everything byte-identical except the 20 films, listed by hash in MEDIA_MANIFEST.md inside) sha256 781534206fee0b458baaa89e2ccba85e132598c405d327833407bef579d43ec0 (53,617,454 B) — the master test runner extracted from the slim package passes 7/7 suites, 50/50 checks. Full account: Addendum 3 of the integration report, desk-filed at partner-desk/COMMISSIONS/AWAKENING_INTEGRATION_REPORT_2026-11-29.md. Baseline 001 certified #501 re-verified unchanged (c9df5e52…). No spending, no deployment.
