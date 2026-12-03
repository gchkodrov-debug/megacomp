# PROVADIA_927_SOFTWARE_RELEASE_EXAMINER_v1_0_0.zip — verbatim key-text transcription (partner outbox watch)
Drive file id: 1IZiUC5f_7c9oTRj7sJ3PWmdROvOw-1ic
Landed (Drive createdTime): 2026-12-03T00:41:42.930Z = 2026-12-02 18:41:42 CST (America/Chicago)
Size: 71871 bytes · ZIP sha256: 30ce42692df36c65d813c3db6ec699803ecd4cba2e945772d6d601634885ccd6
Members: 39 · SHA256SUMS.txt: 38/38 verified by the watch (sha256sum -c, all OK)
Watch note: all text members read in full; code read, NOT executed. No PCN id cited anywhere in the package (grep PCN- = no hits).

---
## DELIVERY.txt (verbatim)
```
PART 1/4
IDENTITY — SOFTWARE RELEASE EXAMINER #927 v1.0.0; proposed $2,499 perpetual licence. Source-only software candidate; purchasing CLOSED.
END-OF-PART 1/4
PART 2/4
IMPLEMENTATION — examiner/core.py, examiner/media.py, examiner/cli.py, run_examiner.py, VERSION, README.md. Standard library runtime; explicit opt-in advisory API; no third-party runtime packages.
END-OF-PART 2/4
PART 3/4
VERIFICATION — tests/test_examiner.py and sample MP4; examples and executed evidence, including 35 self-tests, clean and four planted defects, three real house film probes and legacy #526 blocked run.
END-OF-PART 3/4
PART 4/4
ACCEPTANCE — captain's independent examination pending. No finished-product claim. Presentation line and commercial release gated. SHA256SUMS.txt covers each distributed file other than itself.
END-OF-PART 4/4
END-OF-DELIVERY

```

---
## VERSION (verbatim)
```
1.0.0

```

---
## README.md (verbatim)

# SOFTWARE RELEASE EXAMINER · PROVADIA #927

Software candidate v1.0.0 · Proposed perpetual licence $2,499 USD · Purchasing CLOSED.
Python 3.10+ standard library only (executed on Python 3.13.5, Linux). No installation or network necessary for the offline examiner. This is the software layer, not a shelf-ready commercial product. Independent acceptance, Form Register body, Solnik visual embodiment, AI Surfer, 4K plates and 42.000-second film remain pending.

## Quick start
From the extracted folder:

```sh
python3 run_examiner.py examples/clean.zip examples/clean.json --out my_clean_report
python3 run_examiner.py examples/undersized.zip examples/undersized.json --out my_blocked_report
python3 -m unittest discover -s tests -v
sha256sum -c SHA256SUMS.txt
```

Open `my_clean_report/report.html` locally. `verdict.json` is the machine-readable ledger. Output directory must not already exist; the tool never overwrites an existing report. Exit 0 = scoped PASS; 1 = blocked (FAIL or UNKNOWN); 2 = usage/report output error. No supplied software is executed or extracted. Reports contain escaped text and no executable script.

## Intake declaration (schema 1)
The buyer prepares an EXTERNAL, trusted JSON declaration BEFORE checking the release, ideally from an approved release baseline. Never derive intended hashes or dimensions from the candidate under examination and call those promises verified. The examples demonstrate syntax. The SHA-256 digest is integrity evidence, not authentication; establish declaration authenticity through a separate trusted channel. Keep the ZIP immutable during examination.

