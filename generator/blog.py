# Blog generator: reads content/blog/*.md (Markdown with a small front matter block).
import os, re, json, html, datetime, math
import markdown, yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def esc(x): return html.escape(str(x), quote=True)

def load_posts():
    d = os.path.join(ROOT, "content", "blog")
    posts = []
    for f in sorted(os.listdir(d)) if os.path.isdir(d) else []:
        if not f.endswith(".md"): continue
        raw = open(os.path.join(d, f), encoding="utf8").read()
        m = re.match(r"^---\s*\n(.*?)\n---\s*\n(.*)$", raw, re.S)
        if not m: continue
        fm = yaml.safe_load(m.group(1)) or {}
        if fm.get("draft"): continue
        slug = fm.get("slug") or re.sub(r"^\d{4}-\d{2}-\d{2}-", "", f[:-3])
        body = m.group(2).strip()
        md = markdown.Markdown(extensions=["extra", "toc", "sane_lists"], extension_configs={"toc": {"toc_depth": "2-3"}})
        content = md.convert(body)
        toc = [(t["id"], t["name"]) for t in md.toc_tokens if t["level"] == 2]
        text = re.sub(r"<[^>]+>", " ", content)
        words = len(text.split())
        dt = fm.get("date"); dt = dt if isinstance(dt, (datetime.date, datetime.datetime)) else datetime.date.fromisoformat(str(dt))
        up = fm.get("updated") or dt
        up = up if isinstance(up, (datetime.date, datetime.datetime)) else datetime.date.fromisoformat(str(up))
        posts.append(dict(slug=slug, title=fm["title"], desc=fm["description"], date=dt, updated=up, category=fm.get("category", "SEO"),
                          image=fm.get("image"), image_alt=fm.get("image_alt") or fm["title"], takeaways=fm.get("takeaways") or [], faq=fm.get("faq") or [], sources=fm.get("sources") or [],
                          tags=fm.get("tags") or [], content=content, toc=toc, words=words, minutes=max(1, round(words / 220))))
    posts.sort(key=lambda p: p["date"], reverse=True)
    return posts

def fmt(d): return d.strftime("%B %d, %Y").replace(" 0", " ")

BLOG_CSS = """
.bl-wrap{max-width:820px}
.bl-meta{display:flex;flex-wrap:wrap;gap:6px 16px;font-size:15px;color:var(--mut);margin:14px 0 26px}.bl-meta b{color:var(--ink)}
.bl-cat{display:inline-block;background:var(--lime);color:#023125;font-family:"Barlow Condensed",sans-serif;font-weight:700;font-size:14px;letter-spacing:.08em;text-transform:uppercase;padding:5px 12px;border-radius:99px}
.bl-key{border:1px solid var(--line);background:rgba(255,255,255,.8);border-radius:22px;padding:22px 26px;margin:0 0 28px}.bl-key h2{font-size:22px;margin:0 0 10px}.bl-key ul{margin:0;padding-left:20px}.bl-key li{margin:6px 0}
.bl-toc{border-left:4px solid var(--lime);padding:6px 0 6px 18px;margin:0 0 30px}.bl-toc b{display:block;margin-bottom:6px}.bl-toc a{display:block;padding:3px 0;font-weight:600}
.bl-body{font-size:18px;line-height:1.75}.bl-body h2{font-size:clamp(26px,3vw,36px);margin:42px 0 12px}.bl-body h3{font-size:24px;margin:30px 0 8px}.bl-body p,.bl-body ul,.bl-body ol{margin:0 0 18px}.bl-body a{text-decoration:underline;text-underline-offset:3px}
.bl-body table{border-collapse:collapse;width:100%;margin:0 0 22px;font-size:16px}.bl-body th,.bl-body td{border:1px solid var(--line);padding:10px 12px;text-align:left}.bl-body th{background:rgba(205,255,82,.35)}
.bl-body blockquote{border-left:4px solid var(--lime);margin:0 0 18px;padding:4px 0 4px 18px;color:var(--mut)}.bl-body img{max-width:100%;height:auto;border-radius:16px}
.bl-faq{margin-top:40px}.bl-src{margin-top:34px;font-size:16px}.bl-src li{margin:6px 0}
.bl-au{display:flex;gap:18px;align-items:center;border:1px solid var(--line);background:rgba(255,255,255,.8);border-radius:22px;padding:20px 24px;margin:44px 0 10px}.bl-au img{width:84px;height:84px;border-radius:50%;object-fit:cover;object-position:50% 20%;flex:0 0 84px}.bl-au p{margin:4px 0 0;font-size:16px;color:var(--mut)}
.bl-grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(300px,1fr));gap:22px;margin-top:34px}
.bl-card{display:flex;flex-direction:column;gap:10px;border:1px solid var(--line);background:rgba(255,255,255,.82);border-radius:24px;padding:26px;transition:.3s}.bl-card:hover{transform:translateY(-4px);box-shadow:0 18px 40px rgba(2,49,37,.14)}
.bl-card h2,.bl-card h3{font-size:24px;line-height:1.15;margin:0}.bl-card p{margin:0;color:var(--mut);font-size:16px}.bl-card small{color:var(--mut);font-size:14px;margin-top:auto}
.bl-img{width:100%;height:auto;border-radius:16px;aspect-ratio:1200/630;object-fit:cover}.bl-cover{width:100%;height:auto;border-radius:22px;margin:0 0 26px;display:block}.bl-rel{margin-top:34px}.bl-rel .bl-grid{margin-top:14px}
@media(max-width:700px){.bl-body{font-size:17px}.bl-au{flex-direction:column;text-align:center}}
"""

