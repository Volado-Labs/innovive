#!/usr/bin/env python3
"""Build Innovive year-end slide images from data/portal.json + data/manual.json.

Usage:  python3 build/build.py            (from reports/2026-year-end/)
Output: slides/*.html and slides/*.png (1920x1080), plus data/numbers.json (every figure on the slides).
Needs Google Chrome at the standard macOS path; no Python packages beyond the standard library.
"""
import json, os, subprocess, sys, html
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA, OUT = ROOT / "data", ROOT / "slides"
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
H2 = list(range(7, 13))  # July..December

NAVY, BLUE, LIGHT, ORANGE, TEXT, MUTED = "#1b216b", "#3765f8", "#a8ceff", "#f47b2e", "#242d28", "#5b6472"

# ---------- data ----------
def load_portal():
    rows = json.loads((DATA / "portal.json").read_text())
    s = {}
    for r in rows:
        prov, metric, dk, dv = r["series"].split("|", 3)
        vals = {}
        for pair in (r["vals"] or "").split(","):
            if not pair:
                continue
            m, _, v = pair.partition(":")
            vals[int(m)] = float(v) if v not in ("", None) else None
        partial = {int(x) for x in (r.get("partial") or "").split(",") if x}
        s[(prov, metric, dk, dv)] = {"vals": vals, "partial": partial}
    return s

P = load_portal()
M = json.loads((DATA / "manual.json").read_text())

def series(prov, metric, dk="-", dv="-"):
    return P.get((prov, metric, dk, dv), {"vals": {}, "partial": set()})

def val(prov, metric, m, dk="-", dv="-"):
    v = series(prov, metric, dk, dv)["vals"].get(m)
    return v or 0.0

def total(prov, metric, months=H2, dk="-", dv="-"):
    return sum(val(prov, metric, m, dk, dv) for m in months)

def dims(prov, metric, dk):
    return sorted({k[3] for k in P if k[0] == prov and k[1] == metric and k[2] == dk})

def is_partial(prov, metric, m):
    return m in series(prov, metric)["partial"]

LAST = max(m for m in H2 if series("ga4", "sessions")["vals"].get(m) is not None)
DEC_PARTIAL = is_partial("ga4", "sessions", 12)
AS_OF = M["as_of"]
fmt = lambda n: f"{n:,.0f}"
pct = lambda x: f"{x*100:.1f}%"

# ---------- numbers ----------
N = {}
N["sales_inquiries"] = total("hubspot", "submissions_by_type", dk="inquiry_type", dv="sales_inquiry")
N["sales_by_month"] = {MONTHS[m-1]: val("hubspot", "submissions_by_type", m, "inquiry_type", "sales_inquiry") for m in H2}
N["unclassified_dec"] = val("hubspot", "submissions_by_type", 12, "inquiry_type", "unclassified")
N["unclassified_h2"] = total("hubspot", "submissions_by_type", dk="inquiry_type", dv="unclassified")
N["form_submissions"] = total("hubspot", "form_submissions")
N["by_type"] = {d: total("hubspot", "submissions_by_type", dk="inquiry_type", dv=d) for d in dims("hubspot", "submissions_by_type", "inquiry_type")}
N["lead_sources"] = {d: total("hubspot", "leads", dk="original_source", dv=d) for d in dims("hubspot", "leads", "original_source")}
N["self_reported"] = {d: total("hubspot", "form_submissions", dk="self_reported_source", dv=d) for d in dims("hubspot", "form_submissions", "self_reported_source")}
N["sessions"] = total("ga4", "sessions")
N["sessions_by_month"] = {MONTHS[m-1]: val("ga4", "sessions", m) for m in H2}
N["channels"] = {d: total("ga4", "sessions", dk="channel", dv=d) for d in dims("ga4", "sessions", "channel")}
N["ai_sessions_h1"] = total("ga4", "sessions", range(1, 7), "channel", "AI Assistant")
N["engagement_jul"] = val("ga4", "engagement_rate", 7)
N["engagement_aug_nov_avg"] = sum(val("ga4", "engagement_rate", m) for m in (8, 9, 10, 11)) / 4
N["gsc_clicks"] = total("gsc", "clicks")
N["gsc_clicks_by_month"] = {MONTHS[m-1]: val("gsc", "clicks", m) for m in H2}
N["gsc_ctr_by_month"] = {MONTHS[m-1]: val("gsc", "ctr", m) for m in range(5, 13)}
N["gsc_ctr_may_jul"] = sum(val("gsc", "ctr", m) for m in (5, 6, 7)) / 3
N["gsc_ctr_sep_nov"] = sum(val("gsc", "ctr", m) for m in (9, 10, 11)) / 3
N["gsc_impressions_h2"] = total("gsc", "impressions")
N["gsc_impressions_h1"] = total("gsc", "impressions", range(1, 7))
N["kl_campaigns"] = total("klaviyo", "campaigns_sent")
N["kl_recipients"] = total("klaviyo", "recipients")
N["kl_opens"] = total("klaviyo", "opens")
N["kl_clicks"] = total("klaviyo", "clicks")
N["kl_click_rate"] = N["kl_clicks"] / N["kl_recipients"] if N["kl_recipients"] else 0
N["kl_open_rate"] = N["kl_opens"] / N["kl_recipients"] if N["kl_recipients"] else 0
r1 = total("klaviyo", "recipients", range(1, 7)); c1 = total("klaviyo", "clicks", range(1, 7))
N["kl_click_rate_h1"] = c1 / r1 if r1 else 0
posts = {k[3]: v["vals"] for k, v in P.items() if k[:3] == ("linkedin", "impressions", "post")}
h2_posts = {t: sum(x or 0 for m, x in v.items() if m in H2) for t, v in posts.items()}
h2_posts = {t: x for t, x in h2_posts.items() if x}
N["li_posts"] = len(h2_posts)
N["li_post_impressions"] = sum(h2_posts.values())
N["li_top_posts"] = sorted(h2_posts.items(), key=lambda kv: -kv[1])[:4]
N["li_followers_jun"] = val("linkedin", "followers", 6)
N["li_followers_sep"] = val("linkedin", "followers", 9)
N["hubspot"] = M["hubspot"]
N["wins"] = M["wins"]
N["as_of"] = AS_OF
(DATA / "numbers.json").write_text(json.dumps(N, indent=2, default=str))