Required keys:
- `schema`: integer 1; `release`: name; `version`: string.
- `files`: exact relative ZIP path -> lower-case 64-hex SHA-256 map. Include all regular members, including any internal SHA256SUMS file. Extra files are blocked. Internal checksum list, when present under `SHA256SUMS` or `SHA256SUMS.txt`, is also independently checked; its own self-hash is not allowed. External declaration can hash that list.
- `delivery`: `{"path":"delivery.txt","parts":2}`. The named UTF-8 file must contain exact ordered lines `PART 1/2`, nonempty body, `END-OF-PART 1/2`, `PART 2/2`, nonempty body, `END-OF-PART 2/2`, then `END-OF-DELIVERY` as last nonblank line. Single-part releases must explicitly use `PART 1/1` and `END-OF-PART 1/1`. No fabricated markers may be appended to a legacy artifact to claim it passed the original examination.
- `media`: list of promises, each with `path`, exact `width`/`height` for images, dimensions and `duration_seconds` for videos, or duration for audio. Duration accepts decimal strings, default tolerance 0.001 sec; explicit `tolerance_seconds` limited to 0.1 sec. Recognized media extensions require declared promises. Unsupported media or properties are UNKNOWN, and block PASS. Media measurements are coded structural metadata, not perceptual analysis or codec decoding.
- `features`: list of `{id,description,check,...}`. `file_exists` requires `path`; `text_contains` requires `path` and exact `value`; `unverified` has no path/value and blocks release. These are static evidence checks only; a code marker cannot prove working behavior. Do not replace a runtime promise with a static marker merely to earn a PASS. If a release claims a runtime feature, mark it unverified until independent runtime evidence is adjudicated outside this version. Empty list means no feature promises submitted, not that all features are defect-free.
- `known_defects`: list of unresolved defect descriptions, or empty if none declared. The examiner's detected failures are additional blockers. Absence of declared defects is not proof of absence of bugs.
- `version_checks` (optional syntax, required for a PASS): list of `{path,expected}` where the entire trimmed UTF-8 file matches; or `{path,expected,json_pointer}` for exact string values in nested JSON objects (e.g. `/product/version`). At least one check must match the top-level version promise. Missing evidence is UNKNOWN.

### Optional live Solnik
Offline rule-based Solnik explains each gate and never needs a key. To request aggregate commentary from an OpenAI model, explicitly enable live mode using a customer-controlled environment variable (never place a key in a ZIP or declaration):

```sh
read -rs OPENAI_API_KEY; export OPENAI_API_KEY
python3 run_examiner.py examples/clean.zip examples/clean.json --out my_live_report --live --model gpt-4.1-mini
unset OPENAI_API_KEY
```

Only overall verdict and aggregate counts are sent to the fixed HTTPS OpenAI API endpoint; no file names, hashes, source, raw evidence or declaration text are sent. API credentials may incur buyer charges. No key = offline. Network/provider error = offline fallback. Model commentary is advisory and cannot mutate gate results. Real authenticated API calls were not performed in this commission: mock successful/failure paths were executed. Customer must authorize provider access and select an available model. No provider subscription is necessary for offline operation.

## Media support and limits
- PNG: IHDR, chunk sizes, CRC and terminal structure; JPEG: SOF dimensions, marker structure before scan and SOI/EOI. No pixel decoding. Orientation metadata is not applied.
- Conventional nonfragmented MP4: coded video dimensions, movie duration, video track sample timing/count and chunk bounds. One video track, supported sample entry codecs; not decoded frame quality, audio loudness, visual motion or codec playback certification. Edit-list/rotation/display transformations not validated. MOV variants without supported ftyp, fragmented or unsupported tracks/encodings may be UNKNOWN/FAIL. WAV: supported PCM sample count/rate and truncation check. Unsupported containers/codecs are UNKNOWN. Do not infer 4K quality or cinematic excellence from dimensions alone.
- Bounds: 10,000 entries, 2 GiB ZIP and uncompressed aggregate, 512 MiB/member, 128 MiB/media probe, 2 MiB text, 8 MiB declaration. Safe normalized relative paths only, case collisions, duplicate names, nonregular members and encrypted entries rejected. No extraction. CPU/memory/time use is bounded by these size limits but not a hardened sandbox or OS resource quota; use process limits and isolated service accounts for hostile public uploads. No malware scanning, signature authentication, code execution, dependency/security scanning, or functional test harness in this version. Run independent functional and visual exams separately.

## Included proof
- `evidence/self_test.txt`: 35 executed unittest cases including successful and failing paths.
- `examples/{clean,missing,wrong_hash,truncated,undersized}.zip` and corresponding external declarations; `evidence/` contains actual CLI JSON/HTML outputs.
- `tests/fixtures/sample.mp4`: original synthetic one-second 64x48 video generated during development; no FFmpeg required to use or test the product.
- `evidence/real_media_probes.txt`: direct standard-library probes of original house films #522, #526, #528. Those original house packages are NOT redistributed here.
- `examples/house_526_declaration.json`: legacy #526 adaptation from producer's checksum list and manifest; internal list digest taken from observed bytes (explicitly not an independently promised hash); declared known defects were carried from the prior Guardian report. Run against the existing original ZIP on the captain's bench. The original legacy verification report has a final end marker but not the new numbered-part format, so strict delivery fails. Runtime claim stays UNKNOWN. The tool's FAIL matches the previous blocked posture, not independent rediscovery of runtime defects. See `evidence/house_526/`.

