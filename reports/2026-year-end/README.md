# Innovive 2026 year-end marketing report: FIRST DRAFT

**Status:** draft, data through **2026-12-21**. Not sent to the client. Robin's deadline for her slides is Jan 5, 2027; Collin owes this by Jan 4. Refresh after Dec 31 (steps below).

**Metric choice:** Robin said on Dec 16 she would send a list of what she needs from HubSpot and the dashboard. No list had arrived by Dec 22 (checked Gmail and the vault). So this draft uses a default set covering July to December 2026, the six months since the new site launched. Swap slides in or out once her list arrives.

## Slides (1920x1080 PNG, in `slides/`)

| # | File | Headline |
|---|---|---|
| 1 | `01-at-a-glance.png` | Six KPI tiles |
| 2 | `02-sales-inquiries.png` | 81 sales inquiries, by month, by source, and how 311 submissions were sorted |
| 3 | `03-website-search.png` | Visits, channels, Google clicks and CTR, engagement, AI-assistant visits |
| 4 | `04-hubspot.png` | Contacts, lifecycle, "how did you hear" answers, what is connected |
| 5 | `05-email-social.png` | Klaviyo totals and clicks by month, LinkedIn reach and top posts |
| 6 | `06-wins.png` | Tufts $52,064 order traced to a web inquiry, plus foundations built |

## Numbers (Jul 1 to Dec 21, 2026)

| Metric | Value | Source |
|---|---|---|
| Sales inquiries (classified form fills) | **81** (Jul 14, Aug 16, Sep 16, Oct 19, Nov 13, Dec 3*) | HubSpot via portal store |
| Form submissions, all types | 311: 129 job applications, 81 sales, 30 not yet reviewed, 23 bot spam, 21 vendor, 27 service/customer/general | same |
| Sales inquiry source | Organic search 43, Direct 37, Referral 1 | HubSpot original source |
| "How did you hear" (Aug–Dec) | Already a customer 30, Search engine 19, Other 15, Colleague 7, Trade show 7, LinkedIn 2 | HubSpot form field |
| Website sessions | **8,550** (Jul 2,402 incl. launch; Dec 761*) | GA4 |
| Organic search share of sessions | 58.2% (4,979) | GA4 channel |
| AI-assistant sessions | 96 (vs 1 in Jan–Jun) | GA4 channel |
| Engagement rate | 46.7% (Jul) → 56.9% avg (Aug–Nov) | GA4 |
| Google search clicks | **6,621** | Search Console (synced to portal store; GSC MCP not needed) |
| Google CTR | 6.2% avg (May–Jul) → 8.4% avg (Sep–Nov) | Search Console |
| HubSpot contacts | **616** total; 527 created since Jul 1; 541 Lead, 50 SQL, 25 other | HubSpot connector, read 2026-12-22 |
| AALAS 2026 import | 167 new, 6 updated (Dec 14) | Vault |
| Klaviyo | 7 campaigns, 15,449 delivered, 25.6% open, **8.9% click** (Jan–Jun 6.0%) | Klaviyo via portal store |
| LinkedIn | 25 posts, 29,686 post impressions (Jul–Nov); followers 6,142 → 6,341 (Jun→Sep) | Metricool via portal store |
| Tufts SO119052 | **$52,064**, traced to Sherry Castonguay's Oct 16 organic-search Contact Us inquiry (HubSpot 538407347910, re-confirmed today: source ORGANIC_SEARCH, created Oct 16) | HubSpot + vault |

\* December is partial (through Dec 21).

Every figure on the slides is written to `data/numbers.json` on each build.

## Estimated, partial or missing. Read before sending

1. **December is partial.** Dec bars are drawn dashed/light. 15 December submissions are still unclassified, so December sales inquiries (3) will rise once they are reviewed. Classify them before the final build.
2. **LinkedIn account-level data stops after September.** From October on, the connector returns followers = 18 and zero impressions. That is a sync fault, not real. Post-level impressions still sync and are used for Jul–Nov, and follower growth is shown only for Jul–Sep. Fix the Metricool/LinkedIn sync or read Oct–Dec followers by hand from LinkedIn Page analytics.
3. **Things left off the slides on purpose** (Robin's November board slides showed positives only): Search Console **impressions fell** from 115,391 (Jan–Jun) to 89,887 (Jul–Dec), and monthly clicks drifted from about 1,270 to 1,015 (Nov). Average position was 8.4 in Nov and 10.5 in partial Dec. Have an answer ready if the board asks.
4. **CCRM Fertility $76,644** is a name match only (May 5 Wix form, then deals closed Sep 8). It is in `manual.json` but not on any slide. Sales should confirm it before it is used as board example #2.
5. **The Tufts order is not yet associated to Sherry's contact in HubSpot.** Our connector lacks `crm.objects.orders.read`. The match rests on product, quantity and date. Isaiah's AALAS-dinner link is still unconfirmed, so the slide says "web inquiry" and does not mention AALAS.
6. **No ad spend or ROI.** The Dec 10 notes say the report should "support event and advertising ROI". There is no ad spend in the store: the GCC LinkedIn campaign drove only 31 GA4 sessions, and 2027 paid search has not launched. Event ROI comes down to Tufts plus the 7 trade-show self-reports. Add a cost slide only if Robin supplies spend.
7. **Lifecycle counts are a snapshot**, not history. Re-read them after Dec 31.
8. "Content published" is a qualitative list. No blogs were published after June 18, so there is no blog-count metric.

## Refresh after Dec 31

From `~/Projects/innovive/reports/2026-year-end/`:

1. **Classify late-December form fills** in the dashboard review queue, so December sales inquiries are final. The nightly portal sync must have run after Dec 31 (it runs at 10:02 UTC).
2. **Re-pull portal data.** Run `build/portal_query.sql` against Supabase project `cgnljzfrwjtsmrjggtao`. The easy route is the Supabase MCP `execute_sql` in a Claude session. Save the JSON array it returns, unwrapped, as `data/portal.json`. The query already covers the whole of 2026, so it needs no edits.
3. **Update `data/manual.json`:** set `as_of` to `2026-12-31`. Re-read the HubSpot totals (Contacts index: total, Create date ≥ Jul 1, and count by Lifecycle stage) and set `hubspot.read`. Add any new confirmed wins.
4. **Build:** `python3 build/build.py`. This rewrites `slides/*.png` and `data/numbers.json`. It needs Google Chrome and the standard library only, and needs internet for the Manrope font (otherwise it falls back to Source Sans Pro).
5. **Check:** open each PNG. Once December is complete the dashed "Dec*" styling disappears automatically. Then compare `numbers.json` against the dashboard.

The "December partial" flag comes from the portal's `is_partial` field, so after the Jan 1 sync December renders as a normal month.