# ---------- rendering helpers ----------
CSS = f"""
@import url('https://fonts.googleapis.com/css2?family=Manrope:wght@400;500;600;700;800&display=swap');
*{{box-sizing:border-box;margin:0;padding:0}}
body{{width:1920px;height:1080px;background:#f5f7fc;font-family:Manrope,'Source Sans Pro',Helvetica,Arial,sans-serif;color:{TEXT};padding:64px 96px 48px;display:flex;flex-direction:column}}
.eyebrow{{font-size:22px;font-weight:700;letter-spacing:.14em;text-transform:uppercase;color:{BLUE}}}
h1{{font-size:54px;font-weight:800;color:{NAVY};line-height:1.08;margin-top:12px;letter-spacing:-.01em}}
.sub{{font-size:25px;color:{MUTED};margin-top:12px;max-width:1500px;line-height:1.4}}
.body{{height:700px;display:flex;gap:36px;margin-top:36px;overflow:hidden}}
.card{{background:#fff;border:2px solid #dfe5f2;border-radius:20px;padding:28px 36px}}
.tint{{background:#eef3ff;border:2px solid #c9d8ff;border-radius:20px;padding:28px 36px}}
.warm{{background:#fff4ec;border:2px solid #f9cfb2;border-radius:20px;padding:28px 36px}}
.kpi .n{{font-size:76px;font-weight:800;color:{NAVY};line-height:1}}
.kpi .l{{font-size:24px;font-weight:600;margin-top:14px;color:{TEXT}}}
.kpi .d{{font-size:19px;color:{MUTED};margin-top:8px;line-height:1.35}}
.ct{{font-size:23px;font-weight:700;color:{NAVY};margin-bottom:14px}}
.foot{{font-size:17px;color:{MUTED};margin-top:auto;display:flex;justify-content:space-between;gap:40px}}
.badge{{display:inline-block;font-size:16px;font-weight:700;letter-spacing:.06em;text-transform:uppercase;color:{ORANGE};background:#fff4ec;border:1.5px solid #f9cfb2;border-radius:999px;padding:4px 14px;margin-left:12px;vertical-align:middle}}
ul.clean{{list-style:none}} ul.clean li{{font-size:23px;line-height:1.4;padding:11px 0;border-bottom:1.5px solid #e6ebf5}} ul.clean li:last-child{{border-bottom:none}}
.row{{display:flex;justify-content:space-between;align-items:baseline;font-size:23px;padding:10px 0;border-bottom:1.5px solid #e6ebf5}}
.row b{{color:{NAVY};font-size:26px}}
"""

