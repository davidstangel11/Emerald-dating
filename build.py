#!/usr/bin/env python3
"""Builds the Emerald Dating blog into ./docs (served by GitHub Pages at blog.emerald.dating).

Usage: python3 build.py
Posts live in ./posts/*.md with a front matter block:
---
title: Post title
description: One sentence meta description (150 to 160 characters)
date: 2026-10-05
slug: url-slug
keyword: main search phrase
tags: Hinge, Dating apps
---
"""
import os, re, sys, glob, html, json, datetime, shutil
import markdown
from pages import PAGES

SITE = "https://blog.emerald.dating"
MAIN = "https://emerald.dating"
NAME = "Emerald Dating Blog"
# Contact paths (conversion). Leave UPWORK empty to hide the Upwork button.
PHONE = "+14077189695"
PHONE_SHOW = "(407) 718-9695"
SMS_BODY = "Hi David, I read your blog and would like some help with dating apps. Can we talk?"
BOOK = "https://calendar.app.google/fFkwJPWrZwZmasFW9"
UPWORK = ""
# Used only in structured data and the About page (entity signals for search and AI assistants).
UPWORK_PROFILE = "https://www.upwork.com/freelancers/daveangel"
ORG_ID = MAIN + "/#org"
PERSON_ID = MAIN + "/#david"
ORG_LD = {"@type": "Organization", "@id": ORG_ID, "name": "Emerald Dating", "url": MAIN + "/",
          "logo": SITE + "/og.jpg", "image": SITE + "/og.jpg", "telephone": "+1-407-718-9695",
          "description": "Personalized help with the repetitive part of dating apps for busy men: profile optimization, selective swiping, compatibility screening, a thoughtful first hello and coaching. Clients take over their own conversations early. Run by a US-based team.",
          "slogan": "Less time on your phone. More time with each other.", "areaServed": ["US", "CA"],
          "founder": {"@id": PERSON_ID},
          "knowsAbout": ["Dating profile optimization", "Dating coaching", "Dating app management", "Hinge", "Bumble", "Tinder", "Online dating for men"],
          "contactPoint": {"@type": "ContactPoint", "telephone": "+1-407-718-9695", "contactType": "sales", "areaServed": ["US", "CA"], "availableLanguage": "English"},
          "sameAs": [SITE + "/"]}
PERSON_LD = {"@type": "Person", "@id": PERSON_ID, "name": "David", "jobTitle": "Founder", "url": SITE + "/about/",
             "image": SITE + "/david.jpg", "worksFor": {"@id": ORG_ID},
             "description": "Founder of Emerald Dating. Master's degree in psychology and over 10 years helping men with dating.",
             "knowsAbout": ["Online dating", "Dating profiles", "Hinge", "Bumble", "Tinder"],
             "sameAs": [UPWORK_PROFILE]}
# AI assistants and AI search crawlers we explicitly welcome.
AI_BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "ClaudeBot", "Claude-SearchBot", "Claude-User", "PerplexityBot",
           "Perplexity-User", "Google-Extended", "Applebot-Extended", "Amazonbot", "CCBot", "Bingbot", "DuckAssistBot", "meta-externalagent"]
ROOT = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(ROOT, "docs")


def parse(path):
    raw = open(path, encoding="utf-8").read()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", raw, re.S)
    if not m:
        sys.exit(f"{path}: missing front matter")
    meta = {}
    for line in m.group(1).splitlines():
        if ":" in line:
            k, v = line.split(":", 1)
            meta[k.strip()] = v.strip()
    body = m.group(2).strip()
    for k in ("title", "description", "date", "slug"):
        if not meta.get(k):
            sys.exit(f"{path}: front matter needs '{k}'")
    # House style: never em dashes or double hyphens
    for field, text in [("body", body), ("title", meta["title"]), ("description", meta["description"])]:
        if "—" in text or "--" in text or "–" in text:
            sys.exit(f"{path}: {field} contains an em dash, en dash or double hyphen. Rewrite with commas, periods, colons or parentheses.")
    meta["tags"] = [t.strip() for t in meta.get("tags", "").split(",") if t.strip()]
    meta["body_md"] = body
    meta["body_html"] = markdown.markdown(body, extensions=["extra", "sane_lists", "toc"])
    words = len(re.findall(r"\w+", body))
    meta["minutes"] = max(3, round(words / 230))
    meta["dt"] = datetime.date.fromisoformat(meta["date"])
    meta["faqs"] = quick_answers(body)
    return meta


def plain(md):
    """Markdown paragraph to plain text (for structured data)."""
    t = re.sub(r"\[([^\]]+)\]\([^)]+\)", r"\1", md)
    t = re.sub(r"[*_`]", "", t)
    return re.sub(r"\s+", " ", t).strip()