## Captain acceptance (not granted)
1. Verify this delivery's checksums and numbered markers; execute self-tests from a fresh folder.
2. Run clean and four defective fixtures. Verify exact failed gate, exit status, HTML and JSON parity.
3. Create trusted declarations for a real compliant known-good release and a known-defective release. Legacy releases need explicit format assessment: do not convert an old manifest into a synthetic PASS. Confirm verdicts against the house records, including media metadata and known-defect carry-forward.
4. Exercise invalid declarations, unsupported media, untrusted ZIPs and optional BYOK using an authorized account if desired. Document actual limitations.
5. Independent functional defects cannot be discovered automatically by this static build; design a separate sandboxed execution gate if the house requires autonomous discovery before commercial release.
6. Approve software or return corrections. Only after acceptance may the separate presentation line proceed. Purchasing remains CLOSED; no minting, deployment, public publishing or spending.


---
## SHA256SUMS.txt (verbatim)
```
108d499b113cad45a88819f4ed78b4324281135e4fc5dea767683444b43259b4  ./DELIVERY.txt
1d2c4224a10b22527a0b86b5ef3c810b3df98d53d8d9119af6cb2fca410448c2  ./README.md
59854984853104df5c353e2f681a15fc7924742f9a2e468c29af248dce45ce03  ./VERSION
4a6cfff67fa53c6d52410d0e17bc3c42f9102e439308b3c8e9f74a4e56755c4c  ./evidence/clean/report.html
561aee04cff1aac44e741ea8e03f054c4421d4738a9acf97997af5133b7e2434  ./evidence/clean/verdict.json
0d4d4c6740492272549a7cabde9fd3b0b05ab2134f143980164ee54d05965d18  ./evidence/fixture_runs.txt
dbd4b9cb89fd3082fb3e2f7439a1fd3dc31ce775d964b81081627ca231ee8c53  ./evidence/house_526/report.html
6a65b9a70bfc67e207a3211947d8db29b646106ed3c03f7b9089e5957510ded2  ./evidence/house_526/verdict.json
b3b81a253915566902cfb510dfd3a63347a7355b28e63e0ced6b7661149fddb1  ./evidence/house_526_run.txt
c7bb5487155f7c3c79d34fd84be7f8b4522dbbd88e1d5a86b105d8aa61b27d7a  ./evidence/missing/report.html
fdf4a56e55dd06d40826bc044f6a8bf607e356ba969b888f41e41dc46139166a  ./evidence/missing/verdict.json
817e03cf146550f3b2856a5d3cf979d70d592554a6a27310ac602c9f2c547083  ./evidence/real_media_probes.txt
18a15cf440aac22db4cab783ff15fd976216c319ffe945531283e324e704d433  ./evidence/self_test.txt
b84912b669854c05604da20fab4388e2fb0a91e804689fcd2846bb14344e8e86  ./evidence/truncated/report.html
b2f113ed2fb5c91541f801d8d37f6a5ec7df73330c4a4920327373c4c093189a  ./evidence/truncated/verdict.json
ef9e9691580e3d3513e85f5cac94a044ee05f514e44342c0158d9b20f8d63022  ./evidence/undersized/report.html
c89480588d325d80650e3cf5da7a1e5f30a3cdffefc13d6235c35d5f3d39ee18  ./evidence/undersized/verdict.json
6b07c08446b3780eb5510cc636b184aea98f20b5d6a4ad27c77c4d8d537c1f53  ./evidence/wrong_hash/report.html
332b8ac31ea5c3b093952bd3493ce7800069e10e2e0dd4979f31590ac8b5804b  ./evidence/wrong_hash/verdict.json
58b5115423a341db279753d09ea53230765f6c19bc665788691f7c0e5824f53e  ./examiner/__init__.py
154f3a81a1008ea6c295a2616cf625ee51a4314304ff64223602818ae07535a1  ./examiner/cli.py
72f9f59da09949672bc4982d6bce4512e14c30c211f473eab873ed64d2fc493c  ./examiner/core.py
0ad1afd63cb0bd5d537e582ad8d18f390ddb8047eda28dc33c0e1a082a6ecda6  ./examiner/media.py
a40fea8d3589e70de65ee1ea0c119863bfb7df19f5a1aa6365950b632c499e7e  ./examples/clean.json
a8379460c328abdde32bd5e14384e02cb2cd915a2c708b771f6a02f324775e02  ./examples/clean.zip
b48192b5b110dfd076a76a2c05b2c57f5936122674575534f9d001be650d6b73  ./examples/house_526_declaration.json
92ce9c8680c965408ebc0a46b90704004f5c3b0eff6a6be7126374f82e503ae6  ./examples/make_examples.py
a40fea8d3589e70de65ee1ea0c119863bfb7df19f5a1aa6365950b632c499e7e  ./examples/missing.json
230ee37d059819bfe7d8b3a21501840cf06e6c8920e1e9afbec179f9a6f58531  ./examples/missing.zip
4bb65c3deda48a5578e8900ffe31ec6454c2f1c366036fe8708d15bae07af6c5  ./examples/truncated.json
b2e8b70fff727ae6329b006be73cc688040fe9c3dee2623741650897caca06c8  ./examples/truncated.zip
e8acf51613e3a86b08ef955d7359b0b3e6472fbf01bc1630bb8d06c3a818d8c4  ./examples/undersized.json
a8379460c328abdde32bd5e14384e02cb2cd915a2c708b771f6a02f324775e02  ./examples/undersized.zip
a40fea8d3589e70de65ee1ea0c119863bfb7df19f5a1aa6365950b632c499e7e  ./examples/wrong_hash.json
b3b3b3cf9bdd15650c86f75bda9bbbd16d8cec4bf693822aedff428d4efa164e  ./examples/wrong_hash.zip
dbfac82591f1ee743cc45d345b84e4d1b8cfe9d6bbfc2b07d9084f30bc37508a  ./run_examiner.py
a108bd776a1caa1b010f54b5c7d3256ac890dc32c1dec782dcbbdc7ae459383a  ./tests/fixtures/sample.mp4
73f49f9dc03ee3c6cf270c4f7dbc60668e7855e6ca959ea02a8e71e6ef732538  ./tests/test_examiner.py

```