def page(name, eyebrow, title, sub, body, foot_left=""):
    partial_note = f"Data through {AS_OF} (December partial)" if DEC_PARTIAL else f"Data through {AS_OF}"
    doc = f"""<!DOCTYPE html><html><head><meta charset="utf-8"><style>{CSS}</style></head><body>
<div class="eyebrow">{eyebrow}</div><h1>{title}</h1>{f'<div class="sub">{sub}</div>' if sub else ''}
<div class="body">{body}</div>
<div class="foot"><span>{foot_left}</span><span style="white-space:nowrap">{partial_note}</span></div>
</body></html>"""
    (OUT / f"{name}.html").write_text(doc)
    return name

def bars(values, labels, w, h, color=BLUE, partial_idx=(), fmtv=fmt, line=None, line_fmt=None, line_max=None):
    """Vertical bar chart SVG. values: list of numbers. partial bars drawn lighter with a dashed outline."""
    pad_l, pad_b, pad_t = 10, 56, 50
    n = len(values); vmax = max(values) * 1.15 or 1
    band = 0
    if line is not None:
        band = 110; vmax = max(values) * 1.12
    bw = (w - pad_l * 2) / n
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="Manrope,Helvetica,Arial">']
    base = h - pad_b
    out.append(f'<line x1="0" y1="{base}" x2="{w}" y2="{base}" stroke="#cfd6e4" stroke-width="2"/>')
    pts = []
    for i, v in enumerate(values):
        x = pad_l + i * bw + bw * 0.18; bwid = bw * 0.64
        bh = (base - pad_t - band) * (v / vmax); y = base - bh
        if i in partial_idx:
            out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bwid:.1f}" height="{bh:.1f}" rx="8" fill="{LIGHT}" fill-opacity=".55" stroke="{color}" stroke-width="2.5" stroke-dasharray="8 6"/>')
        else:
            out.append(f'<rect x="{x:.1f}" y="{y:.1f}" width="{bwid:.1f}" height="{bh:.1f}" rx="8" fill="{color}"/>')
        out.append(f'<text x="{x+bwid/2:.1f}" y="{y-14:.1f}" text-anchor="middle" font-size="26" font-weight="800" fill="{NAVY}">{fmtv(v)}</text>')
        lab = labels[i] + ("*" if i in partial_idx else "")
        out.append(f'<text x="{x+bwid/2:.1f}" y="{base+38}" text-anchor="middle" font-size="22" font-weight="600" fill="{MUTED}">{lab}</text>')
        if line is not None:
            lm = line_max or max(line) * 1.25
            lo = min(line) * 0.85
            pts.append((x + bwid / 2, pad_t + 20 + (band - 50) * (1 - (line[i] - lo) / (lm - lo))))
    if line is not None:
        out.append(f'<polyline points="{" ".join(f"{a:.1f},{b:.1f}" for a, b in pts)}" fill="none" stroke="{ORANGE}" stroke-width="4"/>')
        for (a, b), lv in zip(pts, line):
            out.append(f'<circle cx="{a:.1f}" cy="{b:.1f}" r="8" fill="#fff" stroke="{ORANGE}" stroke-width="4"/>')
            out.append(f'<text x="{a:.1f}" y="{b-18:.1f}" text-anchor="middle" font-size="20" font-weight="700" fill="{ORANGE}">{line_fmt(lv)}</text>')
    out.append("</svg>")
    return "".join(out)

def hbars(items, w, color=BLUE, row_h=58, fmtv=fmt, label_w=330):
    vmax = max(v for _, v in items) or 1
    h = row_h * len(items)
    out = [f'<svg width="{w}" height="{h}" viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" font-family="Manrope,Helvetica,Arial">']
    for i, (lab, v) in enumerate(items):
        y = i * row_h
        bw = (w - label_w - 110) * v / vmax
        c = color[i] if isinstance(color, list) else color
        out.append(f'<text x="0" y="{y+row_h/2+8}" font-size="22" font-weight="600" fill="{TEXT}">{html.escape(lab)}</text>')
        out.append(f'<rect x="{label_w}" y="{y+12}" width="{max(bw,4):.1f}" height="{row_h-24}" rx="7" fill="{c}"/>')
        out.append(f'<text x="{label_w+bw+14:.1f}" y="{y+row_h/2+9}" font-size="24" font-weight="800" fill="{NAVY}">{fmtv(v)}</text>')
    out.append("</svg>")
    return "".join(out)