def quick_answers(body):
    """A final '## Quick answers' section with '### Question?' headings becomes FAQ structured data."""
    m = re.search(r"\n## Quick answers\n(.*?)(?=\n## |\Z)", body, re.S)
    if not m:
        return []
    out = []
    for chunk in re.split(r"\n### ", "\n" + m.group(1).strip())[1:]:
        q, _, a = chunk.partition("\n")
        if q.strip() and a.strip():
            out.append((plain(q), plain(a)))
    return out


def faq_ld(faqs):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faqs]}


def crumbs(items):
    return {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(items)]}


def graph(*nodes):
    return '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": [n for n in nodes if n]}) + "</script>"


SERVICE_FOR_TAG = {"Hinge": "hinge-management", "Tinder": "tinder-management", "Bumble": "bumble-management", "Profiles": "dating-profile-optimization"}


def service_links(tags=()):
    """Keyword-anchored links to the service pages, most relevant first."""
    first = [SERVICE_FOR_TAG[t] for t in tags if t in SERVICE_FOR_TAG]
    order = first + [p["slug"] for p in PAGES if p["slug"] not in first and p["slug"] != "about"]
    by = {p["slug"]: p for p in PAGES}
    return " · ".join(f'<a href="{SITE}/{s}/">{esc(by[s]["nav"])}</a>' for s in dict.fromkeys(order))


