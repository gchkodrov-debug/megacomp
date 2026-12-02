# PROVADIA — FULL SITE AUDIT LEDGER

**Ordered by the founder 2026-12-01 17:46 CT. Audit only — nothing was fixed, deployed or changed.**
Every row is tied to a URL actually fetched live from https://provadiacoin.com on 2026-12-01 (evening, CT).
Raw evidence: `raw/fetch_results.json` (status/bytes/sha256 per URL) · `raw/parse_results.json` (links, handlers, media) · `raw/buttons_v2.json` (button classification) · `raw/render_results.json` + `raw/shots/*.png` (headless renders) · `raw/audit_rows.csv` (this ledger as data).

**Scope note on motion:** renders are still screenshots from a cloud headless browser. Whether films *move* and how interactions *feel* cannot be judged from them (house law: cloud-browser motion verdicts are not evidence). This ledger judges: page loads, links, buttons wired, media present, page renders populated, mobile fit. Button verdicts are static-evidence verdicts: a button counts LIVE when its id, class or data-* attribute is bound in an inline or loaded script (spot-verified by hand for the shared calm-toggle, the catalogue gyro rooms, the Agora auth tabs, the Record tour doors, the coin pulse controls and the print buttons — all genuinely bound). Buttons a page itself marks disabled / aria-disabled and labels 'coming soon' or 'locked' are counted separately as inert-by-design, not defects.

**How to read the columns:** Links live/dead = working internal+external+in-page links / links whose target is missing. Buttons live/dead = wired / no handler found. Media OK/missing = referenced media files that answer / that fail. Pages reachable at both `/path/` and `/path/index.html` appear once per URL fetched.