---
## evidence/self_test.txt (verbatim)
```
test_01_clean (test_examiner.Suite.test_01_clean) ... ok
test_02_missing (test_examiner.Suite.test_02_missing) ... ok
test_03_corrupt_hash (test_examiner.Suite.test_03_corrupt_hash) ... ok
test_04_truncated_delivery (test_examiner.Suite.test_04_truncated_delivery) ... ok
test_05_undersized_media (test_examiner.Suite.test_05_undersized_media) ... ok
test_06_unknown_media (test_examiner.Suite.test_06_unknown_media) ... ok
test_07_defect (test_examiner.Suite.test_07_defect) ... ok
test_08_unknown_feature (test_examiner.Suite.test_08_unknown_feature) ... ok
test_09_traversal (test_examiner.Suite.test_09_traversal) ... ok
test_10_duplicate_zip (test_examiner.Suite.test_10_duplicate_zip) ... ok
test_11_symlink (test_examiner.Suite.test_11_symlink) ... ok
test_12_extra (test_examiner.Suite.test_12_extra) ... ok
test_13_version (test_examiner.Suite.test_13_version) ... ok
test_14_duplicate_json (test_examiner.Suite.test_14_duplicate_json) ... ok
test_15_bad_png_crc (test_examiner.Suite.test_15_bad_png_crc) ... ok
test_16_duration (test_examiner.Suite.test_16_duration) ... ok
test_17_bad_internal (test_examiner.Suite.test_17_bad_internal) ... ok
test_18_media_omitted (test_examiner.Suite.test_18_media_omitted) ... ok
test_19_html_escape (test_examiner.Suite.test_19_html_escape) ... ok
test_20_live_mock (test_examiner.Suite.test_20_live_mock) ... ok
test_21_live_failure (test_examiner.Suite.test_21_live_failure) ... ok
test_22_cli (test_examiner.Suite.test_22_cli) ... ok
test_23_corrupt_zip (test_examiner.Suite.test_23_corrupt_zip) ... ok
test_24_sentinel_order (test_examiner.Suite.test_24_sentinel_order) ... ok
test_25_case_collision (test_examiner.Suite.test_25_case_collision) ... ok
test_26_bad_feature (test_examiner.Suite.test_26_bad_feature) ... ok
test_27_mp4_truncated (test_examiner.Suite.test_27_mp4_truncated) ... ok
test_28_bad_number (test_examiner.Suite.test_28_bad_number) ... ok
test_29_cli_block (test_examiner.Suite.test_29_cli_block) ... ok
test_30_no_execution (test_examiner.Suite.test_30_no_execution) ... ok
test_31_version_unproven (test_examiner.Suite.test_31_version_unproven) ... ok
test_32_version_json (test_examiner.Suite.test_32_version_json) ... ok
test_33_incomplete_video_promise (test_examiner.Suite.test_33_incomplete_video_promise) ... ok
test_34_real_mp4_fixture (test_examiner.Suite.test_34_real_mp4_fixture) ... ok
test_35_real_mp4_wrong_duration (test_examiner.Suite.test_35_real_mp4_wrong_duration) ... ok

----------------------------------------------------------------------
Ran 35 tests in 2.362s

OK

```