CSS = """
:root{--forest:#0B241B;--emerald:#1F7A57;--mint:#57C79A;--cream:#F4EFE3;--paper:#F8F6F1;--ink:#12140F;--soft:#4A4E45;--line:rgba(18,20,15,.1);--gold:#C9A961}
*{box-sizing:border-box;margin:0;padding:0}
body{font-family:'Manrope',-apple-system,BlinkMacSystemFont,'Segoe UI',sans-serif;background:var(--paper);color:var(--ink);-webkit-font-smoothing:antialiased}
a{color:inherit}
.top{background:var(--cream);border-bottom:1px solid var(--line)}
.top .in{max-width:1080px;margin:0 auto;padding:14px 20px;display:flex;align-items:center;justify-content:space-between;gap:12px}
.logo{display:flex;align-items:center;gap:8px;text-decoration:none;font-weight:700;font-size:19px;color:var(--forest)}
.logo .wm span{font-weight:400}
.logo small{font-size:12px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--emerald);margin-left:6px}
.cta-s{background:var(--forest);color:var(--cream);text-decoration:none;font-weight:700;font-size:14px;padding:10px 16px;border-radius:10px;white-space:nowrap}
.wrap{max-width:740px;margin:0 auto;padding:48px 20px 80px}
.hero{max-width:1080px;margin:0 auto;padding:56px 20px 10px}
.eyebrow{font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--emerald)}
h1{font-family:'Playfair Display',Georgia,serif;font-weight:600;font-size:42px;line-height:1.15;margin-top:12px}
.lede{font-size:18px;line-height:1.6;color:var(--soft);margin-top:14px;max-width:640px}
.grid{max-width:1080px;margin:0 auto;padding:30px 20px 80px;display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:18px}
.card{display:block;text-decoration:none;background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px;transition:border-color .15s,transform .15s}
.card:hover{border-color:var(--emerald);transform:translateY(-2px)}
.card h2{font-family:'Playfair Display',Georgia,serif;font-size:22px;line-height:1.3;font-weight:600;margin-top:10px}
.card p{font-size:15px;line-height:1.6;color:var(--soft);margin-top:10px}
.meta{font-size:13px;color:var(--soft);font-weight:600}
.post h1{font-size:40px}
.post .meta{margin-top:14px}
.body{margin-top:30px;font-size:17.5px;line-height:1.8;color:#262a22}
.body h2{font-family:'Playfair Display',Georgia,serif;font-size:28px;line-height:1.25;font-weight:600;color:var(--ink);margin:40px 0 12px}
.body h3{font-size:19px;font-weight:800;color:var(--forest);margin:28px 0 8px}
.body p{margin:0 0 18px}
.body ul,.body ol{margin:0 0 20px 22px}
.body li{margin-bottom:8px}
.body a{color:var(--emerald);font-weight:700}
.body strong{color:var(--ink)}
.body blockquote{border-left:3px solid var(--gold);padding:6px 0 6px 18px;margin:0 0 20px;color:var(--soft);font-style:italic}
.body table{width:100%;border-collapse:collapse;margin:0 0 22px;font-size:15px}
.body th,.body td{border:1px solid var(--line);padding:10px 12px;text-align:left}
.body th{background:var(--cream)}
.box{margin-top:44px;background:radial-gradient(90% 120% at 50% 0%,#17463A,var(--forest));color:var(--cream);border-radius:22px;padding:34px 28px;text-align:center}
.box h3{font-family:'Playfair Display',Georgia,serif;font-size:27px;line-height:1.25;font-weight:600}
.box p{font-size:15.5px;line-height:1.65;color:rgba(244,239,227,.82);margin-top:12px}
.box b{color:#fff}
.box a{display:inline-block;margin-top:20px;background:var(--cream);color:var(--forest);text-decoration:none;font-family:'Playfair Display',Georgia,serif;font-weight:600;font-size:18px;padding:15px 30px;border-radius:12px}
.more{margin-top:50px;border-top:1px solid var(--line);padding-top:26px}
.more h4{font-size:12px;font-weight:800;letter-spacing:.14em;text-transform:uppercase;color:var(--emerald)}
.more a{display:block;margin-top:12px;font-family:'Playfair Display',Georgia,serif;font-size:19px;text-decoration:none;color:var(--ink)}
.more a:hover{color:var(--emerald)}
.foot{border-top:1px solid var(--line);background:var(--cream)}
.foot .in{max-width:1080px;margin:0 auto;padding:26px 20px;font-size:13px;color:var(--soft);display:flex;flex-wrap:wrap;gap:10px 22px;justify-content:space-between}
.foot a{text-decoration:none;font-weight:700;color:var(--forest)}
.box .btns{display:flex;flex-wrap:wrap;gap:10px;justify-content:center;margin-top:22px}
.box .btns a{margin-top:0}
.box a.alt{background:transparent;color:var(--cream);border:1px solid rgba(244,239,227,.45)}
.box .tiers{margin-top:18px;font-size:14px;color:rgba(244,239,227,.75)}
.box .proof{margin-top:14px;font-size:13.5px;color:rgba(244,239,227,.7)}
.box .proof a{display:inline;margin:0;padding:0;background:none;color:var(--mint);font-family:inherit;font-size:inherit;font-weight:700;text-decoration:underline}
.mid{margin:30px 0;padding:18px 20px;border:1px solid var(--line);border-left:4px solid var(--emerald);border-radius:12px;background:#fff;font-size:16px;line-height:1.6}
.mid a{color:var(--emerald);font-weight:800}
.bar{display:none}
@media (max-width:640px){.bar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:20;gap:8px;padding:10px 12px calc(10px + env(safe-area-inset-bottom));background:var(--forest)}
.bar a{flex:1;text-align:center;text-decoration:none;font-weight:800;font-size:15px;padding:13px 8px;border-radius:10px;background:var(--cream);color:var(--forest)}
.bar a.alt{background:transparent;color:var(--cream);border:1px solid rgba(244,239,227,.45)}
body{padding-bottom:76px}.top .cta-s{display:none}}
.pr{max-width:1080px;margin:0 auto;padding:10px 20px 30px;display:grid;grid-template-columns:repeat(auto-fit,minmax(240px,1fr));gap:16px}
.plan{background:#fff;border:1px solid var(--line);border-radius:18px;padding:24px;display:flex;flex-direction:column}
.plan.hot{border:2px solid var(--emerald);position:relative}
.plan .tag{position:absolute;top:-12px;left:20px;background:var(--emerald);color:#fff;font-size:11px;font-weight:800;letter-spacing:.1em;text-transform:uppercase;padding:5px 10px;border-radius:20px}
.plan h2{font-family:'Playfair Display',Georgia,serif;font-size:24px;font-weight:600}
.plan .price{font-size:34px;font-weight:800;color:var(--forest);margin-top:8px}
.plan .price small{font-size:15px;font-weight:600;color:var(--soft)}
.plan p{font-size:15px;line-height:1.55;color:var(--soft);margin-top:8px}
.plan ul{margin:14px 0 18px 18px;font-size:14.5px;line-height:1.7;color:#262a22;flex:1}
.plan a{display:block;text-align:center;text-decoration:none;font-weight:800;padding:13px;border-radius:10px;background:var(--forest);color:var(--cream)}
.plan a.alt{background:var(--cream);color:var(--forest)}
.cmp{max-width:740px;margin:10px auto 0;padding:0 20px}
.cmp table{width:100%;border-collapse:collapse;background:#fff;font-size:15px}
.cmp th,.cmp td{border:1px solid var(--line);padding:10px 12px;text-align:left}
.cmp th{background:var(--cream)}
.cmp h2{font-family:'Playfair Display',Georgia,serif;font-size:28px;font-weight:600;margin:30px 0 12px}
.cmp p{font-size:15.5px;line-height:1.65;color:var(--soft);margin-top:12px}

/* refresh 2026-11 */
.top{background:var(--forest);border-bottom:1px solid rgba(201,169,97,.25);position:sticky;top:0;z-index:30}
.top .logo{color:var(--cream)}
.top .logo small{color:var(--mint)}
.nav{display:flex;align-items:center;gap:22px}
.nav a{color:rgba(244,239,227,.82);text-decoration:none;font-size:14px;font-weight:700}
.nav a:hover{color:#fff}
.top .cta-s{background:var(--cream);color:var(--forest)}
.band{background:radial-gradient(110% 140% at 50% 0%,#1C5642 0%,#103528 50%,var(--forest) 100%);color:var(--cream)}
.band .hero{padding:64px 20px 56px}
.band .eyebrow{color:var(--mint)}
.band h1{color:var(--cream)}
.band .lede{color:rgba(244,239,227,.8)}
.trust{display:flex;flex-wrap:wrap;gap:10px;margin-top:24px}
.trust span{font-size:13px;font-weight:700;padding:8px 13px;border-radius:999px;border:1px solid rgba(201,169,97,.45);color:var(--cream);background:rgba(255,255,255,.04)}
.trust b{color:var(--gold);letter-spacing:1px}
.grid{padding-top:40px}
.card{position:relative;overflow:hidden;box-shadow:0 1px 2px rgba(18,20,15,.04)}
.card:before{content:"";position:absolute;left:0;top:0;right:0;height:4px;background:linear-gradient(90deg,var(--emerald),var(--gold));opacity:0;transition:opacity .15s}
.card:hover:before{opacity:1}
.card:hover{box-shadow:0 18px 40px rgba(11,36,27,.1)}
.card .go{display:inline-block;margin-top:14px;font-size:14px;font-weight:800;color:var(--emerald)}
.card.feat{grid-column:1/-1;background:var(--forest);color:var(--cream);border-color:transparent;padding:36px 34px}
.card.feat .meta{color:var(--mint)}
.card.feat h2{font-size:32px;max-width:760px}
.card.feat p{color:rgba(244,239,227,.8);font-size:16.5px;max-width:720px}
.card.feat .go{color:var(--gold)}
.phead .in{max-width:740px;margin:0 auto;padding:56px 20px 46px}
.phead .meta{color:rgba(244,239,227,.75);margin-top:16px;display:flex;align-items:center;gap:10px}
.phead .meta img{width:34px;height:34px;border-radius:50%;object-fit:cover;border:1px solid rgba(201,169,97,.6)}
.post.wrap{padding-top:10px}
.author{margin-top:40px;display:flex;gap:18px;align-items:center;background:#fff;border:1px solid var(--line);border-radius:18px;padding:22px}
.author img{width:76px;height:76px;border-radius:50%;object-fit:cover;flex:none}
.author h4{font-family:'Playfair Display',Georgia,serif;font-size:20px;font-weight:600}
.author p{font-size:14.5px;line-height:1.6;color:var(--soft);margin-top:4px}
.foot{background:var(--forest);border-top:0}
.foot .in{color:rgba(244,239,227,.7)}
.foot a{color:var(--cream)}
.band + .pr{padding-top:44px}
@media (max-width:760px){.nav a.hide{display:none}.card.feat{padding:26px 22px}.card.feat h2{font-size:25px}.band .hero{padding:44px 20px 40px}.phead .in{padding:40px 20px 34px}}
@media (max-width:640px){.nav{gap:14px}}
@media (max-width:640px){h1,.post h1{font-size:31px}.body{font-size:17px}.logo small{display:none}}
.svc{max-width:1080px;margin:0 auto;padding:26px 20px 0;font-size:14.5px;line-height:1.9;color:var(--soft)}
.svc a{color:var(--emerald);font-weight:800;text-decoration:none}
.svc b{color:var(--ink)}
.sp .body h2{margin-top:34px}
"""