# ---------- slides ----------
OUT.mkdir(exist_ok=True)
labels = [MONTHS[m-1] for m in H2]
pidx = [i for i, m in enumerate(H2) if is_partial("ga4", "sessions", m)]
names = []

# 1. At a glance
hs = M["hubspot"]
tufts = next((w for w in M["wins"] if w["confidence"] == "confirmed"), None)
kpis = [
    (fmt(N["sales_inquiries"]), "Sales inquiries from the website", f"Every submission classified; job applicants, vendors and spam removed from {fmt(N['form_submissions'])} form submissions"),
    (fmt(N["sessions"]), "Website visits", f"{pct(N['channels'].get('Organic Search',0)/N['sessions'])} arrived from organic search"),
    (fmt(N["gsc_clicks"]), "Clicks from Google search", f"Click-through rate up from {pct(N['gsc_ctr_may_jul'])} (May–Jul) to {pct(N['gsc_ctr_sep_nov'])} (Sep–Nov)"),
    (fmt(hs["contacts_total"]), "Contacts in HubSpot", f"{fmt(hs['contacts_created_since_jul1'])} added since July 1, including the AALAS 2026 list"),
    (pct(N["kl_click_rate"]), "Email click rate", f"{fmt(N['kl_campaigns'])} campaigns to {fmt(N['kl_recipients'])} recipients; first half of 2026 was {pct(N['kl_click_rate_h1'])}"),
    (f"${tufts['amount']:,.0f}" if tufts else "–", "Order traced to a web inquiry", "Tufts: Google search → Contact Us form → quote → 3 Innorack units"),
]
grid = "".join(f'<div class="{"warm" if i==5 else "card"} kpi" style="flex:1 1 30%"><div class="n">{n}</div><div class="l">{l}</div><div class="d">{d}</div></div>' for i, (n, l, d) in enumerate(kpis))
names.append(page("01-at-a-glance", "2026 year in review", "Marketing at a glance, July to December",
    "What the new website, HubSpot and email program produced in the six months since launch.",
    f'<div style="display:flex;flex-wrap:wrap;gap:32px;align-content:flex-start;width:100%">{grid}</div>',
    "Sources: HubSpot, Google Analytics 4, Google Search Console, Klaviyo, NetSuite"))

# 2. Sales inquiries
sm = [val("hubspot", "submissions_by_type", m, "inquiry_type", "sales_inquiry") for m in H2]
src_items = sorted(N["lead_sources"].items(), key=lambda kv: -kv[1])
type_names = {"sales_inquiry": "Sales inquiries", "job_application": "Job applications", "unclassified": "Not yet reviewed",
              "bot_spam": "Bot spam", "vendor_spam": "Vendor pitches", "service_request": "Service requests",
              "existing_customer": "Existing customer requests", "general_inquiry": "General questions"}
_t = dict(N["by_type"]); _other = sum(_t.pop(k, 0) for k in ("service_request", "existing_customer", "general_inquiry"))
type_items = sorted(((type_names.get(k, k), v) for k, v in _t.items() if v), key=lambda kv: -kv[1]) + [("Service, customer and general", _other)]
tcolors = [BLUE if l == "Sales inquiries" else "#c3cde0" for l, _ in type_items]
dec_note = f"*December covers Dec 1–{AS_OF[-2:]}; {fmt(N['unclassified_dec'])} December submissions are still waiting for review." if DEC_PARTIAL else ""
body = f"""
<div class="card" style="flex:1.2"><div class="ct">Sales inquiries by month</div>{bars(sm, labels, 860, 540, partial_idx=pidx)}
<div style="font-size:18px;color:{MUTED};margin-top:6px">{dec_note}</div></div>
<div style="flex:1;display:flex;flex-direction:column;gap:28px">
<div class="tint"><div class="ct">Where sales inquiries came from (HubSpot original source)</div>{hbars(src_items, 640, row_h=44, label_w=230)}</div>
<div class="card" style="flex:1"><div class="ct">{fmt(N['form_submissions'])} form submissions, sorted by type</div>{hbars(type_items, 640, color=tcolors, row_h=42, label_w=340)}</div>
</div>"""
names.append(page("02-sales-inquiries", "Leads", f"{fmt(N['sales_inquiries'])} sales inquiries since the new site launched",
    "Every website form submission is read and classified, so this count excludes job applicants, vendor pitches and spam.", body,
    "Source: HubSpot forms, inquiry-type classification in the marketing dashboard. 'Direct' includes visitors who declined cookies."))