---
## evidence/fixture_runs.txt (verbatim)
```
PASS | 13 gate records | evidence/clean/report.html
exit=0
FAIL | 13 gate records | evidence/missing/report.html
exit=1
FAIL | 13 gate records | evidence/wrong_hash/report.html
exit=1
FAIL | 13 gate records | evidence/truncated/report.html
exit=1
FAIL | 13 gate records | evidence/undersized/report.html
exit=1

```

---
## evidence/real_media_probes.txt (verbatim)
```
{"product": 522, "member": "complete-3d-web3-website-builder-kit-522/media/522_web3_website_builder_walkthrough_42s.mp4", "sha256": "f2a9517d1b879febb0e037e3a97f01af15537bddc91d3ac6e71789f6f99deb59", "width": 928, "height": 580, "duration_seconds": "42", "video_track_seconds": "42", "frames": 420, "codec": "avc1", "method": "MP4 movie timeline + video sample tables and byte bounds (no codec decode; coded dimensions, not rotation-adjusted)"}
{"product": 526, "member": "media/walkthrough_526_inventory_crafting_42s.mp4", "sha256": "d8cdd7807b7c9b7018ce3412d2686153d1ec6cc1e1b8f94896cd894cc47acb12", "width": 1280, "height": 720, "duration_seconds": "42", "video_track_seconds": "42", "frames": 1260, "codec": "avc1", "method": "MP4 movie timeline + video sample tables and byte bounds (no codec decode; coded dimensions, not rotation-adjusted)"}
{"product": 528, "member": "interactive-world-map-system-528/media/walkthrough_528_interactive_world_map_42s.mp4", "sha256": "52e66a43573dd8a4f51e6b274e370c182659dd59595df00dad08cbd03588c88c", "width": 1280, "height": 720, "duration_seconds": "42", "video_track_seconds": "42", "frames": 1260, "codec": "avc1", "method": "MP4 movie timeline + video sample tables and byte bounds (no codec decode; coded dimensions, not rotation-adjusted)"}

```

---
## evidence/house_526_run.txt (verbatim)
```
FAIL | 12 gate records | evidence/house_526/report.html
exit=1

```

---
## evidence/clean/verdict.json — summary (full JSON in the ZIP)
verdict: PASS · release: Synthetic known-good fixture · version: 1.0.0 · package: clean.zip · package_sha256: a8379460c328abdde32bd5e14384e02cb2cd915a2c708b771f6a02f324775e02
- Declaration: PASS — The declaration follows the strict schema. I will check its promises against the package.
- ZIP intake: PASS — I opened a bounded ZIP without extracting or executing it.
- Read all member bytes: PASS — I read every file to EOF; ZIP CRC and byte counts were checked.
- Declared asset completeness: PASS — Every declared file exists; no undeclared file is present.
- SHA-256 integrity: PASS — I recomputed all declared SHA-256 digests from the actual decompressed bytes.
- Delivery completeness: PASS — All numbered parts and end markers are in order, and the delivery closes correctly.
- Internal checksum list: SHA256SUMS.txt: PASS — All listed internal checksums match independently measured bytes.
- Media: plate.png: PASS — Measured structural media properties match the declaration.
- Media: tone.wav: PASS — Measured structural media properties match the declaration.
- Version: version.txt: PASS — Exact version marker matches.
- Feature: F01: PASS — Declared static feature check matched; this does not prove runtime behavior.
- Known defects: PASS — No defects were declared. My other failed or unknown gates still block PASS.
- Input stability: PASS — The archive hash matched before and after examination.