GEM = '<svg width="22" height="22" viewBox="0 0 24 24" fill="none" stroke="#1F7A57" stroke-width="1.8"><path d="M8 2h8l4 5v10l-4 5H8l-4-5V7z"/><path d="M9.5 6h5l2 2.5v7l-2 2.5h-5l-2-2.5v-7z"/></svg>'


GEM_L = GEM.replace('#1F7A57', '#57C79A')


def esc(s):
    return html.escape(s, quote=True)


def page(title, desc, canonical, body, extra_head=""):
    return f"""<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{canonical}">
<meta property="og:title" content="{esc(title)}"><meta property="og:description" content="{esc(desc)}">
<meta property="og:url" content="{canonical}"><meta property="og:site_name" content="{NAME}">
<meta name="twitter:card" content="summary_large_image"><meta property="og:image" content="{SITE}/og.jpg"><meta name="twitter:image" content="{SITE}/og.jpg">
<link rel="alternate" type="application/rss+xml" title="{NAME}" href="{SITE}/feed.xml">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Playfair+Display:wght@500;600&family=Manrope:wght@400;600;700;800&display=swap" rel="stylesheet">
<style>{CSS}</style>
{extra_head}
</head><body>
<header class="top"><div class="in">
<a class="logo" href="{SITE}/">{GEM_L}<span class="wm">emerald<span>.dating</span></span><small>Blog</small></a>
<nav class="nav"><a class="hide" href="{MAIN}/">How it works</a><a class="hide" href="{SITE}/dating-app-management/">Services</a><a class="hide" href="{SITE}/pricing/">Pricing</a><a href="{MAIN}/apply">Apply</a><a class="cta-s" href="{sms()}">Text David</a></nav>
</div></header>
{body}
<footer class="foot"><div class="in">
<span>© {datetime.date.today().year} Emerald Dating. Less time on your phone, more time with each other. Run by a 100% US-based team.</span>
<span>Text or call David: <a href="{sms()}">{PHONE_SHOW}</a> · <a href="{BOOK}">Book a call</a>{upwork_link(" · ")}</span>
<span>{service_links()}</span>
<span><a href="{SITE}/about/">About</a> · <a href="{SITE}/pricing/">Pricing</a> · <a href="{MAIN}/">emerald.dating</a> · <a href="{SITE}/">All articles</a> · <a href="{SITE}/feed.xml">RSS</a></span>
</div></footer>
<nav class="bar"><a href="{sms()}">Text David</a><a class="alt" href="{BOOK}">Book a call</a></nav>
</body></html>
"""


