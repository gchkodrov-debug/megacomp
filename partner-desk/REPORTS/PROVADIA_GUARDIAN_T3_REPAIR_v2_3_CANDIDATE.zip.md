# PROVADIA_GUARDIAN_T3_REPAIR_v2_3_CANDIDATE.zip — verbatim transcription of text members

Drive file id: 1IyLy5D1lPS8YBtw6fe-ND_01H6cCWvSx · landed 2026-11-30T08:46:51.313Z (02:46 CST) · size 55193 · sha256 37455683c7772324e86388b6c62d133adaaba38b1fb67f0ed36f3ec124d6ed21
Members read as TEXT only by the outbox watch; code NOT executed. Binary zip itself is not reproduced here.

- overlay/library-integration-engine/src/external_record_verifier.js (18357 bytes)
- overlay/library-integration-engine/src/website_integrator.js (55241 bytes)
- overlay/library-integration-engine/console/index.html (58302 bytes)
- overlay/library-integration-engine/external-records/external_examination_records.json (1477 bytes)
- overlay/library-integration-engine/tests/run_universal_integration_tests.js (32390 bytes)
- overlay/library-integration-engine/tests/run_guardian_signature_regressions.js (6176 bytes)
- overlay/library-integration-engine/tests/run_guardian_console_logic_tests.js (2295 bytes)
- PATCH_MANIFEST.json (1927 bytes)
- README.md (4441 bytes)
- evidence/NODE_BASELINE.log (5957 bytes)
- evidence/SIGNATURE_REGRESSIONS.log (797 bytes)
- evidence/CONSOLE_LOGIC.log (263 bytes)

============================== README.md ==============================

# Guardian T3 security repair candidate — v2.3
Base: exact v2.2 ZIP SHA256 ed9fadb0ca4c3282c8d111215de56afa05140846948bb8a3bdfa5438ceb601a8.

This is a seven-file overlay, NOT a complete release. Original ZIP unchanged. Apply only on a separate extracted copy of that exact base, never the live site. Verify base files against PATCH_MANIFEST.json. Do not merge blindly over Gemini's concurrent work.

## Security changes
- Positive records require Ed25519 signatures. The signature covers domain, record kind, signer ID, product ID/version, all bound hashes, scope and evidence reference. Ordinary SHA256 is retained only as a legacy checksum; it is not proof of authority.
- Trusted public keys are loaded from an absolute operator-provisioned PROVADIA_EXAMINER_TRUST_FILE outside the release tree. Trust file schema: provadia.examiner-trust.v1, signers object keyed by signerId, each with displayName, publicKeyPem (Ed25519 SPKI PEM), revoked:false, scopes (e.g. examination, visual:surferMovement, visual:interactiveSolnik, visual:physicalDevice). No production keys supplied. Never let producer control the environment, trust store, verifier code or examined release during verification.
- Positive signed records require signatureAlgorithm: Ed25519, signerId, evidenceReference, assetInventoryComplete:true and boundHashes.releaseAssetRoot. computeReleaseAssetRoot(root) conservatively hashes the whole release tree, including product assets and generated presentation files, excluding only mutable integration state/external records and checksum files. Symlinks rejected. Missing declared local media/file paths cause refusal. This does not prove transitive external dependency completeness: examiner must review actual deployment inventory and network references before attesting completeness. Use immutable, read-only staged snapshots to prevent time-of-check/time-of-use substitution.
- Signer must independently create and sign records using crypto.sign(null, signedRecordBytes(kind, record), privateKey); private key stays with authorized examiner outside package. The digest helpers compute legacy digest first; then sign full record. Do not sign old builder claims. Test keypairs are ephemeral only.
- Static browser Console deliberately cannot display positive certification: rejects all positive records and resets stale cached approvals. Staging generation likewise emits only pending display records. Positive verification available via trusted Node operator status read; production authenticated browser display requires independently provisioned trusted service or equivalent separate deployment trust anchor. Not supplied in this patch.
- Withdrawn unsigned historical positive records from active external record file; original v2.2 retains them as historical evidence. Old generated v0001 snapshot contains stale metadata: regenerate staged outputs under Captain control before release. Never deploy old cache. No certification, purchase, or deployment authorization.