| # | Page / door / world | Status | Bytes | Links live/dead | Buttons live/dead | Media OK/missing | Render | Verdict | Defect, in plain words |
|---|---|---|---|---|---|---|---|---|---|
| 1 | / | 200 | 159869 | 65/0 | 23/0 | 26/0 | rendered — populated (409 visible elements, shot 520112 B) | **RED** | horizontal overflow: page is 1367px wide in a 1280px window — content spills sideways · mobile (390px) horizontal overflow: page renders 434px wide — content spills sideways on a phone |
| 2 | /about/ | 200 | 23016 | 21/0 | 4/0 | 6/0 | rendered — populated (245 visible elements, shot 435762 B) | **GREEN** | — |
| 3 | /account/ | 200 | 15438 | 16/0 | 0/0 | 8/0 | rendered — populated (109 visible elements, shot 367971 B) | **GREEN** | — |
| 4 | /agora/ | 200 | 39639 | 23/0 | 9/0 | 18/0 | rendered — populated (321 visible elements, shot 420362 B) | **GREEN** | — |
| 5 | /anchor/ | 200 | 34298 | 0/0 | 1/0 | 0/0 | not rendered | **GREEN** | — |
| 6 | /catalogue.json | 404 | 1805 | 0/0 | – | – | not rendered | **RED** | page returns HTTP 404 — a visitor gets the 404 page |
| 7 | /catalogue/ | 200 | 102512 | 198/0 | 22/0 | 10/0 | rendered — populated (317 visible elements, shot 501408 B) | **GREEN** | — |
| 8 | /catalogue/index.html | 200 | 102512 | 198/0 | 22/0 | 10/0 | not rendered | **GREEN** | — |
| 9 | /coin/ | 200 | 32357 | 25/0 | 16/0 | 22/0 | rendered — populated (210 visible elements, shot 338466 B) | **RED** | horizontal overflow: page is 1323px wide in a 1280px window — content spills sideways |
| 10 | /ecosystem/ | 200 | 24767 | 19/0 | 0/0 | 6/0 | not rendered | **GREEN** | — |
| 11 | /engines/captain/ | 200 | 2086 | 0/0 | 0/0 | 0/0 | not rendered | **GREEN** | — |
| 12 | /fused-template.html | 200 | 21799 | 9/0 | 5/0 | 3/0 | not rendered | **GREEN** | — |
| 13 | /genesis/ | 200 | 18724 | 15/0 | 1/0 | 5/0 | not rendered | **GREEN** | — |
| 14 | /grand-library/ | 200 | 4321 | 5/0 | 0/0 | 3/0 | rendered — populated (40 visible elements, shot 476647 B) | **GREEN** | — |
| 15 | /grand-library/catalogue.json | 200 | 179472 | 0/0 | – | – | not rendered | **GREEN** | — |
| 16 | /grand-library/grand-library-arrival/ | 200 | 20436 | 5/0 | 7/0 | 2/0 | not rendered | **GREEN** | — |
| 17 | /grand-library/grand-library-arrival/index.html | 200 | 20436 | 5/0 | 7/0 | 2/0 | not rendered | **GREEN** | — |
| 18 | /grand-library/grand-library-awakening/ | 200 | 23684 | 4/0 | 8/0 | 2/0 | not rendered | **GREEN** | — |
| 19 | /grand-library/grand-library-awakening/index.html | 200 | 23684 | 4/0 | 8/0 | 2/0 | not rendered | **GREEN** | — |
| 20 | /grand-library/grand-library-discovery/ | 200 | 21172 | 3/0 | 9/0 | 4/0 | not rendered | **GREEN** | — |
| 21 | /grand-library/grand-library-discovery/index.html | 200 | 21172 | 3/0 | 9/0 | 4/0 | not rendered | **GREEN** | — |
| 22 | /grand-library/grand-library-listing/ | 200 | 93824 | 3/0 | 25/0 | 42/0 | rendered — populated (285 visible elements, shot 1340529 B) | **RED** | KNOWN-FIX-IN-BUILD: the 52 product cards are plain text boxes, not links — clicking a product does nothing (founder found this customer-eye 2026-12-01 17:45 CT; card-door fix already in build) |
| 23 | /grand-library/grand-library-listing/index.html | 200 | 93824 | 3/0 | 25/0 | 42/0 | not rendered | **GREEN** | — |
| 24 | /grand-library/heart.html | 200 | 1177 | 5/0 | 0/0 | 0/0 | not rendered | **GREEN** | — |
| 25 | /grand-library/heart/ | 200 | 8968 | 0/0 | 1/0 | 0/0 | not rendered | **GREEN** | — |
| 26 | /grand-library/index.html | 200 | 4321 | 5/0 | 0/0 | 3/0 | not rendered | **GREEN** | — |
| 27 | /grand-library/library-501-journey/grand_library_501_journey.html | 200 | 156445 | 7/0 | 26/0 | 1/0 | rendered — populated (361 visible elements, shot 630922 B) | **GREEN** | — |
| 28 | /grand-library/library-501-journey/reseller_business_os.html | 200 | 245655 | 0/0 | 43/0 | 0/0 | not rendered | **GREEN** | — |
| 29 | /grand-library/library.html | 200 | 1471 | 9/0 | 0/0 | 0/0 | not rendered | **GREEN** | — |
| 30 | /grand-library/library/ | 200 | 17644 | 0/0 | 9/0 | 1/0 | not rendered | **GREEN** | — |
| 31 | /grand-library/product-501-cinematic/provadia_501_reseller_living_software.html | 200 | 1574801 | 0/0 | 83/0 | 0/0 | rendered — populated (140 visible elements, shot 746232 B) | **GREEN** | — |
| 32 | /grand-library/product-501.html | 200 | 1207 | 5/0 | 0/0 | 0/0 | not rendered | **GREEN** | — |
| 33 | /grand-library/product-501/LIVING_501.html | 200 | 245655 | 0/0 | 43/0 | 0/0 | not rendered | **GREEN** | — |
| 34 | /grand-library/product-502-cinematic/provadia_502_contractor_living_software.html | 200 | 2556663 | 0/0 | 78/0 | 0/0 | rendered — populated (166 visible elements, shot 705232 B) | **GREEN** | — |
| 35 | /grand-library/product-502.html | 200 | 1223 | 5/0 | 0/0 | 0/0 | not rendered | **GREEN** | — |
| 36 | /grand-library/product-502/LIVING_502.html | 200 | 175622 | 0/0 | 38/0 | 0/0 | not rendered | **GREEN** | — |
| 37 | /grand-library/shared-intelligence/product-501/LIVING_501.html | 200 | 245655 | 0/0 | 43/0 | 0/0 | not rendered | **GREEN** | — |
| 38 | /grand-library/shared-intelligence/product-502/LIVING_502.html | 200 | 175622 | 0/0 | 38/0 | 0/0 | not rendered | **GREEN** | — |
| 39 | /grand-library/solnik.html | 200 | 1191 | 5/0 | 0/0 | 0/0 | not rendered | **GREEN** | — |
| 40 | /grand-library/solnik/ | 200 | 24042 | 0/0 | 5/0 | 2/0 | not rendered | **GREEN** | — |
| 41 | /knock/ | 200 | 53303 | 14/0 | 4/0 | 8/0 | rendered — populated (380 visible elements, shot 459662 B) | **GREEN** | — |
| 42 | /listings/ancient-underground-mine-world.html | 200 | 8573 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 43 | /listings/blockchain-evidence-exporter.html | 200 | 8561 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 44 | /listings/cinematic-web3-landing-page.html | 200 | 8514 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 45 | /listings/community-foundations.html | 200 | 8193 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 46 | /listings/complete-3d-web3-website-builder-kit.html | 200 | 8642 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 47 | /listings/complete-founder-launch-asset-bundle.html | 200 | 8691 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 48 | /listings/complete-solana-transparency-suite.html | 200 | 8596 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 49 | /listings/complete-token-brand-identity-kit.html | 200 | 8587 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 50 | /listings/crypto-3d-logo-animation-pack.html | 200 | 8525 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 51 | /listings/custom-build.html | 200 | 8718 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 52 | /listings/editable-tokenomics-disclosure-kit.html | 200 | 8625 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 53 | /listings/founder-website.html | 200 | 15406 | 20/0 | 1/0 | 5/0 | not rendered | **GREEN** | — |
| 54 | /listings/hash-chained-project-log-software.html | 200 | 8592 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 55 | /listings/interactive-3d-coin-website.html | 200 | 8610 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 56 | /listings/keeper.html | 200 | 35331 | 22/0 | 7/0 | 8/0 | not rendered | **GREEN** | — |
| 57 | /listings/launch-completion.html | 200 | 16343 | 20/0 | 1/0 | 5/0 | not rendered | **GREEN** | — |
| 58 | /listings/launch-identity-bundle.html | 200 | 8202 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 59 | /listings/mint-twin.html | 200 | 61164 | 22/0 | 11/0 | 15/0 | not rendered | **GREEN** | — |
| 60 | /listings/mint.html | 200 | 70238 | 22/0 | 13/0 | 28/0 | not rendered | **GREEN** | — |
| 61 | /listings/nft-art-preparation.html | 200 | 8200 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 62 | /listings/object-film.html | 200 | 8107 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 63 | /listings/open-source-delivery-proof-portal.html | 200 | 8584 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 64 | /listings/project-book.html | 200 | 15001 | 20/0 | 1/0 | 5/0 | not rendered | **GREEN** | — |
| 65 | /listings/project-claim-verification-toolkit.html | 200 | 8581 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 66 | /listings/public-transaction-receipt-builder.html | 200 | 8617 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 67 | /listings/read-only-wallet-activity-explorer.html | 200 | 8633 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 68 | /listings/recovery-desk.html | 200 | 8287 | 20/0 | 1/0 | 5/0 | not rendered | **GREEN** | — |
| 69 | /listings/scroll-assembly-product-page.html | 200 | 17504 | 20/0 | 1/0 | 7/0 | not rendered | **GREEN** | — |
| 70 | /listings/solana-launch-documentation-pack.html | 200 | 8582 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 71 | /listings/solana-token-authority-inspector.html | 200 | 8585 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 72 | /listings/token-metadata-asset-preparation-kit.html | 200 | 8661 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 73 | /listings/token-project-transparency-dashboard.html | 200 | 8602 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 74 | /listings/token-roadmap-visual-builder.html | 200 | 8563 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 75 | /listings/token-supply-disclosure-generator.html | 200 | 8629 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 76 | /listings/token-website-brand-bundle.html | 200 | 8557 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 77 | /listings/web3-social-graphic-template-library.html | 200 | 8668 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 78 | /listings/web3-whitepaper-layout-diagram-kit.html | 200 | 8607 | 20/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 79 | /next/ | 200 | 153413 | 63/0 | 23/0 | 14/0 | rendered — populated (264 visible elements, shot 767262 B) | **RED** | horizontal overflow: page is 1408px wide in a 1280px window — content spills sideways |
| 80 | /privacy/ | 200 | 13833 | 16/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 81 | /record/ | 200 | 59989 | 29/0 | 7/0 | 23/0 | rendered — populated (899 visible elements, shot 473062 B) | **GREEN** | — |
| 82 | /scroll-demo/ | 200 | 12448 | 17/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 83 | /studio/ | 200 | 19929 | 21/0 | 1/0 | 6/0 | not rendered | **GREEN** | — |
| 84 | /terms/ | 200 | 13294 | 16/0 | 1/0 | 4/0 | not rendered | **GREEN** | — |
| 85 | /wall/ | 200 | 21101 | 13/0 | 0/0 | 10/0 | rendered — populated (426 visible elements, shot 254408 B) | **GREEN** | — |
| 86 | /worlds/ | 200 | 9838 | 27/0 | 0/0 | 0/0 | rendered — populated (162 visible elements, shot 132599 B) | **GREEN** | — |
| 87 | /worlds/ai-workforce/ | 200 | 2124 | 2/0 | 0/0 | 0/0 | rendered — populated (11 visible elements, shot 41061 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 88 | /worlds/captains-outpost/ | 200 | 2278 | 2/0 | 0/0 | 0/0 | rendered — populated (12 visible elements, shot 53672 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 89 | /worlds/chamber-of-possibilities/ | 200 | 7566 | 2/0 | 0/0 | 12/0 | rendered — populated (34 visible elements, shot 219338 B) | **RED** | header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 90 | /worlds/chamber-of-trust/ | 200 | 2128 | 2/0 | 0/0 | 0/0 | rendered — populated (11 visible elements, shot 41225 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 91 | /worlds/idea-foundry/ | 200 | 2328 | 2/0 | 0/0 | 0/0 | rendered — populated (12 visible elements, shot 56738 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 92 | /worlds/intelligence-universe/ | 200 | 2140 | 2/0 | 0/0 | 0/0 | rendered — populated (11 visible elements, shot 41132 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 93 | /worlds/living-heart/ | 200 | 2141 | 2/0 | 0/0 | 0/0 | rendered — populated (11 visible elements, shot 40968 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 94 | /worlds/living-scrolls/ | 200 | 2211 | 2/0 | 0/0 | 0/0 | rendered — populated (12 visible elements, shot 48314 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 95 | /worlds/my-provadia/ | 200 | 2332 | 4/0 | 0/0 | 0/0 | rendered — populated (14 visible elements, shot 55813 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 96 | /worlds/observatory/ | 200 | 2123 | 2/0 | 0/0 | 0/0 | rendered — populated (11 visible elements, shot 41318 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 97 | /worlds/social-media-universe/ | 200 | 2130 | 2/0 | 0/0 | 0/0 | rendered — populated (11 visible elements, shot 41985 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 98 | /worlds/software-factory/ | 200 | 2215 | 2/0 | 0/0 | 0/0 | rendered — populated (12 visible elements, shot 48353 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 99 | /worlds/software-hospital/ | 200 | 2129 | 2/0 | 0/0 | 0/0 | rendered — populated (11 visible elements, shot 42683 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 100 | /worlds/sovereign-estates/ | 200 | 3512 | 2/0 | 0/0 | 0/0 | rendered — populated (15 visible elements, shot 145561 B) | **RED** | door is a text-only 'under construction' shelf (no film, no rooms); its copy still offers rentals ('sell them, or rent them — rent ends by the clock') although the founder's 2026-12-01 World 26 amendment abolished rentals — the page promises a business that no longer exists |
| 101 | /worlds/space-worlds/ | 200 | 2228 | 2/0 | 0/0 | 0/0 | rendered — populated (12 visible elements, shot 48940 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 102 | /worlds/time-machine/ | 200 | 2129 | 2/0 | 0/0 | 0/0 | rendered — populated (11 visible elements, shot 40103 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 103 | /worlds/umbrella-galaxy/ | 200 | 7571 | 2/0 | 0/0 | 12/0 | rendered — populated (35 visible elements, shot 585861 B) | **RED** | header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 104 | /worlds/underground-mine/ | 200 | 2246 | 2/0 | 0/0 | 0/0 | rendered — populated (12 visible elements, shot 50497 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |
| 105 | /worlds/web3-services/ | 200 | 2143 | 2/0 | 0/0 | 0/0 | rendered — populated (11 visible elements, shot 44710 B) | **RED** | door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26 |

## TOTALS

- **Pages/URLs checked: 105** (98 repo pages + crawl-discovered variants and the two catalogue.json addresses)
- **GREEN: 81**
- **RED: 24**
- **Buttons checked: 725** — live 711 · dead 0 · inert-by-design (labelled coming-soon/locked) 14
- **Media files verified: 213** — 212 answer 200, 1 flagged (1 is a script-text false positive, see notes)
- **Internal link targets verified: 89** — broken: 0

## RED LIST — sorted by visitor impact

1. **/** — horizontal overflow: page is 1367px wide in a 1280px window — content spills sideways · mobile (390px) horizontal overflow: page renders 434px wide — content spills sideways on a phone
2. **/grand-library/grand-library-listing/** — KNOWN-FIX-IN-BUILD: the 52 product cards are plain text boxes, not links — clicking a product does nothing (founder found this customer-eye 2026-12-01 17:45 CT; card-door fix already in build)
3. **/catalogue.json** — page returns HTTP 404 — a visitor gets the 404 page
4. **/worlds/ai-workforce/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
5. **/worlds/captains-outpost/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
6. **/worlds/chamber-of-possibilities/** — header still counts 'Twenty-Five' worlds; the civilization has 26
7. **/worlds/chamber-of-trust/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
8. **/worlds/idea-foundry/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
9. **/worlds/intelligence-universe/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
10. **/worlds/living-heart/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
11. **/worlds/living-scrolls/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
12. **/worlds/my-provadia/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
13. **/worlds/observatory/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
14. **/worlds/social-media-universe/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
15. **/worlds/software-factory/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
16. **/worlds/software-hospital/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
17. **/worlds/sovereign-estates/** — door is a text-only 'under construction' shelf (no film, no rooms); its copy still offers rentals ('sell them, or rent them — rent ends by the clock') although the founder's 2026-12-01 World 26 amendment abolished rentals — the page promises a business that no longer exists
18. **/worlds/space-worlds/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
19. **/worlds/time-machine/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
20. **/worlds/umbrella-galaxy/** — header still counts 'Twenty-Five' worlds; the civilization has 26
21. **/worlds/underground-mine/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
22. **/worlds/web3-services/** — door opens to a labelled empty shelf — the page itself says 'SHELF BUILT — THIS WORLD IS UNDER CONSTRUCTION'; no film, no images, no world content behind the door · header still counts 'Twenty-Five' worlds; the civilization has 26
23. **/coin/** — horizontal overflow: page is 1323px wide in a 1280px window — content spills sideways
24. **/next/** — horizontal overflow: page is 1408px wide in a 1280px window — content spills sideways

## NOTES (honest limits of this audit)

- The 6 `href="#"` links (entry 'Enter →' ×2 pages, listing 'Open the product full-screen') are placeholders whose destination the page's own script writes when a portal/product is chosen — verified in the page source. They are not counted as dead links, but without JavaScript they go nowhere.
- One 'missing media' flag (`/grand-library/grand-library-arrival/+ m.poster +`) is a JavaScript template fragment caught by the media parser, not a real file — no visitor impact.
- Many `<video>` elements carry no `src` in the HTML because the site's media scripts assign film files at runtime; every film file those scripts point at was verified over HTTP (213 media checks). At first-viewport capture, lazy-loaded films below the fold had not loaded yet — that is the site's own lazy-load design, not missing media.
- World doors W01–W24 do not each have a separate page: the site carries 19 named world doors under /worlds/. 17 of the 19 are placeholder shelves (see red list); Chamber of Possibilities and Umbrella Galaxy carry films; Sovereign Estates (World 26) is text-only.
- The duplicate rows `/path/` and `/path/index.html` are the same file at two addresses; both answer 200.