# 3. Website & search
sv = [val("ga4", "sessions", m) for m in H2]
gc = [val("gsc", "clicks", m) for m in H2]
gctr = [val("gsc", "ctr", m) for m in H2]
ch = N["channels"]; tot = N["sessions"]
ch_items = [(k, v) for k, v in sorted(ch.items(), key=lambda kv: -kv[1]) if v >= 30 and k != 'Unassigned'][:5]
body = f"""
<div class="card" style="flex:1"><div class="ct">Website visits by month (GA4)</div>{bars(sv, labels, 740, 330, partial_idx=pidx)}
<div style="font-size:18px;color:{MUTED};margin-top:2px">July includes launch-week traffic to the new site.</div>
<div class="ct" style="margin-top:18px">Visits by channel, Jul–Dec</div>{hbars([(k, v) for k, v in ch_items][:5], 740, row_h=38, label_w=230)}</div>
<div style="flex:1;display:flex;flex-direction:column;gap:28px">
<div class="card"><div class="ct">Google search clicks (bars) and click-through rate (line)</div>{bars(gc, labels, 740, 330, color=NAVY, partial_idx=pidx, line=gctr, line_fmt=lambda x: f"{x*100:.1f}%")}</div>
<div style="display:flex;gap:28px;flex:1">
<div class="tint kpi" style="flex:1;padding:22px 30px"><div class="n" style="font-size:52px">{pct(N['engagement_aug_nov_avg'])}</div><div class="l">Engaged visits, Aug–Nov</div><div class="d">Up from {pct(N['engagement_jul'])} in launch month</div></div>
<div class="tint kpi" style="flex:1;padding:22px 30px"><div class="n" style="font-size:52px">{fmt(ch.get('AI Assistant',0))}</div><div class="l">Visits from AI assistants</div><div class="d">ChatGPT, Perplexity and similar; {fmt(N['ai_sessions_h1'])} in Jan–Jun</div></div>
</div></div>"""
names.append(page("03-website-search", "Website and search", "Search is the site's main source of visitors",
    f"{pct(ch.get('Organic Search',0)/tot)} of visits came from organic search, and more searchers now click through to Innovive when it appears.", body,
    "Sources: Google Analytics 4 (property innovive.com), Google Search Console. Visits = GA4 sessions."))

# 4. HubSpot database
lc = hs["lifecycle"]
sr_items = sorted(((k, v) for k, v in N["self_reported"].items() if v), key=lambda kv: -kv[1])
body = f"""
<div style="flex:1;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;gap:28px">
<div class="card kpi" style="flex:1"><div class="n">{fmt(hs['contacts_total'])}</div><div class="l">Contacts in HubSpot</div><div class="d">{fmt(hs['contacts_created_since_jul1'])} added since July 1</div></div>
<div class="card kpi" style="flex:1"><div class="n">{fmt(lc.get('Sales qualified lead',0))}</div><div class="l">Sales-qualified leads</div><div class="d">Contacts marked ready for sales follow-up</div></div>
</div>
<div class="card" style="flex:1"><div class="ct">Contacts by lifecycle stage</div>{hbars(list(lc.items()), 780, row_h=60, label_w=330)}</div>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:28px">
<div class="tint" style="flex:1"><div class="ct">"How did you hear about us?" answers, Aug–Dec</div>{hbars(sr_items, 700, row_h=44, label_w=330)}</div>
<div class="card"><div class="ct">What's now connected</div><ul class="clean">
<li><b>AALAS 2026:</b> {fmt(hs['aalas_import']['new'])} attendees added, {fmt(hs['aalas_import']['updated'])} updated, tagged by event</li>
<li><b>NetSuite:</b> sales orders now sync into HubSpot company records</li>
<li><b>Forms:</b> every inquiry path on the new site feeds HubSpot</li></ul></div>
</div>"""
names.append(page("04-hubspot", "CRM", "HubSpot now holds the full lead record",
    "Website inquiries, event lists and NetSuite orders sit in one place, so marketing can be tied to sales.", body,
    f"Source: HubSpot portal, read {hs.get('read', AS_OF)}. Self-reported source answers are available from August."))