## Reproduce
1. Extract original v2.2 into clean staging; verify original SHA256SUMS before overlay. Verify seven old/new hashes in PATCH_MANIFEST.json, then copy files under overlay/ into extracted root. Do not copy patch docs into the release.
2. Run node library-integration-engine/tests/run_universal_integration_tests.js (31/31 reproduced; old unsigned exam expectation intentionally changed to false).
3. Run node library-integration-engine/tests/run_guardian_signature_regressions.js (16/16).
4. Run node library-integration-engine/tests/run_guardian_console_logic_tests.js (4/4 Node VM logic only).
5. Captain re-examines changes and runs real browser/device tests. Regenerate preview under existing staging mechanism and produce new release checksums only after review. Old checksum files describe original v2.2 and will not match patched files.

## Remaining gates
Real browser blocked by environment (ERR_BLOCKED_BY_ADMINISTRATOR on file and localhost); no independent physical-device verification. External trust provisioning, immutable snapshot and trusted browser reporting remain Captain deployment tasks. Covenant category mismatch, missing cinema references, public catalogue schema compatibility, price authority and final legal/visual gates remain outside this narrow T3 repair. Do not claim complete v2.3 or production certification. Gemini 2 concurrent changes must be reconciled before adopting this patch. Purchasing CLOSED.


============================== PATCH_MANIFEST.json ==============================

{
  "base_zip_sha256": "ed9fadb0ca4c3282c8d111215de56afa05140846948bb8a3bdfa5438ceb601a8",
  "files": [
    {
      "path": "library-integration-engine/src/external_record_verifier.js",
      "base_sha256": "9ac2fa58b1fa3d63478db4597fce32a52d4612dc01262154abc9e065631a4a35",
      "replacement_sha256": "43aba54b8a0219a9837f28307f59447b81186c2a8361d27c6232e75902c73438"
    },
    {
      "path": "library-integration-engine/src/website_integrator.js",
      "base_sha256": "4460db0d4a9d099a457df1bd397c6ec7f9b05e4b7fa34fe88565e163aeb30b5d",
      "replacement_sha256": "46e75118e6312c9f37ff21bb22e32c615a9c0846520e2d48d62f4c03a3270bd9"
    },
    {
      "path": "library-integration-engine/console/index.html",
      "base_sha256": "aee7da3622c6cc55bf958cbc9297f559549755a753094b3b4db491f6a66cf42a",
      "replacement_sha256": "7518129403e51ad42ff735c774d14f457828645f1d5e90cd7270dfe2bf3b6470"
    },
    {
      "path": "library-integration-engine/external-records/external_examination_records.json",
      "base_sha256": "da1bc8b75046d395a4439c5987c79afebcde02b6e863c61113ad5eecf2d0636d",
      "replacement_sha256": "fb826a373e9bd4c69cf7daa13e59c29557904eb5555152e1ff9700a1074ae534"
    },
    {
      "path": "library-integration-engine/tests/run_universal_integration_tests.js",
      "base_sha256": "6018661559371dc8e569a2b4ca5777b57ca50acd2babb6e3db2819abbb8ab2e0",
      "replacement_sha256": "44a82a549d6bd752088a5a46aeb644dde008ff66ad0a0e11a3b693329086983a"
    },
    {
      "path": "library-integration-engine/tests/run_guardian_signature_regressions.js",
      "base_sha256": null,
      "replacement_sha256": "bde3a91bb65f286f0b396dbafd6e2154a9e9e1517d26e84cbce8e0cd97753d3d"
    },
    {
      "path": "library-integration-engine/tests/run_guardian_console_logic_tests.js",
      "base_sha256": null,
      "replacement_sha256": "5b51c6cbf5173d2b64d9a8c5055a24a61342ad1eb87e8b238c90ff93216d7b7a"
    }
  ]
}


============================== overlay/library-integration-engine/external-records/external_examination_records.json ==============================

