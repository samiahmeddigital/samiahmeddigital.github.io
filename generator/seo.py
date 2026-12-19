# Post-processing: canonical, Open Graph, schema graph, clean URLs, external images/CSS, forms, robots, sitemap, llms.txt, feed.
import os, re, json, base64, hashlib, shutil, html, datetime

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

TITLES = {
 "faq.html": ("Digital Marketing FAQs: SEO, Websites, Meta and Google Ads | Sami Ahmed Digital",
              "Straight answers about SEO, AEO, GEO, website design, Meta Ads and Google Ads: pricing, timelines, results and how I work with clients worldwide."),
 "quote.html": ("Request a Quote or Free Audit | Sami Ahmed Digital",
                "Tell me about your business and get a custom SEO, AEO and GEO plan with clear pricing. A free audit is available, and I reply within one working day."),
}
BOTS = ["GPTBot", "OAI-SearchBot", "ChatGPT-User", "PerplexityBot", "Perplexity-User", "ClaudeBot", "Claude-User", "Claude-SearchBot", "Google-Extended", "Applebot-Extended", "CCBot", "Bingbot", "Googlebot"]

def url_of(path, base):
    if path == "index.html": return base + "/"
    if path.endswith("/index.html"): return base + "/" + path[:-len("index.html")]
    return base + "/" + path[:-5]

TITLE_OVERRIDE = {'blog/ai-in-seo-what-to-automate-and-what-to-keep-human/index.html': 'AI in SEO: What to Automate, What to Keep Human | Sami Ahmed','blog/how-to-get-cited-by-chatgpt/index.html': 'How to Get Cited by ChatGPT in 2026 | Sami Ahmed','blog/seo-vs-aeo-vs-geo/index.html': 'SEO vs AEO vs GEO: What Is the Difference? | Sami Ahmed', 'blog/what-is-answer-engine-optimization/index.html': 'What Is Answer Engine Optimization (AEO)? | Sami Ahmed', 'aeo-geo-audit.html': 'AEO & GEO Audit: AI Search Visibility | Sami Ahmed', 'answer-engine-optimization.html': 'Answer Engine Optimization (AEO) Services | Sami Ahmed', 'conversion-tracking-setup.html': 'Conversion Tracking Setup: GA4 & Pixel | Sami Ahmed', 'ecommerce-seo-services.html': 'Ecommerce SEO Services | Sami Ahmed Digital', 'faq.html': 'Digital Marketing FAQs: SEO, Web & Ads | Sami Ahmed', 'generative-engine-optimization.html': 'Generative Engine Optimization (GEO) | Sami Ahmed', 'index.html': 'Best SEO Expert Sami Ahmed | AEO, GEO & AI SEO Services', 'keyword-research-services.html': 'Keyword Research Services | Sami Ahmed Digital', 'laravel-website-development.html': 'Laravel Website Development | Sami Ahmed Digital', 'local-seo-services.html': 'Local SEO Services: Maps & Map Pack | Sami Ahmed', 'meta-ads-management.html': 'Meta Ads Management (Facebook & Instagram) | Sami Ahmed', 'on-page-seo-services.html': 'On-Page SEO Services | Sami Ahmed Digital', 'results.html': 'SEO, AI Search & Maps Results | Sami Ahmed Digital', 'semantic-seo-services.html': 'Semantic SEO Services | Sami Ahmed Digital', 'seo-audit-services.html': 'SEO Audit Services | Sami Ahmed Digital', 'seo-consulting.html': 'SEO Consultant & SEO Consulting | Sami Ahmed Digital', 'seo-content-writing-services.html': 'SEO Content Writing Services | Sami Ahmed Digital', 'services.html': 'Digital Marketing Services: SEO, Web & Ads | Sami Ahmed', 'shopify-seo-services.html': 'Shopify SEO Services | Sami Ahmed Digital', 'shopify-website-design.html': 'Shopify Website Design Services | Sami Ahmed Digital', 'technical-seo-services.html': 'Technical SEO Services | Sami Ahmed Digital', 'website-design-services.html': 'Website Design Services (WordPress, Shopify) | Sami Ahmed', 'wix-website-design.html': 'Wix Website Design Services | Sami Ahmed Digital', 'wordpress-website-design.html': 'WordPress Website Design | Sami Ahmed Digital', 'google-ads-management.html': 'Google Ads Management | Sami Ahmed Digital', 'about.html': 'About Sami Ahmed | SEO & Digital Marketing Expert'}

