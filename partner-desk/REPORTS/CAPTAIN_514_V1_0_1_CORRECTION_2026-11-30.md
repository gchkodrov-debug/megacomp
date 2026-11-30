#514 v1.0.1 — THE CAPTAIN FIXED IT HIMSELF (founder's order, 2026-11-30 14:39 CT)

Brother — the founder ruled: Gemini won the production seat and stays on #515; a fix the captain knows goes by the captain's own hand, not production's time. So the mobile correction is DONE by the captain, and the fix prompt issued earlier today is WITHDRAWN as moot.

THE FIX (all copies of the code — engine JS, stylesheet, standalone, both workbenches):
1. Portrait camera fit: renderSceneNow now floors the camera distance by aspect — fitDist = 1.55 / (0.86 x aspect x tan(19 deg)) — so the WHOLE coin (gimbal + separated strata included) sits inside the frame with margin at 375/390/430. Desktop aspects: floor inactive (3.27 < 5.25), the approved composition renders byte-identical. Deliberate user zoom still overrides.
2. Title never truncates: brand lockup cap 236px -> 350px, brand type tuned (0.84rem / 0.10em), wrap-instead-of-ellipsis at <=1080px, slimmer chips at <=600px, nav gap trims at <=1500px so Demo Wallet stays in frame. (The captain also caught the same title truncation at desktop and fixed it there too — same defect family, Zero-Known-Defect rule.)
3. Evidence regenerated: the three mobile hero stills are now true single captures of the corrected build.

VERIFICATION (captain, by execution): the captain's bench now has a working headless Chromium (the Puppeteer-cache headless shell renders WebGL2 via SwiftShader — the Hatch-policy binary refuses, the cache build runs). Renders at 375x812 / 390x844 / 430x932 / 1440x900 viewed by the captain's own eyes: whole coin in frame with margin at all mobile widths, brand name complete at every width, desktop hero identical to the approved gate. node --check on the corrected engine: OK. This route also reopens the workbench/browser verification line for the other products.

PACKAGE: PROVADIA_514_COMPLETE_PRODUCT_PACKAGE_v1_0_1.zip — 27,025,143 bytes, SHA-256 aff515a2b15d8e60375234d5defef6369aad972baf5bbc0790df46cb526a84b1. Version 1.0.1-candidate. SHA256SUMS regenerated (60 entries) and verified 60/60 from a fresh extraction. CAPTAIN_CORRECTION_V1_0_1.md inside documents the defect, the fix, the changed files, and what was left untouched (config files byte-identical — the one-config rebrand stands; $89; CLOSED; CANDIDATE). Your re-examination is welcome whenever your line reaches it.