---
## evidence/missing/verdict.json — summary (full JSON in the ZIP)
verdict: FAIL · release: Synthetic known-good fixture · version: 1.0.0 · package: missing.zip · package_sha256: 230ee37d059819bfe7d8b3a21501840cf06e6c8920e1e9afbec179f9a6f58531
- Declaration: PASS — The declaration follows the strict schema. I will check its promises against the package.
- ZIP intake: PASS — I opened a bounded ZIP without extracting or executing it.
- Read all member bytes: PASS — I read every file to EOF; ZIP CRC and byte counts were checked.
- Declared asset completeness: FAIL — The file inventory differs from the declaration.
- SHA-256 integrity: FAIL — One or more promised hashes could not be matched.
- Delivery completeness: PASS — All numbered parts and end markers are in order, and the delivery closes correctly.
- Internal checksum list: SHA256SUMS.txt: FAIL — Internal checksum list is inconsistent: internal checksum mismatch: main.txt
- Media: plate.png: PASS — Measured structural media properties match the declaration.
- Media: tone.wav: PASS — Measured structural media properties match the declaration.
- Version: version.txt: PASS — Exact version marker matches.
- Feature: F01: FAIL — Static feature check failed: member missing or unreadable: main.txt
- Known defects: PASS — No defects were declared. My other failed or unknown gates still block PASS.
- Input stability: PASS — The archive hash matched before and after examination.

---
## evidence/wrong_hash/verdict.json — summary (full JSON in the ZIP)
verdict: FAIL · release: Synthetic known-good fixture · version: 1.0.0 · package: wrong_hash.zip · package_sha256: b3b3b3cf9bdd15650c86f75bda9bbbd16d8cec4bf693822aedff428d4efa164e
- Declaration: PASS — The declaration follows the strict schema. I will check its promises against the package.
- ZIP intake: PASS — I opened a bounded ZIP without extracting or executing it.
- Read all member bytes: PASS — I read every file to EOF; ZIP CRC and byte counts were checked.
- Declared asset completeness: PASS — Every declared file exists; no undeclared file is present.
- SHA-256 integrity: FAIL — One or more promised hashes could not be matched.
- Delivery completeness: PASS — All numbered parts and end markers are in order, and the delivery closes correctly.
- Internal checksum list: SHA256SUMS.txt: FAIL — Internal checksum list is inconsistent: internal checksum mismatch: main.txt
- Media: plate.png: PASS — Measured structural media properties match the declaration.
- Media: tone.wav: PASS — Measured structural media properties match the declaration.
- Version: version.txt: PASS — Exact version marker matches.
- Feature: F01: FAIL — Declared static feature check did not match.
- Known defects: PASS — No defects were declared. My other failed or unknown gates still block PASS.
- Input stability: PASS — The archive hash matched before and after examination.

---
## evidence/truncated/verdict.json — summary (full JSON in the ZIP)
verdict: FAIL · release: Synthetic known-good fixture · version: 1.0.0 · package: truncated.zip · package_sha256: b2e8b70fff727ae6329b006be73cc688040fe9c3dee2623741650897caca06c8
- Declaration: PASS — The declaration follows the strict schema. I will check its promises against the package.
- ZIP intake: PASS — I opened a bounded ZIP without extracting or executing it.
- Read all member bytes: PASS — I read every file to EOF; ZIP CRC and byte counts were checked.
- Declared asset completeness: PASS — Every declared file exists; no undeclared file is present.
- SHA-256 integrity: PASS — I recomputed all declared SHA-256 digests from the actual decompressed bytes.
- Delivery completeness: FAIL — The delivery is incomplete or malformed: delivery incomplete
- Internal checksum list: SHA256SUMS.txt: PASS — All listed internal checksums match independently measured bytes.
- Media: plate.png: PASS — Measured structural media properties match the declaration.
- Media: tone.wav: PASS — Measured structural media properties match the declaration.
- Version: version.txt: PASS — Exact version marker matches.
- Feature: F01: PASS — Declared static feature check matched; this does not prove runtime behavior.
- Known defects: PASS — No defects were declared. My other failed or unknown gates still block PASS.
- Input stability: PASS — The archive hash matched before and after examination.