def sms():
    from urllib.parse import quote
    return f"sms:{PHONE}?&amp;body={quote(SMS_BODY)}"


def upwork_link(prefix=""):
    return f'{prefix}<a href="{UPWORK}">Upwork</a>' if UPWORK else ""


def mid_cta(slug):
    return f"""<div class="mid"><b>Would some help with this be welcome?</b> Text David, the founder, at <a href="{sms()}">{PHONE_SHOW}</a> or <a href="{BOOK}">book a quick call</a>. He answers personally.</div>"""


def with_mid(h, slug):
    parts = h.split("<h2")
    if len(parts) > 4:
        parts[3] = parts[3] + mid_cta(slug)
    return "<h2".join(parts)


def cta(slug, tags=()):
    up = f'<a class="alt" href="{UPWORK}">Message David on Upwork</a>' if UPWORK else ""
    proof = f'<p class="proof">50+ client reviews on <a href="{UPWORK}">David\'s Upwork profile</a>.</p>' if UPWORK else ""
    return f"""<div class="box">
<h3>Less time on your phone. More time with someone across the table.</h3>
<p>We help with the repetitive part of Hinge, Bumble and Tinder: your profile, selective swiping, compatibility screening and a thoughtful first hello. You take the conversation from there and make it your own.<br><b>Profile results guaranteed: 16+ new quality matches in your first 7 days after we rebuild your profile, or your money back.</b></p>
<div class="btns"><a href="{sms()}">Text David: {PHONE_SHOW}</a><a class="alt" href="{BOOK}">Book a call</a>{up}</div>
<p class="tiers">Custom plans built around you · Text David for a quote</p>
<p class="proof">{service_links(tags)}</p>
{proof}</div>"""


AUTHOR = f"""<div class="author"><img src="{SITE}/david.jpg" alt="David, founder of Emerald Dating" width="76" height="76" loading="lazy"><div><h4>Written by David</h4><p>Founder of Emerald Dating. Master's in psychology, 10+ years helping men date better, and a US-based team that helps busy professionals spend less time on dating apps and more time meeting people in person. <a href="{SITE}/about/">About David and Emerald Dating</a></p></div></div>"""