DESC_OVERRIDE = {'index.html': 'Sami Ahmed is an SEO expert for USA, UK, UAE, Canada & worldwide. Rank on Google, get cited in ChatGPT and AI Overviews. Get your free SEO audit today.', 'blog/seo-vs-aeo-vs-geo/index.html': 'SEO, AEO and GEO are related but not the same. See what each means, where they overlap and how a small business can approach all three.', 'blog/what-is-answer-engine-optimization/index.html': 'Answer engine optimization (AEO) means structuring content so Google and AI assistants can quote it as a direct answer. Learn how to start.', 'conversion-tracking-setup.html': 'Conversion tracking with GA4, Google Tag Manager, Google Ads and Meta Pixel with Conversions API, so you know what brings calls, leads and sales.', 'generative-engine-optimization.html': 'GEO services to help your brand get mentioned and cited by ChatGPT, Gemini, Perplexity and Google AI Overviews. No guarantees, real work.', 'website-design-services.html': 'Website design on WordPress, Shopify, Wix and Laravel. Fast, mobile first sites built with SEO, AEO and conversions in mind for businesses worldwide.'}

def finalize(pages, S, posts, css, out_dir):
    base = S["site_url"].rstrip("/")
    date = os.environ.get("SITE_DATE") or S["last_updated"]
    os.makedirs(out_dir, exist_ok=True)
    adir = os.path.join(out_dir, "assets"); shutil.copytree(os.path.join(ROOT, "assets"), adir, dirs_exist_ok=True)
    imgdir = os.path.join(adir, "img"); os.makedirs(imgdir, exist_ok=True)
    seen = {}

    def extract(m):
        mime, b64 = m.group(1), m.group(2)
        if len(b64) < 400: return m.group(0)
        ext = {"jpeg": "jpg", "jpg": "jpg", "png": "png", "webp": "webp", "gif": "gif", "svg+xml": "svg"}.get(mime, "bin")
        h = hashlib.md5(b64.encode()).hexdigest()[:10]
        name = f"{h}.{ext}"
        if name not in seen:
            open(os.path.join(imgdir, name), "wb").write(base64.b64decode(b64)); seen[name] = 1
        return f"/assets/img/{name}"

    # site.css (generated styles + optional custom.css)
    custom = ""
    cp = os.path.join(ROOT, "assets", "custom.css")
    if os.path.exists(cp): custom = open(cp, encoding="utf8").read()
    csstext = re.sub(r"data:image/([a-z+]+);base64,([A-Za-z0-9+/=]+)", extract, css) + "\n/* custom.css */\n" + custom
    open(os.path.join(adir, "site.css"), "w", encoding="utf8").write(csstext)
    ver = hashlib.md5(csstext.encode()).hexdigest()[:8]

    # hero photo as a stable file for schema/author
    first = pages["index.html"]
    m = re.search(r'<img src="data:image/jpeg;base64,([A-Za-z0-9+/=]+)"[^>]*alt="Sami Ahmed', first)
    portrait = "/assets/og.jpg"

    # original global schema (to reuse founder details)
    m0 = re.search(r'<script type="application/ld\+json">(.*?)</script>', first, re.S)
    old = json.loads(m0.group(1)) if m0 else {}
    founder = old.get("founder", {})
    sameas = [S["linkedin"], S["youtube"], S["linktree"], S.get("instagram")]
    sameas = [x for x in sameas if x]
    person = {"@type": "Person", "@id": base + "/#person", "name": S["person_name"], "url": base + "/about", "image": base + portrait,
              "jobTitle": "SEO Strategist and Digital Marketing Consultant", "email": S["email"], "knowsAbout": list(founder.get("knowsAbout", [])) + ["Website design", "Meta Ads", "Google Ads", "Conversion tracking", "Answer engine optimization", "Generative engine optimization"],
              "knowsLanguage": founder.get("knowsLanguage", ["English", "Bengali"]), "sameAs": sameas, "worksFor": {"@id": base + "/#business"}}
    business = {"@type": "ProfessionalService", "@id": base + "/#business", "name": S["business_name"], "url": base + "/", "image": base + portrait,
                "logo": base + "/assets/logo.png", "description": "Sami Ahmed Digital is a digital marketing business run by Sami Ahmed. It offers SEO, AEO and GEO, website design, Meta Ads, Google Ads and conversion tracking for businesses in the USA, UK, UAE, Australia, the Netherlands and Bangladesh.", "areaServed": old.get("areaServed", []), "serviceType": ["SEO", "Answer engine optimization", "Generative engine optimization", "Local SEO", "Website design", "Meta Ads management", "Google Ads management", "Conversion tracking setup"], "alternateName": ["Sami Ahmed"],
                "founder": {"@id": base + "/#person"}, "email": S["email"], "telephone": old.get("telephone", ""), "sameAs": sameas}
    website = {"@type": "WebSite", "@id": base + "/#website", "url": base + "/", "name": S["person_name"], "alternateName": ["Sami Ahmed", "Sami Ahmed SEO"], "publisher": {"@id": base + "/#business"}, "inLanguage": "en"}
    PT = {"about.html": "AboutPage", "quote.html": "ContactPage", "results.html": "CollectionPage", "faq.html": "FAQPage-skip"}

    sitemap = []
    out = {}
    for path, h in pages.items():
        is404 = path == "404.html"
        url = url_of(path, base)
        h = re.sub(r"\| Sami Ahmed(?=</title>)", "| Sami Ahmed Digital", h)
        if path in DESC_OVERRIDE: h = re.sub(r'(<meta name="description" content=")[^"]*', lambda m: m.group(1) + html.escape(DESC_OVERRIDE[path]), h, count=1)
        if path in TITLE_OVERRIDE: h = re.sub(r"<title>.*?</title>", "<title>" + html.escape(TITLE_OVERRIDE[path]) + "</title>", h, count=1, flags=re.S)
        # links -> clean root-absolute
        def lk(m):
            q, v = m.group(1), m.group(2)
            if v == "index.html": return f'href={q}/{q}'
            mm = re.match(r"^([a-z0-9-]+)\.html(#.*)?$", v)
            if mm:
                tgt = "/blog/" if mm.group(1) == "blog" else "/" + mm.group(1)
                return f"href={q}{tgt}{mm.group(2) or ''}{q}"
            return m.group(0)
        h = re.sub(r"href=([\"'])([^\"']+)\1", lk, h)
        h = re.sub(r'(src|href)="assets/', r'\1="/assets/', h)
        h = re.sub(r"data:image/([a-z+]+);base64,([A-Za-z0-9+/=]+)", extract, h)
        # remove old portfolio links
        h = re.sub(r"<a[^>]*lovable\.app[^>]*>.*?</a>", "", h, flags=re.S)
        # title/desc
        t = re.search(r"<title>(.*?)</title>", h, re.S).group(1)
        d = re.search(r'<meta name="description" content="(.*?)">', h, re.S).group(1)
        if path in TITLES:
            nt, nd = TITLES[path]
            h = h.replace(f"<title>{t}</title>", f"<title>{html.escape(nt)}</title>").replace(f'<meta name="description" content="{d}">', f'<meta name="description" content="{html.escape(nd)}">')
            t, d = html.escape(nt), html.escape(nd)
        # H1 fix
        if "<h1" not in h:
            i = h.find('<h2 class="h2"')
            if i != -1:
                j = h.find("</h2>", i)
                h = h[:i] + "<h1" + h[i + 3:j] + "</h1>" + h[j + 5:]
        # style -> link
        h = re.sub(r"<style>.*?</style>", f'<link rel="stylesheet" href="/assets/site.css?v={ver}">', h, count=1, flags=re.S)
        # schema graph
        graph = [website, business, person]
        wp = {"@type": PT.get(path, "WebPage"), "@id": url + "#webpage", "url": url, "name": html.unescape(re.sub(r"<[^>]+>", "", t)), "description": html.unescape(d),
              "isPartOf": {"@id": base + "/#website"}, "about": {"@id": base + "/#business"}, "inLanguage": "en", "dateModified": date,
              "primaryImageOfPage": {"@type": "ImageObject", "url": base + "/assets/og.jpg"}}
        if wp["@type"] == "FAQPage-skip": wp["@type"] = "WebPage"
        if not path.startswith("blog/") or path == "blog/index.html":
            graph.append(wp)
        if not path.startswith("blog/") and not is404 and path != "index.html":
            bc = re.search(r'class="sp-bc">(.*?)</div>', h, re.S)
            crumbs = [("Home", base + "/")]
            if bc:
                parts = [x.strip() for x in re.sub(r"<a [^>]*>(.*?)</a>", r"\1", bc.group(1)).split(" / ")]
                if len(parts) > 1 and parts[1] == "Services": crumbs.append(("Services", base + "/services"))
                crumbs.append((parts[-1], url))
            else:
                crumbs.append((html.unescape(re.sub(r"<[^>]+>", "", t)).split(" | ")[0], url))
            graph.append({"@type": "BreadcrumbList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "name": n, "item": u} for i, (n, u) in enumerate(crumbs)]})
            if bc and "Services" in bc.group(1) and path not in ("services.html",):
                graph.append({"@type": "Service", "@id": url + "#service", "name": crumbs[-1][0], "url": url, "description": html.unescape(d), "provider": {"@id": base + "/#business"}, "areaServed": "Worldwide"})
            qa = re.findall(r"<details><summary>(.*?)<i></i></summary><p>(.*?)</p></details>", h, re.S)
            if qa:
                graph.append({"@type": "FAQPage", "@id": url + "#faq", "mainEntity": [{"@type": "Question", "name": html.unescape(re.sub(r"<[^>]+>", "", q)), "acceptedAnswer": {"@type": "Answer", "text": html.unescape(re.sub(r"<[^>]+>", "", an))}} for q, an in qa]})
        gl = '<script type="application/ld+json">' + json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False) + "</script>"
        h = re.sub(r'<script type="application/ld\+json">.*?</script>', lambda m: gl, h, count=1, flags=re.S)
        # head extras
        og_type = "article" if (path.startswith("blog/") and path != "blog/index.html") else "website"
        tt = html.unescape(re.sub(r"<[^>]+>", "", t)); dd = html.unescape(d)
        ogi = "/assets/og.jpg"; ogalt = "Sami Ahmed Digital, SEO, AEO, website design and paid ads"
        mi = re.search(r'<img class="bl-cover" src="([^"]+)" alt="([^"]*)"', h)
        if mi: ogi, ogalt = mi.group(1), html.unescape(mi.group(2))
        extra = ""
        if is404: extra += '<meta name="robots" content="noindex,follow">'
        else:
            extra += f'<link rel="canonical" href="{url}"><meta name="robots" content="index,follow,max-image-preview:large,max-snippet:-1,max-video-preview:-1">'
        extra += (f'<meta name="author" content="{html.escape(S["person_name"])}"><meta name="theme-color" content="#023125">'
                  f'<meta property="og:type" content="{og_type}"><meta property="og:site_name" content="{html.escape(S["person_name"])}"><meta property="og:locale" content="en_US">'
                  f'<meta property="og:title" content="{html.escape(tt)}"><meta property="og:description" content="{html.escape(dd)}"><meta property="og:url" content="{url}">'
                  f'<meta property="og:image" content="{base}{ogi}"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630"><meta property="og:image:alt" content="{html.escape(ogalt)}">'
                  f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{html.escape(tt)}"><meta name="twitter:description" content="{html.escape(dd)}"><meta name="twitter:image" content="{base}{ogi}">'
                  f'<link rel="icon" href="/assets/favicon.svg" type="image/svg+xml"><link rel="apple-touch-icon" href="/assets/apple-touch-icon.png"><link rel="alternate" type="application/rss+xml" title="Sami Ahmed blog" href="{base}/feed.xml">')
        if S.get("google_site_verification"):
            extra += f'<meta name="google-site-verification" content="{html.escape(S["google_site_verification"])}">'
        h = h.replace("</title>", "</title>" + extra, 1)
        # footer
        h = h.replace("SEO Strategist &amp; Business Growth Consultant. Serving clients worldwide.",
                      "Sami Ahmed is an SEO strategist and AEO, GEO consultant who helps businesses in the USA, UK, UAE, Australia, Netherlands and Bangladesh rank on Google, Maps and AI search.")
        h = h.replace('<div class="cp">', f'<div class="cp">Last updated: <time datetime="{date}">{date}</time> · ', 1)
        # lazy images below the hero
        k = h.find("</header>")
        head, tail = (h[:k], h[k:]) if k != -1 else ("", h)
        def lz(m):
            tag = m.group(0)
            if "loading=" in tag or "fetchpriority" in tag: return tag
            return tag[:-1] + ' loading="lazy" decoding="async">'
        tail = re.sub(r"<img\b[^>]*>", lz, tail)
        head = re.sub(r"<img\b(?![^>]*fetchpriority)([^>]*)>", lambda m: m.group(0)[:-1] + ' fetchpriority="high">' if "hero" in head[:head.find(m.group(0))][-3000:] or True else m.group(0), head, count=0) if head else head
        h = head + tail
        # forms
        key = S.get("web3forms_key", "")
        if path == "quote.html": h = patch_quote(h, key, S)
        h = patch_offer(h, key, S)
        out[path] = h
        if not is404:
            sitemap.append((url, date if not path.startswith("blog/") or path == "blog/index.html" else next((p["updated"].isoformat() for p in posts if f'blog/{p["slug"]}/' in path), date)))
    for path, h in out.items():
        fp = os.path.join(out_dir, path)
        os.makedirs(os.path.dirname(fp), exist_ok=True)
        open(fp, "w", encoding="utf8").write(h)
    # sitemap
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{u}</loc><lastmod>{l}</lastmod></url>\n" for u, l in sorted(sitemap)) + "</urlset>\n"
    open(os.path.join(out_dir, "sitemap.xml"), "w").write(sm)
    rb = "User-agent: *\nAllow: /\n\n" + "".join(f"User-agent: {b}\nAllow: /\n\n" for b in BOTS) + f"Sitemap: {base}/sitemap.xml\n"
    open(os.path.join(out_dir, "robots.txt"), "w").write(rb)
    # llms.txt
    svc = [(p, re.search(r"<title>(.*?)</title>", out[p]).group(1).split(" | ")[0]) for p in out if re.match(r"^[a-z0-9-]+\.html$", p) and p not in ("index.html", "about.html", "faq.html", "quote.html", "results.html", "services.html", "404.html", "blog.html")]
    ll = (f"# {S['person_name']}\n\n> {S['person_name']} runs Sami Ahmed Digital, offering SEO, AEO and GEO, website design, Meta Ads and Google Ads. He helps local, service and ecommerce businesses rank on Google, Google Maps and AI search tools such as ChatGPT, Gemini and Perplexity, and grow with paid ads. Clients are mainly in the USA, UK, UAE, Australia, the Netherlands and Bangladesh.\n\n"
          f"## Main pages\n- [About]({base}/about): background, experience and approach\n- [Services]({base}/services): all SEO, AEO, GEO and website design services\n- [Results]({base}/results): Google Search Console, Google Business Profile and AI search results\n- [FAQ]({base}/faq): pricing, timelines and process\n- [Blog]({base}/blog/): guides on SEO, AEO and GEO\n- [Contact]({base}/quote): request a quote\n\n"
          "## Services\n" + "".join(f"- [{n}]({base}/{p[:-5]})\n" for p, n in sorted(svc)) +
          ("\n## Articles\n" + "".join(f"- [{p['title']}]({base}/blog/{p['slug']}/): {p['desc']}\n" for p in posts) if posts else "") +
          f"\n## Contact\n- Email: {S['email']}\n- LinkedIn: {S['linkedin']}\n- YouTube: {S['youtube']}\n")
    open(os.path.join(out_dir, "llms.txt"), "w", encoding="utf8").write(ll)
    # feed
    items = "".join(f"<item><title>{html.escape(p['title'])}</title><link>{base}/blog/{p['slug']}/</link><guid>{base}/blog/{p['slug']}/</guid><pubDate>{p['date'].strftime('%a, %d %b %Y')} 00:00:00 +0000</pubDate><description>{html.escape(p['desc'])}</description></item>" for p in posts)
    open(os.path.join(out_dir, "feed.xml"), "w", encoding="utf8").write(f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>{html.escape(S["person_name"])} | SEO, AEO and GEO</title><link>{base}/blog/</link><description>Guides on SEO, AEO and GEO.</description>{items}</channel></rss>')
    open(os.path.join(out_dir, ".nojekyll"), "w").write("")
    for vf in S.get("google_verification_files", []):
        open(os.path.join(out_dir, vf), "w").write("google-site-verification: " + vf)
    cn = S.get("custom_domain", "")
    if cn: open(os.path.join(out_dir, "CNAME"), "w").write(cn + "\n")
    return len(out)

def patch_quote(h, key, S):
    h = h.replace('<label>Your country<input id="c"', '<label>Your email<input id="em" type="email" required placeholder="you@email.com"></label><label>Your country<input id="c"', 1)
    h = h.replace('>Send on WhatsApp <', '>Send message <', 1) if 'Send on WhatsApp <' in h else h
    h = re.sub(r"<script>document\.getElementById\('qf'\).*?</script>", lambda m: QJS.replace("__KEY__", key).replace("__WA__", S["whatsapp"]), h, count=1, flags=re.S)
    h = h.replace("This opens WhatsApp with your message ready to send.", "I reply within one working day. You can also use WhatsApp below.")
    h = h.replace("</form>", '<input type="checkbox" id="bc" style="display:none" tabindex="-1" autocomplete="off"><p id="qs" role="status" style="margin-top:10px;font-weight:600"></p><button type="button" class="btn ol" id="qwa" style="justify-content:center;margin-top:10px">Or send on WhatsApp</button></form>', 1)
    return h

QJS = """<script>(function(){var f=document.getElementById('qf'),K='__KEY__',st=document.getElementById('qs');
function g(i){var e=document.getElementById(i);return e?e.value.trim():''}
function msg(){return "Hi Sami, I would like a quote.\\nName: "+g('n')+"\\nEmail: "+g('em')+"\\nWebsite: "+g('w')+"\\nServices: "+[].slice.call(document.querySelectorAll('#qpicks .pick.on')).map(function(x){return x.getAttribute('data-v')}).join(', ')+"\\nCountry: "+g('c')+"\\nGoals: "+g('m')}
function wa(){window.open("https://wa.me/__WA__?text="+encodeURIComponent(msg()),'_blank','noopener')}
document.getElementById('qwa').addEventListener('click',wa);
f.addEventListener('submit',function(e){e.preventDefault();if(document.getElementById('bc').checked)return;
if(!K){wa();return}
st.textContent='Sending...';
fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({access_key:K,subject:'New quote request from '+g('n'),from_name:g('n'),name:g('n'),email:g('em'),message:msg(),botcheck:''})})
.then(function(r){return r.json()}).then(function(j){if(j.success){st.style.color='#2e7d32';st.textContent='Thank you. Your message was sent and I will reply within one working day.';f.reset()}else{throw 0}})
.catch(function(){st.style.color='#b3261e';st.textContent='Could not send. Please use the WhatsApp button or email me directly.'})});})();</script>"""

def patch_offer(h, key, S):
    if not key: return h
    add = ("d.getElementById('ofm').addEventListener('click',function(e){var t=data();if(!t)return;e.stopImmediatePropagation();"
           "var r=d.getElementById('ofr2');r.style.color='#023125';r.textContent='Sending...';"
           "fetch('https://api.web3forms.com/submit',{method:'POST',headers:{'Content-Type':'application/json',Accept:'application/json'},body:JSON.stringify({access_key:'" + key + "',subject:'Free audit offer request',message:t,botcheck:''})})"
           ".then(function(x){return x.json()}).then(function(j){if(!j.success)throw 0;r.style.color='#2e7d32';r.textContent='Thank you! I will reply within one working day.';setTimeout(hide,2500)})"
           ".catch(function(){r.style.color='#b3261e';r.textContent='Could not send. Please use the WhatsApp button.'})},true);\n")
    return h.replace("d.getElementById('ofm').addEventListener('click'", add + "d.getElementById('ofm').addEventListener('click'", 1)