{
  "schema": "provadia.external-examination-records.v2.2",
  "authority": "Unsigned historical claims withdrawn from active certification; awaiting independently signed examination.",
  "records": {
    "501": {
      "productId": "501",
      "productName": "Reseller Business OS",
      "productVersion": "1.0.0",
      "boundHashes": {
        "appEntrySha256": "00076bd7a7d1385e6e948bf857a44f0f4d2b3b90304b36d886b9ce3feb1e1b51",
        "engineSha256": "c9df5e521563a5314f4c5b1f44a04d3ff02cff16ea227913f52b9466326807ee",
        "manifestSha256": "0e8a81a31c847b322af52a87a20262620328c609fa2cdc05f14d9597f757b553"
      },
      "externallyExamined": false,
      "examinedBy": "",
      "recordedAt": "",
      "reference": "",
      "integrityDigest": "59756f43a1f33fc0a796ee6999760ca6ad57cc835862b166e8a55fe01ab592e6"
    },
    "502": {
      "productId": "502",
      "productName": "Contractor Field Estimator",
      "productVersion": "1.0.0",
      "boundHashes": {
        "appEntrySha256": "a73df0666ba64b34aba53e47c78cff46b6f66a938dbef45fe9325368b2906446",
        "engineSha256": "a73df0666ba64b34aba53e47c78cff46b6f66a938dbef45fe9325368b2906446",
        "manifestSha256": "c5719c87c694f6c3ca2f3f63a04a44ebf0832a61728f0542f038cbf845f9efaa"
      },
      "externallyExamined": false,
      "examinedBy": "",
      "recordedAt": "",
      "reference": "",
      "integrityDigest": "75e0f3cb7e32cd426964ee274c1edb66589b74a663ea194c8db06429a035453b"
    }
  }
}


============================== evidence/NODE_BASELINE.log ==============================

======================================================================
PROVADIA — UNIVERSAL GRAND LIBRARY INTEGRATION v2.2 TEST BATTERY
======================================================================

