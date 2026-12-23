# Innovive Website Build — Claude Code Context

> **LIVE as of 2026-07-06:** production site is now **https://innovive.com** (migrated to new SiteGround hosting, IP 34.174.250.140, valid SSL). REST edits should target **innovive.com** (same voladoadmin app password works — same DB copy). `inno.myvoladolabs.com` is now a SEPARATE staging install; do NOT edit it for live changes. 301 redirects live via Code Snippets snippet #9. GA4: **G-V8ZJQ03BE3** firing sitewide (property 544618753 / stream 15218892880; MOVED 2026-11-10 from Volado's voladolabs.ai GA account 355260418 into the client's **Innovive, LLC account 89752335** with existing permissions kept, per Victoria's 11/9 OK. Do the GA admin work as operations@voladolabs.com (Volado Chrome profile, authuser=1); collin@voladolabs.com cannot see this property. Originally created 2026-07-08 because client access to their property 534747623 stalled AND its tag G-97PG8MC1MH was broken — gtag.js 404). Tag lives in Code Snippets snippet #7; Realtime verified 2026-07-08; GA4 MCP can read the property directly. Cache tip: reactivating single-use snippet #10 flushes SiteGround dynamic cache over REST. Pending: GSC DNS TXT verify + sitemap.

## Staging Site
- URL: https://inno.myvoladolabs.com
- WP Admin: https://inno.myvoladolabs.com/wp-admin/
- Username: voladoadmin
- App Password: ‹REDACTED — see ~/workspace/credentials.md, WordPress / Innovive section› (issued 2026-07-06, post-incident rotation)
- Admin Password: STALE — rotated during June 2026 security incident; get current from Collin

## REST API Auth
All WP edits go through the REST API using HTTP Basic Auth. The same voladoadmin
app password works against both innovive.com (production) and the staging install.

Username: voladoadmin
App password: ‹REDACTED — see ~/workspace/credentials.md›

**This repo is on GitHub. Never commit the password or its base64 form here.**
Load it into the environment for the session instead:

```
export WP_BASIC="$(printf '%s' 'voladoadmin:<app-password-no-spaces>' | base64)"
```

Example curl (production; swap the host for staging):
```
curl -s -H "Authorization: Basic ${WP_BASIC}" \
  "https://innovive.com/wp-json/wp/v2/pages?per_page=100&_fields=id,slug,title,status"
```

Scripts in `content/backups/` follow the same convention and refuse to run
without `WP_BASIC` set.

## Client
- Company: Innovive — B2B life sciences, vivarium products and services
- Contact: Robin Gaffney (rgaffney@innovive.com) — Senior Director
- Internal: Victoria Zimmerman (vzimmerman@innovive.com) — Senior Marketing Manager
- Launch target: June 8, 2026 (non-negotiable)
- Managed by: Collin Wood, Volado Labs

## HubSpot and NetSuite context November 18 2026

The full November 18 HubSpot sync transcript is in `meeting-transcripts/2026-11-18-hubspot-sync.json` and `/Users/collinwood/Volado-Labs/raw/2026-11-18-granola-hubspot-sync.txt`. Current requirements and unresolved mappings are in `/Users/collinwood/Volado-Labs/wiki/clients/innovive.md`.

Victoria wants organization-level customer recognition by email domain, followed by attribution through confirmed purchases. Collin clarified that only NetSuite can establish current-customer status. Do not infer it from HubSpot lifecycle stages, form self-reports, quotes, or a closed-won deal. The live audit found 3,679 companies, 394 contacts, 2,894 deals, 2,711 missing company domains, and 21 duplicate domains. UCLA-DLAM's Customer stage was set by HubSpot deal automation, so it is not direct NetSuite status proof.