def build_blog(page, contact, S, author_img):
    base = S["site_url"].rstrip("/")
    posts = load_posts()
    out = {}
    pid = base + "/#person"
    # ---- index
    cards = "".join(
        f'<a class="bl-card" href="/blog/{p["slug"]}/">{(chr(60)+"img class=bl-img src="+p["image"]+" alt="+chr(34)+esc(p["image_alt"])+chr(34)+" width=1200 height=630 loading=lazy"+chr(62)) if p["image"] else ""}<span class="bl-cat">{esc(p["category"])}</span><h2>{esc(p["title"])}</h2><p>{esc(p["desc"])}</p><small>{fmt(p["date"])} · {p["minutes"]} min read</small></a>'
        for p in posts) or '<p class="lead">First articles are coming soon.</p>'
    body = (f'<section class="ph"><div class="wrap"><div class="lbl">Blog</div><h1 class="h2">SEO, AEO and GEO <em>insights</em></h1>'
            f'<p class="lead">Plain-English guides on ranking in Google, Maps and AI search, from hands-on client work.</p><div class="bl-grid">{cards}</div></div></section>' + contact("Want help <em>applying this?</em>"))
    ld = json.dumps({"@context": "https://schema.org", "@type": "Blog", "@id": base + "/blog/#blog", "url": base + "/blog/", "name": "SEO, AEO and GEO insights by " + S["person_name"],
                     "author": {"@id": pid}, "inLanguage": "en",
                     "blogPost": [{"@type": "BlogPosting", "headline": p["title"], "url": f'{base}/blog/{p["slug"]}/', "datePublished": p["date"].isoformat()} for p in posts]})
    out["blog/index.html"] = page("blog.html", "SEO, AEO and GEO Blog | Sami Ahmed", "Plain-English guides on SEO, AEO, GEO, local SEO and ranking in Google and AI search, written from hands-on client work.", body,
                                  f'<script type="application/ld+json">{ld}</script>')
    # ---- posts
    for p in posts:
        url = f'{base}/blog/{p["slug"]}/'
        toc = ""
        if len(p["toc"]) >= 3:
            toc = '<nav class="bl-toc" aria-label="Table of contents"><b>On this page</b>' + "".join(f'<a href="#{i}">{esc(n)}</a>' for i, n in p["toc"]) + "</nav>"
        key = ""
        if p["takeaways"]:
            key = '<div class="bl-key"><h2>Key takeaways</h2><ul>' + "".join(f"<li>{esc(t)}</li>" for t in p["takeaways"]) + "</ul></div>"
        faq = ""
        if p["faq"]:
            faq = '<section class="bl-faq"><h2>Frequently asked questions</h2><div class="fq">' + "".join(f'<details><summary>{esc(f["q"])}<i></i></summary><p>{esc(f["a"])}</p></details>' for f in p["faq"]) + "</div></section>"
        src = ""
        if p["sources"]:
            src = '<section class="bl-src"><h2>Sources</h2><ul>' + "".join(f'<li><a href="{esc(s["url"])}" target="_blank" rel="noopener">{esc(s["title"])}</a></li>' for s in p["sources"]) + "</ul></section>"
        cover = (f'<img class="bl-cover" src="{p["image"]}" alt="{esc(p["image_alt"])}" width="1200" height="630" fetchpriority="high">' if p["image"] else "")
        rel = [r for r in posts if r["slug"] != p["slug"]][:2]
        relh = ""
        if rel:
            relh = '<section class="bl-rel"><h2 style="font-size:28px">Keep reading</h2><div class="bl-grid">' + "".join(
                f'<a class="bl-card" href="/blog/{r["slug"]}/"><span class="bl-cat">{esc(r["category"])}</span><h3>{esc(r["title"])}</h3><small>{fmt(r["date"])}</small></a>' for r in rel) + "</div></section>"
        upd = f' · <span>Updated <time datetime="{p["updated"].isoformat()}">{fmt(p["updated"])}</time></span>' if p["updated"] != p["date"] else ""
        au = (f'<div class="bl-au"><img src="{author_img}" alt="{esc(S["person_name"])}, SEO strategist" width="84" height="84" loading="lazy"><div><b>Written by {esc(S["person_name"])}</b>'
              f'<p>SEO strategist and AEO, GEO consultant helping businesses rank on Google, Maps and AI search. <a href="/about" style="text-decoration:underline">About {esc(S["person_name"])}</a></p></div></div>')
        body = (f'<section class="ph"><div class="wrap bl-wrap"><div class="sp-bc"><a href="/">Home</a> / <a href="/blog/">Blog</a> / {esc(p["title"])}</div>'
                f'<span class="bl-cat">{esc(p["category"])}</span><h1 class="h2" style="margin-top:14px">{esc(p["title"])}</h1>'
                f'<div class="bl-meta"><span>By <b>{esc(S["person_name"])}</b></span><span>Published <time datetime="{p["date"].isoformat()}">{fmt(p["date"])}</time>{upd}</span><span>{p["minutes"]} min read</span></div>'
                f'{cover}{key}{toc}<article class="bl-body">{p["content"]}</article>{faq}{src}{au}{relh}</div></section>' + contact("Need this done <em>for your business?</em>"))
        img = p["image"] or "/assets/og.jpg"
        if not img.startswith("http"): img = base + (img if img.startswith("/") else "/" + img)
        graph = [
            {"@type": "BlogPosting", "@id": url + "#article", "headline": p["title"], "description": p["desc"], "image": img, "datePublished": p["date"].isoformat(),
             "dateModified": p["updated"].isoformat(), "author": {"@id": pid}, "publisher": {"@id": base + "/#business"}, "mainEntityOfPage": {"@id": url + "#webpage"},
             "wordCount": p["words"], "articleSection": p["category"], "keywords": ", ".join(p["tags"]) if p["tags"] else p["category"], "inLanguage": "en", "isPartOf": {"@id": base + "/blog/#blog"}},
            {"@type": "WebPage", "@id": url + "#webpage", "url": url, "name": p["title"], "isPartOf": {"@id": base + "/#website"}, "datePublished": p["date"].isoformat(), "dateModified": p["updated"].isoformat(), "primaryImageOfPage": {"@type": "ImageObject", "url": img}},
            {"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": 1, "name": "Home", "item": base + "/"}, {"@type": "ListItem", "position": 2, "name": "Blog", "item": base + "/blog/"}, {"@type": "ListItem", "position": 3, "name": p["title"], "item": url}]}]
        if p["faq"]:
            graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": f["q"], "acceptedAnswer": {"@type": "Answer", "text": f["a"]}} for f in p["faq"]]})
        ld = json.dumps({"@context": "https://schema.org", "@graph": graph})
        out[f'blog/{p["slug"]}/index.html'] = page("blog.html", esc(p["title"]) + " | Sami Ahmed", esc(p["desc"]), body, f'<script type="application/ld+json">{ld}</script>')
    return out, posts