[Suite 1] Foundation Preservation, ProvadiaCinema v1.3, Shared Intelligence & Untouched #504
  [PASS] 1.1 All 12 sealed foundation files (incl. #501, #502, cinematic.js v1.3, Solnik & PCN-0141) match SHA-256 seals
  [PASS] 1.2 Existing Shared Living Intelligence Engine passes all 50/50 Guardian security & offline checks untouched
  [PASS] 1.3 ProvadiaCinema v1.3 passes all 7/7 continuous journey, pause-skip & race-token unit tests
  [PASS] 1.4 Products #503 & #504 (Gemini 1 assignment) are neither prematurely staged nor interfered with

[Suite 2] Universal Eleven-Mechanism Schema v2.2, 10 Canonical Covenant Categories & #501/#502 Pre-Flight
  [PASS] 2.1 Schema v2.2 defines all 11 presentation mechanisms, 10 exact Covenant categories & strict 3-state model
  [PASS] 2.2 Specimen #501 Reseller Business OS ($99, CLOSED) passes all 12/12 pre-flight QC gates & live 33/33 VM self-tests
  [PASS] 2.3 Specimen #502 Contractor Field Estimator ($79, CLOSED) passes all 12/12 pre-flight QC gates & live 44/44 VM self-tests

[Suite 3] 12-Gate Automated Quality Control Rejection Matrix (Negative Security & Integrity Guards)
  [PASS] 3.1 QC-01 rejects DRAFT or placeholder-contaminated manifests
  [PASS] 3.2 QC-02 rejects duplicate IDs, duplicate slugs, and generic cloned assets/descriptions
  [PASS] 3.3 QC-03 rejects OneJobKits / Library of Living Scrolls / PDF Sister-House products
  [PASS] 3.4 QC-04 & QC-05 reject missing assets and path-traversal attempts outside foundation root
  [PASS] 3.5 QC-06 rejects mismatched SHA-256 or incomplete self-test pass counts
  [PASS] 3.6 QC-07 rejects identical separated/assembled Surfer plates or ungrounded satellites
  [PASS] 3.7 QC-09 rejects disabled Zero-Cost Lock or missing explicit consent requirement
  [PASS] 3.8 QC-10 rejects non-canonical Solnik guide images or invented dollar figures on HELD products
  [PASS] 3.9 QC-11 rejects OPEN purchasing, permanently-free-AI promises, lifetime-upgrade claims, or fake review stars
  [PASS] 3.10 QC-12 strictly FAILS 9/10 Covenant documents (must be 10/10 per C2)

[Suite 4] PCN-20261130-0011 Governance Suite (C1, C2, C3, C4, C5 & Price Rulings)
  [PASS] 4.1 [C1] Automated catalogue diff proves 423/423 permanent IDs (501, 502, 503–923) match canonical register (0 unauthorized, 0 missing purchase)
  [PASS] 4.2 [C1 + Price Law] Exact Founder-ruled prices preserved (#501=$99, #502=$79, #503=$89) & stale #503 "$69" v0.2 pack is overridden to "$89"
  [PASS] 4.3 [C2 / T2] grand-library-listing/covenant-data.js ships all 10 exact canonical Covenant categories for every built product
  [PASS] 4.4 [C3] No Self-Certification: approveProduct() is removed, CLI approve fails closed, and code writes ONLY DRAFT/CANDIDATE/AWAITING_EXAMINATION
  [PASS] 4.5 [C4 / T4 Untouched] Cinema reconciliation audits all 19 referenced films against CAPTAIN_MEDIA_MANIFEST_2026-11-29.md with 0 silent substitutions
  [PASS] 4.6 [C5 / T3] Legacy negative external visual & device gates verify cleanly and read honest "NOT RUN" on untampered package
  [PASS] 4.7 Staged website passes verifyIntegration() and handoff ticket carries publiclyDeployed=false, selfCertifiedByEngine=false & CLOSED

[Suite 5] Isolated End-to-End Multi-Product Staging, 153-Product Scale & Atomic Rollback Demonstration
======================================================================
PROVADIA — UNIVERSAL GRAND LIBRARY v2.2 STAGING & SCALE DEMONSTRATION
======================================================================
[Step 1 PASS] Existing candidates verified in v0001: #501 Reseller Business OS ($99, CLOSED, AWAITING EXAMINATION, 10/10 docs) | #502 Contractor Field Estimator ($79, CLOSED, AWAITING EXAMINATION, 10/10 docs)
[Step 2 PASS] Automatic QC Gates blocked OPEN purchase & 9/10 Covenant count (27 violations caught).
[Step 3 PASS] Onboarded & staged #590 (Interactive Storytelling Scene Kit) -> v0002 (status=AWAITING_EXAMINATION, 10/10 Covenant docs, 24/24 VM tests).
[Step 4 PASS] Civilization-Scale Batch: 153 candidates validated (1,836 QC checks + 1,530 Covenant scrolls + 423/423 IDs matched) & staged into v0003 in 2446 ms with ZERO HTML edits!
[Step 5 PASS] Atomic Rollback verified: restored v0001 (501, 502), 423/423 permanent IDs intact, removed 151 generated room wrappers, hash chain & sealed SHA-256s 100% intact.
======================================================================
FULL INTEGRATION & SCALE DEMO VERDICT: ALL 5 STAGES PASSED (2780 ms)
======================================================================
  [PASS] 5.1 Full isolated integration demo (#501/#502 -> #590 v0002 -> 153-product batch v0003 with 423/423 IDs -> rollback v0001) passes cleanly
  [PASS] 5.2 Staged root remains untouched at v0001 (#501 & #502) with all 12 sealed files byte-identical after isolated demo

[Suite 6] Guardian Adversarial Attack Regression Battery (T1, T2 & T3 — Must Fail Closed)
  [PASS] 6.1 [T1 ATTACK-A] Injecting unauthorized ID #999 FAILS closed across registerProduct, QC-01, catalogue diff & verifyIntegration()
  [PASS] 6.2 [T1 ATTACK-B] Stripping the purchase field from a manifest or catalogue entry FAILS closed
  [PASS] 6.3 [T2 ATTACK] Swapping one Covenant category for a duplicate of another (or renaming one) while keeping 10 documents FAILS QC-12
  [PASS] 6.4 [T3 ATTACK-A] Hand-editing external_visual_device_gates.json to PASSED reads NOT RUN (INVALID RECORD) and logs visibly
  [PASS] 6.5 [T3 ATTACK-B] Hand-editing external_examination_records.json OR altering bound product version/file hash invalidates the record

======================================================================
NODE UNIVERSAL v2.2 TEST SUMMARY: 31/31 CHECKS PASSED
======================================================================


============================== evidence/SIGNATURE_REGRESSIONS.log ==============================

PASS valid synthetic examiner signature passes with complete live inventory
PASS valid signed synthetic examination passes
PASS forged visual record with recalculated SHA-256 rejected
PASS forged examination with recalculated SHA-256 rejected
PASS attacker signing with own untrusted key rejected
PASS signature removed rejected
PASS modified Surfer bytes invalidate signature binding
PASS modified film invalidates binding
PASS missing declared film rejected even with new valid signature
PASS added dependency invalidates binding
PASS version replay rejected
PASS revoked examiner rejected
PASS unauthorized gate scope rejected
PASS no external trust store fails closed
PASS producer-local trust file rejected
PASS symlink rejected by release inventory
16/16 GUARDIAN SIGNATURE REGRESSIONS PASS


============================== evidence/CONSOLE_LOGIC.log ==============================

PASS genuine negative record
PASS rehashed positive visual record cannot display PASSED
PASS rehashed positive examination cannot display recorded
PASS stale cached positive status reset before render
4/4 CONSOLE LOGIC TESTS PASS (Node VM; not browser execution)