Sales-order sync 217153811 was enabled at 5:12 PM CST on November 18 into HubSpot Orders. It requires Innovive subsidiary and Created date after January 1, 2026. All nine statuses map to NetSuite Sales Orders pipeline 2760139466, with 17 default mappings on. At 5:36 PM, company sync 217052616 gained five NetSuite source fields: status, record ID, domain, email, and inactive. It now requires Innovive subsidiary and includes inactive records to prevent stale customer flags. Keep one-way NetSuite to HubSpot, preserve location-level companies, and do not import all roughly 43,000 NetSuite contacts.

The custom reports are live at https://dashboard.voladolabs.ai/innovive?view=purchases. Code and technical rules are in /Users/collinwood/Projects/volado-client-portal-attribution, branch codex/innovive-attribution, also pushed to feat/multi-tenant-platform. Production commit f973914; the Mac mini backend is pinned at f973914 with product reads and Klaviyo click evidence enabled (deployed 2026-11-19; Klaviyo clicks join to HubSpot contacts by email in memory, only the contact id is stored). A dedicated Mac mini refresh runs every 15 minutes. Proof fields are written back to HubSpot contacts. Report records link to HubSpot. Unknown companies are not new customers; historical status stays unknown without dated NetSuite evidence. Orders count once, currencies stay separate, and a dated touch needs an actual order/contact or opportunity/contact connection. Company association alone is not attribution. Product categories remain unclassified until verified.

November 19 verification: NetSuite source status and record IDs have arrived on 4,309 companies and customer recognition works. Orders remain zero. The connector shows 43,450 excluded source orders; all 100 visible samples say Doesn't meet sync criteria. Criteria remain Created date after Jan 1, 2026 AND Subsidiary = Innovive. An expected 2026 order's actual date and subsidiary are still needed to diagnose which condition excludes it. Do not claim this is only a slow import or broaden filters without record evidence. crm.objects.orders.read and crm.objects.line_items.read are approved and saved. Product reads are enabled with INNOVIVE_LINE_ITEMS_READ=1. No eligible orders or product lines are available; product categories remain unclassified until verified. HubSpot currently contains only ticket emails and no marketing events, so external campaign and conference histories need contact-level proof recorded in HubSpot.

November 19 marketing-contact cleanup: 396 total, 348 marketing before cleanup. Scheduled 174 contacts (113 jobs, 21 vendor pitches, 40 bots) to become non-marketing December 1, 2026; two other bots already non-marketing. Current billing does not immediately fall. Dynamic exclusion segment 32 tracks all 176. All four active forms now have createMarketableContact=false. Collin changed HR; we preserved it and changed Contact Us, Inno+ and datasheet request. Non-HubSpot captured-form marketing designation is also off, while data collection stays on. New intake stays non-marketing pending review. Fields, CAPTCHA and notifications are unchanged. The segment itself does not automate future status changes.

November 19 order trace: Collin supplied SO118806, NetSuite internal ID 13273497, then confirmed Created date = 11/17 and Subsidiary = Innovive. In the confirmed-2026-order context, those values satisfy the date and subsidiary criteria. These are user-reported source values; direct NetSuite inspection still requires login at https://668237.app.netsuite.com/app/accounting/transactions/salesord.nl?id=13273497. The all-status connector lookup returned no activity for SO118806, so its exclusion is not established. The working invoice sync has only a Jan 1 date filter and 21,942 records in sync. All nine order statuses are mapped. The log's Activity date is not the source Created date. Before the diagnostic edit, Orders had zero in sync, zero failing and 46,660 excluded; dashboard refresh succeeds.

At 1:34 PM Central November 19, saved and reopened a bounded diagnostic rule on order connection 217153811: (Created date after Jan 1, 2026 AND Subsidiary = Innovive) OR (Record ID = 13273497 AND Created date after Jan 1, 2026). Only SO118806 can bypass the subsidiary predicate. All 17 mappings, nine statuses, one-way direction and other object configurations are unchanged. HubSpot confirmed Order sync has been updated, reset displayed counters and queued a new pass. Result pending; reset exclusions do not prove successful imports. Screenshot: docs/screenshots/2026-11-19-order-subsidiary-single-record-test.jpg. Check this order's result and actual synced source fields before removing the broader subsidiary rule.