# 5. Email & LinkedIn
kc = [val("klaviyo", "clicks", m) for m in H2]
top = "".join(f'<div class="row"><span style="max-width:600px">{html.escape(t.split(" · ",1)[1].rstrip())}…</span><b>{fmt(v)}</b></div>' for t, v in N["li_top_posts"])
body = f"""<style>.kpi .n{{font-size:56px}} .kpi .l{{font-size:22px}}</style>
<div style="flex:1;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;gap:28px">
<div class="card kpi" style="flex:1"><div class="n">{fmt(N['kl_campaigns'])}</div><div class="l">Campaigns</div><div class="d">{fmt(N['kl_recipients'])} emails delivered</div></div>
<div class="card kpi" style="flex:1"><div class="n">{pct(N['kl_open_rate'])}</div><div class="l">Open rate</div><div class="d">{fmt(N['kl_opens'])} opens</div></div>
<div class="warm kpi" style="flex:1"><div class="n">{pct(N['kl_click_rate'])}</div><div class="l">Click rate</div><div class="d">{fmt(N['kl_clicks'])} clicks; {pct(N['kl_click_rate_h1'])} in Jan–Jun</div></div>
</div>
<div class="card" style="flex:1"><div class="ct">Email clicks by month (Klaviyo)</div>{bars(kc, labels, 800, 300, partial_idx=pidx)}
<div style="font-size:18px;color:{MUTED}">No campaigns were sent in August or September.</div></div>
</div>
<div style="flex:1;display:flex;flex-direction:column;gap:28px">
<div style="display:flex;gap:28px">
<div class="tint kpi" style="flex:1"><div class="n">{fmt(N['li_post_impressions'])}</div><div class="l">LinkedIn post impressions</div><div class="d">{fmt(N['li_posts'])} company posts, Jul–Nov</div></div>
<div class="tint kpi" style="flex:1"><div class="n">+{fmt(N['li_followers_sep']-N['li_followers_jun'])}</div><div class="l">LinkedIn followers</div><div class="d">{fmt(N['li_followers_jun'])} → {fmt(N['li_followers_sep'])}, July–September</div></div>
</div>
<div class="card" style="flex:1"><div class="ct">Top LinkedIn posts by impressions</div>{top}</div>
</div>"""
names.append(page("05-email-social", "Email and social", "Email clicks are up and AALAS drove LinkedIn reach",
    f"Campaigns since July earned {pct(N['kl_click_rate'])} clicks per email delivered, against {pct(N['kl_click_rate_h1'])} in the first half.", body,
    "Sources: Klaviyo; LinkedIn page analytics via Metricool. LinkedIn follower data after September is not available from the connector."))

# 6. Wins
t = tufts
other = [w for w in M["wins"] if w is not t]
deliv = "".join(f"<li>{html.escape(d)}</li>" for d in M["delivered"][:7])
body = f"""
<div class="warm" style="flex:1.1;display:flex;flex-direction:column">
<div class="ct" style="color:{ORANGE};text-transform:uppercase;letter-spacing:.1em;font-size:20px">Marketing-sourced order</div>
<div style="font-size:88px;font-weight:800;color:{NAVY};line-height:1">${t['amount']:,.0f}</div>
<div style="font-size:30px;font-weight:700;margin-top:14px;color:{NAVY}">{html.escape(t['title'])}</div>
<div style="display:flex;flex-direction:column;gap:0;margin-top:30px">
<div class="row"><span>Oct 16</span><span>Found innovive.com through Google search</span></div>
<div class="row"><span>Oct 16</span><span>Contact Us form: quote request for 3 Innorack 3.5 units</span></div>
<div class="row"><span>Oct 16</span><span>Quote Q21947 issued</span></div>
<div class="row" style="border-bottom:none"><span>Order</span><span>SO119052, 3 racks / 54 cages</span></div>
</div>
<div style="font-size:19px;color:{MUTED};margin-top:auto;line-height:1.4">Matched on product, quantity and date between the HubSpot inquiry and the NetSuite order.</div>
</div>
<div class="card" style="flex:1"><div class="ct">Foundations built in 2026</div><ul class="clean">{deliv}</ul></div>"""
names.append(page("06-wins", "Results", "A website inquiry became a $52K order",
    "The first sale traced end to end, from a Google search to a NetSuite order.", body,
    "Sources: HubSpot contact record, NetSuite SO119052 and Q21947."))

# ---------- screenshots ----------
if "--html-only" not in sys.argv:
    for n in names:
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                        "--window-size=1920,1080", "--virtual-time-budget=4000",
                        f"--screenshot={OUT / (n + '.png')}", (OUT / f"{n}.html").as_uri()],
                       check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        print("wrote", OUT / f"{n}.png")