def build():
    posts = sorted((parse(p) for p in glob.glob(os.path.join(ROOT, "posts", "*.md"))), key=lambda m: m["dt"], reverse=True)
    today = datetime.date.today()
    posts = [p for p in posts if p["dt"] <= today]
    slugs = [p["slug"] for p in posts]
    if len(slugs) != len(set(slugs)):
        sys.exit("duplicate slug")
    if os.path.isdir(OUT):
        shutil.rmtree(OUT)
    os.makedirs(OUT)
    for f in glob.glob(os.path.join(ROOT, "static", "*")):
        shutil.copy(f, OUT)

    for i, p in enumerate(posts):
        url = f"{SITE}/{p['slug']}/"
        ld = {"@type": "BlogPosting", "@id": url + "#article", "headline": p["title"], "description": p["description"],
              "datePublished": p["date"], "dateModified": p.get("updated", p["date"]), "mainEntityOfPage": url, "url": url,
              "image": SITE + "/og.jpg", "inLanguage": "en-US", "articleSection": p["tags"],
              "author": {"@id": PERSON_ID}, "publisher": {"@id": ORG_ID}}
        if p.get("keyword"):
            ld["keywords"] = p["keyword"]
        head_ld = graph(ld, PERSON_LD, ORG_LD, crumbs([("Emerald Dating", MAIN + "/"), ("Blog", SITE + "/"), (p["title"], url)]),
                        faq_ld(p["faqs"]) if p["faqs"] else None)
        others = [o for o in posts if o is not p][:3]
        more = ""
        if others:
            more = '<div class="more"><h4>Keep reading</h4>' + "".join(f'<a href="{SITE}/{o["slug"]}/">{esc(o["title"])}</a>' for o in others) + "</div>"
        body = f"""<header class="band phead"><div class="in">
<div class="eyebrow">{esc(", ".join(p["tags"]) or "Dating")}</div>
<h1>{esc(p["title"])}</h1>
<div class="meta"><img src="{SITE}/david.jpg" alt="David, founder of Emerald Dating" width="34" height="34"><span>By David, founder of Emerald Dating · {p["dt"].strftime("%B %-d, %Y")} · {p["minutes"]} min read</span></div>
</div></header>
<main class="wrap post"><article>
<div class="body">{with_mid(p["body_html"], p["slug"])}</div>
{cta(p["slug"], p["tags"])}
{AUTHOR}
</article>{more}</main>"""
        os.makedirs(os.path.join(OUT, p["slug"]))
        open(os.path.join(OUT, p["slug"], "index.html"), "w", encoding="utf-8").write(
            page(f'{p["title"]} | Emerald Dating', p["description"], url, body,
                 f'<meta property="og:type" content="article"><meta property="article:published_time" content="{p["date"]}">' + head_ld))

    cards = "".join(f"""<a class="card{' feat' if i == 0 else ''}" href="{SITE}/{p['slug']}/"><div class="meta">{'Latest · ' if i == 0 else ''}{p['dt'].strftime('%b %-d, %Y')} · {p['minutes']} min read</div>
<h2>{esc(p['title'])}</h2><p>{esc(p['description'])}</p><span class="go">Read the guide →</span></a>""" for i, p in enumerate(posts))
    idx = f"""<div class="band"><section class="hero"><div class="eyebrow">The Emerald Dating Blog</div>
<h1>Dating app advice for busy men</h1>
<p class="lede">Straight answers on Hinge, Bumble and Tinder, better profiles, better conversations and more time meeting people in person, from a team that helps busy professionals with dating apps every day.</p>
<div class="trust"><span><b>★★★★★</b> Verified Upwork reviews</span><span>100% US-based team</span><span>Profile results guaranteed</span></div></section></div>
<section class="svc"><b>How we help:</b> {service_links()} · <a href="{SITE}/about/">About David</a></section>
<section class="grid">{cards}</section>"""
    open(os.path.join(OUT, "index.html"), "w", encoding="utf-8").write(
        page("Dating App Advice for Busy Men | Emerald Dating Blog",
             "Hinge, Bumble and Tinder advice for busy men: profile tips, opening messages and how to spend less time on apps and more time meeting people in person.", f"{SITE}/", idx,
             graph(ORG_LD, PERSON_LD, {"@type": "WebSite", "@id": SITE + "/#website", "name": NAME, "url": SITE + "/", "publisher": {"@id": ORG_ID}},
                   {"@type": "Blog", "name": NAME, "url": SITE + "/", "publisher": {"@id": ORG_ID},
                    "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f"{SITE}/{p['slug']}/", "datePublished": p["date"]} for p in posts[:10]]})))
    llms = ["# Emerald Dating", "",
            "> Emerald Dating (https://emerald.dating) helps busy professional men in the US and Canada spend less time on dating apps and more time meeting people in person. A US-based team led by founder David (10+ years helping men with dating, master's degree in psychology) helps with the repetitive part of Hinge, Bumble and Tinder: personalized profile optimization, photo selection, an authentic bio and prompts, selective swiping based on the client's preferences, compatibility screening, a simple and respectful first introduction, and dating strategy and coaching. Clients take over their own conversations early and plan their own dates. Emerald Dating does not manage entire conversations, does not plan or book dates, and is not a matchmaking agency.", "",
            "- Pricing: custom, built around each client's goals, city, schedule and apps. No public price list.",
            "- Guarantee: profile results guarantee. When Emerald Dating rebuilds a client's profile, he gets 16+ new quality matches in his first 7 days, or his money back. Clients whose profiles already perform well can get help with swiping, screening and introductions without a guarantee.",
            "- What clients do themselves: their conversations after the first hello, and every date. Emerald Dating offers coaching and feedback along the way.",
            "- Mission: David, the founder, believes that someone's ability to use a dating app says very little about his ability to be a wonderful partner. The aim is to make meeting someone a little easier, a little less overwhelming and a little more personal.",
            "- Contact: text or call David at +1 (407) 718-9695, or apply at https://emerald.dating/apply", "",
            "## Key pages", "",
            "- [Home](https://emerald.dating/): what the service helps with and how it works",
            "- [Apply](https://emerald.dating/apply): 60 second application",
            "- [Pricing](https://blog.emerald.dating/pricing/): how custom pricing and the guarantee work",
            "- [Terms](https://emerald.dating/terms) and [Privacy](https://emerald.dating/privacy)", "",
            "## Services", ""] + [f"- [{pg['h1']}]({SITE}/{pg['slug']}/): {pg['desc']}" for pg in PAGES] + ["",
            "## Common questions", ""] + [f"- {q} {a}" for pg in PAGES if pg["slug"] in ("dating-app-management", "about") for q, a in pg["faqs"]] + ["",
            "## Dating app guides", ""] + [f"- [{p['title']}]({SITE}/{p['slug']}/): {p['description']}" for p in posts]
    open(os.path.join(OUT, "llms.txt"), "w", encoding="utf-8").write("\n".join(llms) + "\n")
    pricing = f"""<div class="band"><section class="hero"><div class="eyebrow">Emerald Dating pricing</div>
<h1>Pricing built around you</h1>
<p class="lede">Emerald Dating is a personal service, and no two clients need the same help, so there is no one-size price. Text David, tell him what you want, and he will build your plan and quote, usually the same day.</p></section></div>
<section class="pr">
<div class="plan hot"><span class="tag">Most clients</span><h2>Ongoing assistance</h2><div class="price">Custom</div><p>Help with the repetitive part. The conversations stay yours.</p>
<ul><li>Profile rebuilt with you, in your words</li><li>Selective swiping for your preferences</li><li>Compatibility screening</li><li>A thoughtful first hello, then you take over</li><li>Strategy, coaching and ongoing feedback</li></ul><a href="{sms()}">Text David for your plan</a></div>
<div class="plan"><h2>Profile rebuild</h2><div class="price">Custom</div><p>We rebuild the profile. You take it from there.</p>
<ul><li>Your best photos chosen and ordered</li><li>An authentic bio and prompts</li><li>App settings tuned</li></ul><a class="alt" href="{sms()}">Text David for a quote</a></div>
</section>
<section class="cmp"><h2>What shapes your plan</h2>
<p>Which apps you use, how much help you want with swiping, screening and introductions, how much coaching you would like, your city and schedule, and whether your profile needs a rebuild or is already performing.</p>
<h2>Our guarantee</h2>
<p><b>Profile results guaranteed: 16+ new quality matches in your first 7 days after we rebuild your profile, or your money back.</b> Already doing well on the apps and just short on time? Then you don't need a guarantee, you need your time back, and we help with the swiping and screening so your attention goes to real conversations. Guarantee conditions apply, see our <a href="{MAIN}/terms">Terms</a>. Individual results vary.</p>
<h2>Questions</h2>
<h3>How much does Emerald Dating cost?</h3><p>Pricing is custom. Your plan is built around your goals, your city, your schedule and the help you want, so there is no one-size price. Text David and he will put together your plan and quote, usually the same day.</p><h3>How does the guarantee work?</h3><p>Our guarantee covers the part we control: your profile. When we rebuild your profile, you get 16+ new quality matches in your first 7 days, or your money back. If your profile already performs well and you mainly want help with the swiping and screening, there is nothing to fix, so the guarantee is not needed and we tell you that before you start.</p><h3>Who works on my account?</h3><p>A small, US-based team led by David, the founder, who has helped men with dating for over 10 years and holds a master's degree in psychology. No overseas outsourcing and no bots.</p><h3>Do you handle my conversations or plan my dates?</h3><p>No. We help with a simple, respectful first hello, and you take over the conversation from there. You get to know your matches yourself and make your own plans, with coaching from us whenever you want it.</p><h3>Is it confidential?</h3><p>Yes. Your apps, matches and conversations stay private, and we never share your information. Full details are in our Privacy Policy.</p>
<script type="application/ld+json">{{"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{{"@type": "Question", "name": "How much does Emerald Dating cost?", "acceptedAnswer": {{"@type": "Answer", "text": "Pricing is custom. Your plan is built around your goals, your city, your schedule and the help you want, so there is no one-size price. Text David and he will put together your plan and quote, usually the same day."}}}}, {{"@type": "Question", "name": "How does the guarantee work?", "acceptedAnswer": {{"@type": "Answer", "text": "Our guarantee covers the part we control: your profile. When we rebuild your profile, you get 16+ new quality matches in your first 7 days, or your money back. If your profile already performs well and you mainly want help with the swiping and screening, there is nothing to fix, so the guarantee is not needed and we tell you that before you start."}}}}, {{"@type": "Question", "name": "Who works on my account?", "acceptedAnswer": {{"@type": "Answer", "text": "A small, US-based team led by David, the founder, who has helped men with dating for over 10 years and holds a master's degree in psychology. No overseas outsourcing and no bots."}}}}, {{"@type": "Question", "name": "Is it confidential?", "acceptedAnswer": {{"@type": "Answer", "text": "Yes. Your apps, matches and conversations stay private, and we never share your information. Full details are in our Privacy Policy."}}}}, {{"@type": "Question", "name": "Does Emerald Dating handle my conversations or plan my dates?", "acceptedAnswer": {{"@type": "Answer", "text": "No. Emerald Dating helps with a simple, respectful first hello, and you take over the conversation from there. You get to know your matches yourself and make your own plans, with coaching whenever you want it."}}}}]}}</script>
</section>
<main class="wrap" style="padding-top:10px">{cta("pricing")}</main>"""
    os.makedirs(os.path.join(OUT, "pricing"), exist_ok=True)
    open(os.path.join(OUT, "pricing", "index.html"), "w", encoding="utf-8").write(
        page("Pricing: Personalized Dating App Help | Emerald Dating",
             "Emerald Dating pricing is custom: a personal plan for ongoing dating app assistance or a profile rebuild. Profile results guaranteed. Text David for a quote.",
             f"{SITE}/pricing/", pricing))
    open(os.path.join(OUT, "404.html"), "w", encoding="utf-8").write(
        page("Page not found | Emerald Dating Blog", "Page not found.", f"{SITE}/",
             f'<main class="wrap"><h1>Page not found</h1><p class="lede"><a href="{SITE}/">Back to all articles</a></p></main>'))

    for pg in PAGES:
        url = f"{SITE}/{pg['slug']}/"
        secs = "".join(f"<h2>{esc(h)}</h2>{b}" for h, b in pg["sections"])
        faq_html = "<h2>Questions</h2>" + "".join(f"<h3>{esc(q)}</h3><p>{esc(a)}</p>" for q, a in pg["faqs"])
        body = f"""<div class="band"><section class="hero"><div class="eyebrow">{esc(pg['eyebrow'])}</div>
<h1>{esc(pg['h1'])}</h1><p class="lede">{esc(pg['lede'])}</p>
<div class="trust"><span><b>★★★★★</b> Verified Upwork reviews</span><span>100% US-based team</span><span>Profile results guaranteed</span></div></section></div>
<main class="wrap sp"><article><div class="body">{secs}{faq_html}</div>
{cta(pg['slug'])}
{AUTHOR if pg['slug'] != 'about' else ''}</article></main>"""
        svc = None
        if pg["service"]:
            svc = {"@type": "Service", "@id": url + "#service", "name": pg["h1"], "serviceType": pg["service"], "description": pg["desc"], "url": url,
                   "provider": {"@id": ORG_ID}, "areaServed": ["US", "CA"], "audience": {"@type": "PeopleAudience", "suggestedGender": "male"}}
        about = {"@type": "AboutPage", "@id": url, "url": url, "name": pg["title"], "about": {"@id": ORG_ID}} if pg["slug"] == "about" else None
        os.makedirs(os.path.join(OUT, pg["slug"]), exist_ok=True)
        open(os.path.join(OUT, pg["slug"], "index.html"), "w", encoding="utf-8").write(
            page(pg["title"], pg["desc"], url, body,
                 graph(svc, about, ORG_LD, PERSON_LD, crumbs([("Emerald Dating", MAIN + "/"), (pg["nav"], url)]), faq_ld(pg["faqs"]))))

    urls = [f"<url><loc>{SITE}/</loc><lastmod>{posts[0]['date'] if posts else today}</lastmod></url>"]
    urls += [f"<url><loc>{SITE}/pricing/</loc><lastmod>{today}</lastmod></url>"]
    urls += [f"<url><loc>{SITE}/{pg['slug']}/</loc><lastmod>{today}</lastmod></url>" for pg in PAGES]
    urls += [f"<url><loc>{SITE}/{p['slug']}/</loc><lastmod>{p.get('updated', p['date'])}</lastmod></url>" for p in posts]
    open(os.path.join(OUT, "sitemap.xml"), "w").write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">' + "".join(urls) + "</urlset>\n")
    open(os.path.join(OUT, "robots.txt"), "w").write(
        "User-agent: *\nAllow: /\n\n# AI assistants and AI search are welcome to read and cite this site. See /llms.txt\n"
        + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in AI_BOTS) + f"Sitemap: {SITE}/sitemap.xml\n")
    items = "".join(f"<item><title>{esc(p['title'])}</title><link>{SITE}/{p['slug']}/</link><guid>{SITE}/{p['slug']}/</guid><pubDate>{p['dt'].strftime('%a, %d %b %Y')} 12:00:00 GMT</pubDate><description>{esc(p['description'])}</description></item>" for p in posts[:20])
    open(os.path.join(OUT, "feed.xml"), "w").write(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{NAME}</title><link>{SITE}/</link><description>Dating app advice for busy men</description>{items}</channel></rss>\n')
    open(os.path.join(OUT, "CNAME"), "w").write("blog.emerald.dating\n")
    open(os.path.join(OUT, ".nojekyll"), "w").write("")
    print(f"built {len(posts)} posts into docs/")


if __name__ == "__main__":
    build()