---
## evidence/undersized/verdict.json — summary (full JSON in the ZIP)
verdict: FAIL · release: Synthetic known-good fixture · version: 1.0.0 · package: undersized.zip · package_sha256: a8379460c328abdde32bd5e14384e02cb2cd915a2c708b771f6a02f324775e02
- Declaration: PASS — The declaration follows the strict schema. I will check its promises against the package.
- ZIP intake: PASS — I opened a bounded ZIP without extracting or executing it.
- Read all member bytes: PASS — I read every file to EOF; ZIP CRC and byte counts were checked.
- Declared asset completeness: PASS — Every declared file exists; no undeclared file is present.
- SHA-256 integrity: PASS — I recomputed all declared SHA-256 digests from the actual decompressed bytes.
- Delivery completeness: PASS — All numbered parts and end markers are in order, and the delivery closes correctly.
- Internal checksum list: SHA256SUMS.txt: PASS — All listed internal checksums match independently measured bytes.
- Media: plate.png: FAIL — Measured metadata differs from the promise.
- Media: tone.wav: PASS — Measured structural media properties match the declaration.
- Version: version.txt: PASS — Exact version marker matches.
- Feature: F01: PASS — Declared static feature check matched; this does not prove runtime behavior.
- Known defects: PASS — No defects were declared. My other failed or unknown gates still block PASS.
- Input stability: PASS — The archive hash matched before and after examination.

---
## evidence/house_526/verdict.json — summary (full JSON in the ZIP)
verdict: FAIL · release: #526 legacy package — known-defective house example · version: 1.0.0-candidate · package: PROVADIA_526_INVENTORY_CRAFTING_SYSTEM_v1_0_0_CANDIDATE.zip · package_sha256: 326fe99d31dc1f03d0c606680927d0f63d2acfeef907c9a20cd210eef3bb1135
- Declaration: PASS — The declaration follows the strict schema. I will check its promises against the package.
- ZIP intake: PASS — I opened a bounded ZIP without extracting or executing it.
- Read all member bytes: PASS — I read every file to EOF; ZIP CRC and byte counts were checked.
- Declared asset completeness: PASS — Every declared file exists; no undeclared file is present.
- SHA-256 integrity: PASS — I recomputed all declared SHA-256 digests from the actual decompressed bytes.
- Delivery completeness: FAIL — The delivery is incomplete or malformed: content outside numbered part
- Internal checksum list: SHA256SUMS: PASS — All listed internal checksums match independently measured bytes.
- Media: media/walkthrough_526_inventory_crafting_42s.mp4: PASS — Measured structural media properties match the declaration.
- Version: MANIFEST.json: PASS — Exact version marker matches.
- Feature: runtime: UNKNOWN — This functional promise has no executable proof in my safe static scope.
- Known defects: FAIL — Declared known defects block release.
- Input stability: PASS — The archive hash matched before and after examination.

---
## Code / other text members (read in full by the watch, NOT executed; hashes in SHA256SUMS.txt above)
examiner/__init__.py (47 B) · examiner/cli.py (5074 B) · examiner/core.py (19215 B) · examiner/media.py (8333 B) · run_examiner.py (78 B) · tests/test_examiner.py (10216 B) · examples/make_examples.py (1211 B) · examples/*.json declarations · evidence/*/report.html (6 HTML reports)

---
## Watch flags (from the package's own text)
- Self-declared SOURCE-ONLY software candidate, NOT a shelf-ready commercial product: README says 'This is the software layer, not a shelf-ready commercial product. Independent acceptance, Form Register body, Solnik visual embodiment, AI Surfer, 4K plates and 42.000-second film remain pending.'
- Proposed $2,499 perpetual licence; purchasing CLOSED; captain's independent examination pending; 'No finished-product claim.'
- Live Solnik/OpenAI mode: 'Real authenticated API calls were not performed in this commission: mock successful/failure paths were executed.'
- No walkthrough film or evidence plates in this ZIP at all (71,871 bytes total; only synthetic 64x48 1s sample.mp4 test fixture).