## Site Structure — Current Page Inventory
| ID | Slug | Status |
|----|------|--------|
| 38 | home | publish |
| 41 | about | publish (empty) |
| 51 | blog-news | publish |
| 52 | contact | publish (empty) |
| 64 | career | publish (empty) |
| 130 | gnotobiotics | publish |
| 161 | shop | publish |
| 162 | cart | publish |
| 163 | checkout | publish |
| 164 | my-account | publish |
| 388 | compare | publish |
| 565 | mouse-enrichment | publish |
| 696 | rat-feeders | publish |
| 786 | tall-rat | publish |
| 1364 | inno+ | publish |
| 1405 | team (v2) | publish |
| 1444 | about-us | publish |
| 1493 | career (v3) | publish |
| 484 | ca-supply-chain-transparency | draft |
| 3 | privacy-policy | draft |
| 165 | refund-and-returns-policy | draft |

## Brand
- Colors (live Elementor kit #9 globals, verified 2026-10-29): Navy headings #00223D ("Prmary Blue"), Button/link blue #005287 (buttons white text, 8px radius; product H1s also #005287), Blue #00538A, Paragraph #666666, Border/light #DAEBF8, light fills #F6F9FF and #F5F5F5, Icon teal #75C6C1. **No orange anywhere on the site.** The older palette (Navy #1b216b, Blue #3765f8, Light Blue #a8ceff, Orange #f47b2e) is NOT what the live site uses; do not build mockups or pages from it.
- Font: Inter — the ONLY approved font, sitewide (client-approved 6/10; NOT Manrope, NOT Plus Jakarta Sans). All Elementor font_family settings swept to Inter on 6/11; audit via _elementor_data, not generated CSS files.
- Page builder: Elementor Pro
- Host: SiteGround

## Outstanding Feedback — Must Fix Before Launch

### ✅ PROGRESS LOG — 2026-06-02 (Collin/Claude session)
Shipped & verified live (REST edits, cache-flushed, backups in content/backups/):
- SITEWIDE #1 logo ✅ — Innovive wordmark (media id 1716) swapped into global header template 88
- SITEWIDE #3 line-height ✅ — kit #9 custom CSS raises text-editor body copy to 1.6 (verified 14px→22.4px)
- SITEWIDE #4 stretched images ✅ (partial) — object-fit:cover on the distorting fixed-height widgets (tall-rat 29f8d13/3c0db31/a2bbe54/d217dfd, rat-feeders 058b293/1c1cf6b/60d85d6/f9d3fda). "Broken images" were NOT reproduced — all return 200; blank boxes were the stretched containers.
- TALL RAT ✅ partial — removed MOUSE ENRICHMENT badge (7a87fcd), large bottom image (col d07b33a), stray "Features:" (icon-list 629473e), fixed "mouse cage"→"rat cage" (f1bead9). STILL TODO (needs assets): hero rack image + H1, rack spec table (Victoria's doc), cage-component icon links.
- RAT FEEDERS ✅ — removed MOUSE ENRICHMENT badge (b1ac918), removed duplicate R-WIRE-HB card (c61d0c2). Broken images not reproduced.
- MOUSE ENRICHMENT ✅ — badges 4→1 (removed e969163/d183456/c1a0e91), removed dup "Talk to an Expert" CTA (fafd967), fixed "Innovice"→"Innocage" typo (04dd9f7).
- BLOG & NEWS ✅ partial — image-first card order (8 cards), gap 272px→132px (f583c69 pad-bottom 100→20, 8f313d6 pad-top 100→40). STILL TODO: 2-3 reworded titles need authoritative copy; page is HARDCODED static widgets not real posts (dead Read More links, wrong dates, Figma blob in b092473) — real fix is migrating to WP posts.

Decisions made: ignore old empty stubs (about/41, contact/52, team/47, services/45, resources/49) — designer is building replacements under NEW slugs (about-us/1444, contact-us/1671, team-2/1405). Those are HERS, do not edit.
Flag to designer: /team-2/ (1405) renders only 1 of 3 published team members — loop-grid query is capped.
/products/ (43) fatal diagnosed: 3 loop-grid widgets set to "current_query" on a static page (Elementor Pro fatal). Not yet fixed; page is being rebuilt per migration plan anyway.

Round-2 audit (Home, Research Ready, Gnotobiotics, Inno+, About-us, Mouse-lid) + typo fixes shipped:
- Typos fixed ✅: Home "programh"→"program" (dcd4d3b); Research-Ready "ReadyTEAM"→"Ready TEAM" (496019b/2fb7f47) + stripped zero-width spaces (8470001/8390732); Gnotobiotics "Oregon Universit"→"University" (9cb4dd4 — VERIFY real institution name); Mouse-lid "Remay®"→"Reemay®" (8ddc829 ×5) + "lit"→"lid" (f8ea1ae).
- NOT fixed, needs owner/designer/content (round-2 findings):
  - Home (mine): empty heading 9a86385; line-height:1px bug on news-row date/button widgets (de4ca65/436c1d3/cd9f2a6/a2a7ccb/61ef991/1c2b88d); "InnoCycle" vs "closed-loop recycling program" naming (Victoria); Home testimonial 1c2b88d "PfizerTop US Biotech Company" run-together (confirm).
  - Research-Ready (mine): hero bg identical to homepage (b07590e = 7a2ec820…webp); 2 stretched images (c451f71 870x340, 7eb4104 340px); run-on H1 6faab6a; THIN page (~141 words) — Robin questioned if it should be standalone.
  - Gnotobiotics (mine): UNFINISHED video section — video widget 3a43f40 still on DEFAULT Elementor demo URLs + stale "Coming May 2026" copy (7d8036d1/25847bab) + placeholder "video" badge a7b789f; empty heading 2196cbb.
  - Inno+ (designer): empty heading bf26c35 (testimonial author); placeholder stat label "Washing or Setup Global Client" (c0095df, the 500+ stat); line-height:1px on c31915b; 20px line-heights on body widgets.
  - About-us (designer): DUPLICATE belief-card copy cards 3&4 (a732512==8fa2407); card copy doesn't match headings; two CTAs both "our mission and vision".
  - Mouse-lid (designer): placeholder heading "you need this to complete the system" (0eb54f6); MVX5 & MVX12 share same image.
- Line-height global fix caveat: kit #9 CSS covers text-editor BODY copy only; headings/buttons with hard-coded tight/1px line-heights are NOT covered (Home news row, Inno+).

### SITEWIDE (all pages)
1. Wrong logo in global header — Inno+ logo ("inno+") is showing on every page. Must be replaced with the Innovive wordmark. Inno+ should only appear on Inno+ service pages.
2. Product page headers are identical to the homepage — interior pages need a visually distinct header treatment.
3. Font line-height too tight — body text is 14px/20px (1.43 ratio). Increase to minimum 1.5 globally.
4. Product images stretched — image containers force all photos into fixed boxes regardless of native aspect ratio. Fix containers to preserve aspect ratios. Also multiple broken images (blank white boxes) on Tall Rat and Rat Feeders.

### TALL RAT (/tall-rat/)
- Remove hero image. Replace with product name as H1 + full uncut rack image (match current innovive.com layout)
- Add rack specification table — Victoria provided this in the Google Doc, it is missing entirely
- "Features" appears 3x on page — remove stray duplicate in the Innocage section
- "MOUSE ENRICHMENT" badge on a rat page — copy-paste error, remove it
- Remove large Innocage bottom image — page should focus on the rack
- Cage component section: replace large product images with simple icon/shape links to product pages (multiple lids exist for this product)
- Copy needs review for correct application attribution

### RAT FEEDERS (/rat-feeders/)
- Multiple broken images not loading
- R-WIRE-HB product card duplicated with identical content — remove one
- "MOUSE ENRICHMENT" badge on a rat page — remove it

### MOUSE ENRICHMENT (/mouse-enrichment/)
- "MOUSE ENRICHMENT" section badge repeating 4-5 times — reduce to once or remove, let headings carry the hierarchy
- Two identical "Talk to An Expert" CTA buttons side by side — remove duplicate

### BLOG & NEWS (/blog-news/)
- 4 of 8 blog titles are cut off mid-sentence with no ellipsis — increase template character/word limit
- 272px blank gap between Featured Articles and Latest News sections — CSS/empty element issue
- Blog card image is below title/excerpt — should be image first, then title, then excerpt
- One blog card has no image — confirm featured images uploaded for all 8 posts

## Pages Still Empty (need content built)
- /about/ (ID 41) — just a heading, no content
- /contact/ (ID 52) — just a heading, no content
- /resources/ (ID 49) — just a heading, no content
- /services/ (ID 45) — just a heading, no content
- /team/ (ID 47) — just a heading, no content

## Notes
- **Global footer = Elementor template 967** (`global-footer`); global header = template 88. Footer social icons (2026-09-14, per Robin's 9/11 email): five image widgets in container `2be550e` — LinkedIn, X, YouTube, Instagram (instagram.com/innovivellc), Facebook (facebook.com/innovive). House icon style: 36x36 PNG, white rounded tile (rx≈7), official brand-color glyph (~20px). X/Instagram/Facebook are media ids 4334/4336/4335, generated from simple-icons paths via rsvg-convert (SVG upload is blocked, upload PNG). Backup: content/backups/template-967-2026-09-14-pre-social-icons.json.
- **Website assistant (Rasan's AI chat) LIVE 2026-09-30:** embed is HTML widget `ivchat1` at the end of container `6219061` in footer template 967, so it is sitewide. Iframe + inline resize listener, app hosted by Rasan Aycox (Innovive) at `innovive-website-chat-j6eptifb4q-uc.a.run.app`; we own only the embed. Approved version (v4, signed off by Rasan 9/25) is saved at `content/pages/chat-embed-v4-approved.html`: `bottom:88px` clears OneTap + TranslatePress, `z-index:999999` keeps the CookieYes banner on top, listener honours the app's `dismissed` flag and re-applies the last size on resize (the old `Math.min(width, innerWidth)` clamp made the launcher 0px wide when a page loaded before its window had a size). Staging test page: inno.myvoladolabs.com page 4256. Backup: `content/backups/template-967-2026-09-30-pre-chat-embed.json`. To remove, delete widget `ivchat1` from 967 and reactivate snippet #10.
- **CSS integrity guard (2026-07-10; v2 2026-07-28):** production runs Code Snippets **#22 "Elementor CSS integrity guard"** — fixes the recurring "containers collapse to display:inline / page renders flush-left" bug (blanket Elementor purges wiped all `_elementor_css` meta; occasional bad lazy regeneration persisted incomplete CSS that SG page cache then froze). The guard: (A) any Elementor cache purge → synchronous regen of ALL post CSS + SG flush (purge takes ~15s now, that's normal); (B) front-end self-heal of poisoned container CSS; (C) REST writes to `_elementor_data` → instant per-page CSS regen + targeted SG purge. **Never deactivate #22.** After REST page edits no manual purging is needed anymore. Diagnostic tell for the TOTAL-poisoning class: page HTML has `e-con` containers but no `elementor-element-XXXX{--display` rules.
  - **v2 (2026-07-28) — partial-incompleteness detection.** v1 only caught TOTAL poisoning (containers present but zero `--display` rules). On 2026-07-28 the home page (id 38) hero rendered blank: all `--display` rules were present but the hero band `elementor-element-fe996ad`'s `background-image`/`background-color` block was dropped during a regen (hero image 4141 had been media-edited to `...-e1782271851818.webp`), so the white hero heading rendered white-on-white and SG froze it. v1's self-heal saw `--display` and skipped it. v2 adds: (B) also parses `_elementor_data` for elements with a **classic background image** and verifies each has a `background-image` rule in the generated CSS (deep check cached per CSS build via `_volado_css_ok_sig` postmeta, so it runs at most once per generation, not per request); (A) and (C) now **regen-and-verify with one retry** and stamp the good signature. Diagnostic tell for the PARTIAL class: an element whose data has `background_background:classic` + `background_image.url` but whose served CSS has no `elementor-element-XXXX{...background-image:url}`. v1 backup: content/backups/snippet-22-2026-07-28-v1-pre-partialguard.json.
  - **v3 (2026-07-28) — hardened per Henry's review.** Three additions: (1) **rate-limit** the front-end self-heal (B) with a per-post cooldown transient `volado_css_heal_{id}` (10 min) so a genuinely un-healable page can NEVER spin into a regen loop on every request — this closes a real risk in v2 (v2 would re-attempt on every hit for a page that stays incomplete); (2) **value-specific `min_height` check** added to the required set (element with non-zero `min_height` in data must have `min-height:{size}{unit}` in its CSS block) — kept value-specific to dodge Elementor's `--min-height:0px` reset rule; (3) **specific logging** — `volado_css_selfheal_log` / `volado_css_regen_log` options now record the exact `element:declaration` that was missing (e.g. `38 healed; was missing [fe996ad:background-image]`). Checked set kept deliberately TIGHT (classic backgrounds + value-specific min-height only); widths/responsive are intentionally NOT asserted because Elementor legitimately omits defaulted/inherited values (asserting them would cause false-positive heal loops). Validated before deploy: on the healthy home page all 18 derived requirements resolve PRESENT (no false positive); a negative control that strips the hero background is correctly detected. PHP linted clean; verified all pages 200 post-deploy.
- **GA4 conversion tracking (2026-08-19):** production runs Code Snippets **#37 "GA4 form_submit tracking - HubSpot embedded forms"** (front-end, priority 21). Key event **`form_submit`** (ONCE_PER_SESSION) fires for the Contact-Us (`4207ae0e…`) and Inno+ (`28d17095…`) forms; the HR form (`b29ca828…`) fires **`job_application`** instead, deliberately, so job applicants cannot inflate the only conversion metric the site has. Custom dimensions `form_name` and `form_id` registered on property 544618753.
  - **Why a snippet and not Enhanced Measurement:** `formInteractionsEnabled` was already true and produced ZERO form events in six weeks. HubSpot's newer embed (`js-na2.hsforms.net/forms/embed/246069906.js` + `div.hs-form-frame`) renders the form in a **cross-origin iframe**, which GA4 Enhanced Measurement cannot observe. #37 listens for HubSpot's `hsFormCallback` / `onFormSubmitted` postMessage instead.
  - **Origin-checked:** only `*.hsforms.net|.hsforms.com|.hubspot.com|.hubapi.com` messages are honoured, so the Google Maps iframe on /contact/ (or any injected script) cannot manufacture a conversion. **Consent-gated for free:** it emits only via `window.gtag`, which snippet #7 defines ONLY after CookieYes analytics consent.
  - Naming is deliberate: `form_submit`, NOT `generate_lead`. GA4 cannot tell a sales inquiry from a service request; only HubSpot can, once the `inquiry_type` property exists. Backup: `content/backups/snippet-37-2026-08-19-ga4-form-tracking.json`; snippet #7 pre-change backup: `content/backups/snippet-7-2026-08-19-pre-formsubmit.json`.
  - Cache note: after activating #37 the page still served the old HTML until snippet #10 was reactivated to flush SiteGround dynamic cache. Expect that for any wp_head change.
- **LinkedIn Insight Tag (2026-09-08):** production runs Code Snippets **#40 "LinkedIn Insight Tag - innovive.com (consent-gated, production only)"** (front-end, priority 20). Partner ID **9263068**, LinkedIn ad account 514047946. Built to mirror snippet #7 exactly: host-gated to `innovive.com` so staging stays dark, and emits nothing until the `cookieyes-consent` cookie carries `advertisement:yes`. A `cookieyes_consent_update` listener means a visitor who accepts *after* landing is still picked up without a reload, which was verified live.
  - **LinkedIn's `<noscript>` beacon is deliberately omitted.** LinkedIn's official snippet ships an `<img src="https://px.ads.linkedin.com/collect/?pid=9263068&fmt=gif">` inside `<noscript>`. That fires regardless of JavaScript and therefore regardless of consent, which would defeat the gate the rest of the snippet exists to enforce. Do not paste LinkedIn's snippet in verbatim if this is ever rebuilt.
  - **`window.lintrk` shim is kept** (LinkedIn's queue stub, defined inside the gate) so conversions can be fired programmatically later, e.g. mirroring #37's HubSpot form hook against conversion rule 28151420. It never exists for a visitor who has not consented.
  - **Snippet #39 "classify LinkedIn as CookieYes Advertisement"** was activated first. It files six cookies (`li_fat_id`, `lms_ads`, `UserMatchHistory`, `AnalyticsSyncHistory`, `li_sugr`, `bcookie`) under CookieYes's `advertisement` category so the preference centre describes them accurately, then pushes the inventory to the CookieYes cloud. Idempotent, self-disables via option `volado_cookieyes_linkedin_advertisement_v1`.
  - **Verified live 2026-09-08** in a real browser: with `advertisement:no` no LinkedIn request fires at all; after Accept All, `snap.licdn.com/li.lms-analytics/insight.min.js` loads and `px.ads.linkedin.com/collect?...&pid=9263068` fires, and `lintrk.q` is replaced by LinkedIn's real implementation. Source of truth: `content/snippets/40-linkedin-insight-tag.php`.
  - **Consent caveat to state whenever these numbers are reported:** LinkedIn only ever sees conversions from visitors who accept advertising cookies, so counted conversions run below true conversions. Cache note: as with any wp_head change, reactivate #10 to flush SiteGround dynamic cache, and expect the uncached page to be correct before the cached one is.
- **Elementor Element Caching DISABLED (2026-07-10):** `elementor_element_cache_ttl` set to `disable`. It was caching rendered widget HTML for 24h, so REST **content** edits (heading/title/link text) didn't appear on the front end until a full Elementor cache clear — a separate stale-content bug from the CSS one above. With it off + guard #22's per-edit SG purge, REST content edits now show **immediately** (proven with a live test). SG full-page cache is still the primary perf layer. To re-enable for performance, turn it back on in Elementor → Settings → Performance → Element Caching, but then add per-post element-cache invalidation to guard #22's `_elementor_data` hook or content edits will go stale again.
- **EU recycling page (2026-10-20):** page 3335 `/recycling-eu/` is PUBLISHED again for an EU banner QR code (Robin). Snippet **#28** (301 `/recycling-eu` to innocycle.com) is DEACTIVATED; do not reactivate it while the QR code is in use. Copy is the exact Wix text as of 2026-10-21 (rewrite-only sections removed); do not re-expand it without Robin's sign-off. Redesigned 2026-10-29 (navy split hero with PET-flakes photo replacing the green band, benefit cards, two photo step cards, materials chip grid + RIC 1 note, navy CTA band); still Wix copy only, plus UI labels "EU Recycling", "Step 1/2", "Ask About Availability". Layout is generated by `content/pages/recycling-eu-3335-build.py` (reads a page JSON, writes the payload); pre-redesign backup page-3335-2026-10-29-pre-redesign.json. Backups in content/backups/*-2026-10-20-* and page-3335-2026-10-21-pre-wix-copy.json.
- Elementor data is stored in _elementor_data post meta — large JSON blobs, handle carefully
- When editing pages via REST API, always use --data @/tmp/file.json for payloads, never inline JSON
- SiteGround has two cache layers: Elementor CSS cache (flush in WP Admin > Elementor > Tools) and SiteGround Dynamic Cache (flush via Site Tools)
- Draft pages return 404 to unauthenticated visitors
- The /products/ page has a PHP fatal error — investigate before touching
