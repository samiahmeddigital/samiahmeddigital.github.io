import os
import base64, os, html

import json as _json
_S = _json.load(open(os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "content", "settings.json"), encoding="utf8"))
WA = _S["whatsapp"]
PHOTO = "data:image/jpeg;base64," + base64.b64encode(open(os.path.join(os.path.dirname(os.path.abspath(__file__)),'data','photo.jpg'), 'rb').read()).decode()
NAME = "Sami Ahmed"

CSS = """
:root{--bg1:#fffefb;--bg2:#f8efe0;--bg3:#efdfc6;--ink:#2a1a0f;--muted:#6d5a48;--gold:#b8873f;--gold2:#8f6428;--line:rgba(143,100,40,.2);
--card:#ffffffcc;--serif:Georgia,"Times New Roman",serif;--sans:system-ui,-apple-system,"Segoe UI",Roboto,Arial,sans-serif}
*{box-sizing:border-box;margin:0;padding:0}html{scroll-behavior:smooth}
body{background:linear-gradient(180deg,var(--bg1) 0%,var(--bg2) 55%,var(--bg3) 100%);background-attachment:fixed;color:var(--ink);font-family:var(--sans);line-height:1.65;-webkit-font-smoothing:antialiased;min-height:100vh}
a{color:inherit;text-decoration:none}.wrap{max-width:1120px;margin:0 auto;padding:0 24px}
section{padding:68px 0}
h1,h2,h3{font-family:var(--serif);font-weight:700;line-height:1.15}
h2{font-size:clamp(28px,4vw,42px);text-align:center}
em.g{font-style:italic;background:linear-gradient(90deg,#c9954a,#8f6428);-webkit-background-clip:text;background-clip:text;color:transparent}
.sub{color:var(--muted);text-align:center;max-width:640px;margin:14px auto 38px;font-size:17px}
.rule{height:1px;max-width:520px;margin:0 auto;background:linear-gradient(90deg,transparent,var(--gold),transparent);opacity:.55}
.btn{display:inline-block;padding:14px 26px;border-radius:14px;font-weight:700;font-size:16px;transition:.25s;cursor:pointer;border:0;font-family:inherit}
.btn.p{background:linear-gradient(135deg,#c9954a,#9c6e2c);color:#fff;box-shadow:0 8px 24px rgba(156,110,44,.32)}
.btn.p:hover{transform:translateY(-2px);box-shadow:0 12px 32px rgba(156,110,44,.45)}
.btn.o{border:1.5px solid var(--gold);color:var(--gold2);background:rgba(255,255,255,.55)}.btn.o:hover{background:#fff}
.nav{position:sticky;top:0;z-index:20;background:rgba(255,253,248,.88);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
.nav .wrap{display:flex;align-items:center;justify-content:space-between;height:64px;gap:16px}
.logo{font-family:var(--serif);font-weight:700;font-size:20px}.logo i{color:var(--gold2)}
.nav ul{display:flex;gap:26px;list-style:none;align-items:center}
.nav li a{font-weight:600;font-size:15px;color:var(--muted);padding:6px 0;border-bottom:2px solid transparent}
.nav li a:hover,.nav li a.on{color:var(--ink);border-color:var(--gold)}
.nav .btn{padding:10px 18px;font-size:14px;color:#fff}
.hero{padding:56px 0 30px}.hero .wrap{display:grid;grid-template-columns:1.15fr .85fr;gap:48px;align-items:center}
.hero h1{font-size:clamp(32px,5vw,52px);text-align:left}
.tags{text-align:left;font-weight:700;margin:18px 0 24px;font-size:16px;line-height:1.7;color:var(--gold2)}
.hero .wrap>div:first-child{text-align:left}
.hero p{font-size:18px;margin-bottom:16px}.hero p b{color:var(--gold2)}
.cta{display:flex;gap:14px;flex-wrap:wrap;margin-top:26px}
.photo{border-radius:24px;overflow:hidden;border:1px solid var(--line);box-shadow:0 24px 60px rgba(120,80,30,.22)}
.photo img{display:block;width:100%;height:auto}
.stats{display:grid;grid-template-columns:repeat(4,1fr);border:1px solid var(--line);border-radius:26px;overflow:hidden;background:linear-gradient(160deg,#fff,#f5e8d1);box-shadow:0 14px 40px rgba(120,80,30,.12)}
.stat{padding:32px 14px;text-align:center;border-right:1px solid var(--line)}.stat:last-child{border:0}
.stat b{display:block;font-family:var(--serif);font-size:clamp(30px,4.5vw,48px);color:var(--gold2)}.stat span{color:var(--muted);font-weight:600}
.trust{text-align:center;color:var(--muted);font-size:14px;margin:42px 0 16px}
.marq{overflow:hidden;mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent);-webkit-mask-image:linear-gradient(90deg,transparent,#000 8%,#000 92%,transparent)}
.track{display:flex;gap:14px;width:max-content;animation:sc 32s linear infinite}.marq:hover .track{animation-play-state:paused}
.pill{padding:12px 24px;border-radius:999px;border:1px solid var(--line);background:#fff;font-weight:700;white-space:nowrap;color:var(--gold2)}
@keyframes sc{to{transform:translateX(-50%)}}
.grid{display:grid;gap:22px}.g2{grid-template-columns:repeat(2,1fr)}.g3{grid-template-columns:repeat(3,1fr)}.g4{grid-template-columns:repeat(4,1fr)}
.card{background:var(--card);border:1px solid var(--line);border-radius:22px;padding:28px;transition:.25s;box-shadow:0 8px 26px rgba(120,80,30,.08)}
.card:hover{transform:translateY(-4px);border-color:rgba(184,135,63,.6);box-shadow:0 16px 40px rgba(120,80,30,.16)}
.card h3{font-size:21px;margin-bottom:10px}.card p{color:var(--muted);font-size:15.5px}
.card a.more{display:inline-block;margin-top:16px;color:var(--gold2);font-weight:700;font-size:15px}
.num{width:46px;height:46px;border-radius:50%;background:linear-gradient(135deg,#c9954a,#8f6428);color:#fff;font-family:var(--serif);font-weight:700;display:flex;align-items:center;justify-content:center;margin-bottom:16px;box-shadow:0 6px 18px rgba(156,110,44,.4)}
.faq{max-width:820px;margin:0 auto;display:grid;gap:12px}
details{background:#fff;border:1px solid var(--line);border-radius:16px;padding:0 22px;box-shadow:0 4px 14px rgba(120,80,30,.06)}
summary{cursor:pointer;list-style:none;padding:20px 0;font-weight:700;display:flex;justify-content:space-between;gap:16px;align-items:center}
summary::-webkit-details-marker{display:none}
summary::after{content:"";width:9px;height:9px;border-right:2px solid var(--gold2);border-bottom:2px solid var(--gold2);transform:rotate(45deg);transition:.2s;flex:none}
details[open] summary::after{transform:rotate(-135deg)}details p{color:var(--muted);padding:0 0 20px}
.center{text-align:center;margin-top:30px}
.final{text-align:center}
.pagehead{padding:70px 0 10px;text-align:center}.pagehead h1{font-size:clamp(32px,5vw,50px)}
.pagehead p{color:var(--muted);max-width:660px;margin:16px auto 0;font-size:18px}
.svc{display:grid;grid-template-columns:1fr 1fr;gap:40px;align-items:start;padding:44px 0;border-bottom:1px solid var(--line)}
.svc:last-child{border:0}.svc h3{font-size:28px;margin-bottom:12px}.svc p{color:var(--muted);margin-bottom:12px}
.svc ul{list-style:none;display:grid;gap:10px}.svc li{background:#fff;border:1px solid var(--line);border-radius:14px;padding:12px 16px 12px 42px;position:relative;font-weight:500}
.svc li::before{content:"";position:absolute;left:16px;top:50%;width:8px;height:14px;border-right:2.5px solid var(--gold);border-bottom:2.5px solid var(--gold);transform:translateY(-62%) rotate(45deg)}
.about{display:grid;grid-template-columns:.8fr 1.2fr;gap:48px;align-items:start}.about p{font-size:17.5px;margin-bottom:16px}
.form{max-width:680px;margin:0 auto;background:#fff;border:1px solid var(--line);border-radius:24px;padding:34px;box-shadow:0 18px 50px rgba(120,80,30,.14);display:grid;gap:18px}
.form label{font-weight:700;font-size:14px;display:grid;gap:6px}
.form input,.form select,.form textarea{font:inherit;padding:13px 14px;border:1.5px solid var(--line);border-radius:12px;background:#fffdf8;color:var(--ink);width:100%}
.form input:focus,.form select:focus,.form textarea:focus{outline:0;border-color:var(--gold);box-shadow:0 0 0 3px rgba(184,135,63,.2)}
.note{color:var(--muted);font-size:14px;text-align:center}
.tl{max-width:860px;margin:0 auto;border-left:2px solid var(--line);padding-left:30px;display:grid;gap:22px}.tli{position:relative;background:var(--card);border:1px solid var(--line);border-radius:18px;padding:22px 24px;box-shadow:0 6px 20px rgba(120,80,30,.07)}.tli::before{content:"";position:absolute;left:-39px;top:28px;width:14px;height:14px;border-radius:50%;background:var(--gold);box-shadow:0 0 0 4px #f8efe0}.tli h3{font-size:19px}.tli .co{color:var(--gold2);font-weight:700;margin:2px 0}.tli .meta{color:var(--muted);font-size:14px;margin-bottom:8px}.tli p{color:var(--muted);font-size:15px}.pf{display:flex;flex-wrap:wrap;gap:12px;justify-content:center;margin-top:10px}
a.il{color:inherit;border-bottom:2px solid rgba(184,135,63,.35);transition:.2s}a.il:hover{color:var(--gold2);border-color:var(--gold)}.svc{scroll-margin-top:90px}
footer{border-top:1px solid var(--line);padding:30px 0;text-align:center;color:var(--muted);font-size:14px}
footer a{color:var(--gold2);font-weight:600;margin:0 8px}
@media(max-width:900px){.hero .wrap,.about,.svc{grid-template-columns:1fr}.photo{max-width:380px;margin:0 auto;order:-1}
.g3,.g4{grid-template-columns:1fr 1fr}.stats{grid-template-columns:1fr 1fr}.stat:nth-child(2){border-right:0}.stat:nth-child(-n+2){border-bottom:1px solid var(--line)}
.nav ul{gap:14px;overflow-x:auto}.nav ul li:last-child{display:none}.logo{font-size:17px}}
@media(max-width:560px){.g2,.g3,.g4{grid-template-columns:1fr}section{padding:52px 0}.nav ul{display:none}}
"""

PAGES = [("index.html", "Home"), ("services.html", "Services"), ("about.html", "About"), ("faq.html", "FAQ"), ("quote.html", "Request a Quote")]

def nav(cur):
    items = "".join(f'<li><a href="{f}" class="{"on" if f==cur else ""}">{t}</a></li>' for f, t in PAGES[:4])
    return f'''<nav class="nav"><div class="wrap"><a class="logo" href="index.html">Sami Ahmed <i>Growth</i></a>
<ul>{items}<li><a class="btn p" href="quote.html">Get a Quote</a></li></ul></div></nav>'''

def link(f, embed):
    # in embed mode, inner links go to a placeholder the user replaces with Google Sites page URLs
    return f if not embed else "#"

SERVICES = [
 ("AI-First SEO (AEO & GEO)", "Get cited where buyers now ask questions: ChatGPT, Gemini, Perplexity, Copilot and Google AI Overviews.",
  ["Answer-first content structure", "Entity and brand signal building", "Schema and structured data", "AI citation and visibility tracking"]),
 ("Local SEO & Google Maps", "Win the Map Pack and bring nearby customers straight to your business.",
  ["Google Business Profile optimization", "Local landing pages by city and service", "Citations, reviews and local signals", "Map Pack rank tracking"]),
 ("Ecommerce SEO", "Rank product and collection pages on Shopify and WooCommerce to lift traffic and online sales.",
  ["Category and product page optimization", "Store structure and internal linking", "Product schema and rich results", "Speed and crawl fixes"]),
 ("Technical & On-Page SEO", "Fix what holds your site back so Google can crawl, read and rank every important page.",
  ["Full technical audit and fix list", "Titles, meta, headings and content tuning", "Core Web Vitals and speed work", "Indexing and sitemap cleanup"]),
 ("SEO Content Writing", "Blog posts, service pages and landing pages written for search intent, real readers and AI citations.",
  ["Semantic SEO topic planning", "Plain, readable writing", "Internal links to your real pages", "Optimized for AI Overviews"]),
 ("SEO Audits & Keyword Research", "A clear look at what is wrong and a keyword plan built around people who buy.",
  ["Competitor and gap analysis", "Keyword clusters mapped to pages", "Priority list by impact and effort", "A plain-English report"]),
 ("WordPress & Shopify Website Design", "Fast, modern sites and landing pages built to rank and convert from day one.",
  ["WordPress and Shopify builds", "Landing pages and redesigns", "Mobile-first, speed-focused", "SEO-ready structure"]),
]

FAQ = [
 ("What are AEO and GEO, and how do they differ from SEO?", "SEO helps your pages rank in search results. AEO (Answer Engine Optimization) shapes content so it gives clear, direct answers. GEO (Generative Engine Optimization) helps AI tools like ChatGPT, Gemini and Perplexity trust and cite your brand. I combine all three so you show up wherever your customers search."),
 ("Can SEO help my business appear in ChatGPT and Gemini?", "Yes, it can improve your chances. AI tools pull from trusted, well-structured pages with clear entities, reviews and citations. I build those signals, though no one can promise a spot in an AI answer."),
 ("How long does SEO take to show results?", "Quick wins like fixing titles, indexing problems and Google Business Profile issues can show movement in weeks. Competitive keywords usually take three to six months of steady work."),
 ("Do you guarantee rankings?", "No. Anyone who guarantees a ranking is hiding something, because Google controls the results. I guarantee honest work, clear reporting and a strategy built on proven methods."),
 ("How much does SEO cost?", "It depends on your market, competition and goals. Tell me about your business and I will send a custom plan and price."),
 ("Which countries do you work with?", "Most of my clients are in the US, UK, Canada, Australia and the UAE. I work remotely and communicate in English."),
 ("Do you work with WordPress and Shopify stores?", "Yes. I optimize and build on both, and I also handle WooCommerce stores."),
 ("What do I get each month?", "A clear report on rankings, traffic and the work completed, plus the next steps. No jargon."),
 ("Do you use black-hat or paid link schemes?", "Never. Everything follows Google's guidelines, because shortcuts can get a site penalized."),
]


KW = [
 ("Best SEO Expert in Bangladesh", "I help Bangladeshi brands, agencies and shops rank on Google, win local searches and reach buyers at home and abroad."),
 ("Best SEO Expert Internationally", "I work remotely with clients in the UK, Canada, Australia and the UAE, with SEO plans built for each local market."),
 ("Best SEO Expert in USA", "I support US businesses with local SEO, Google Business Profile work and content that ranks across American cities."),
 ("Best SEO Consultant", "You get a clear audit, a plain-English plan and monthly reports. I tell you what to fix first and why."),
 ("Data Driven SEO Expert", "Every choice comes from keyword, traffic and conversion data from Search Console, analytics and trusted SEO tools."),
 ("Data Driven Digital Marketer", "I connect SEO with content, landing pages and tracking, so your marketing is measured by leads and sales."),
 ("Semantic SEO Expert", "I build topical authority with entity-based content, clean structure and internal links that show Google the full picture."),
 ("Agentic SEO Expert", "I get your site ready for AI agents and AI search with structured data, clear answers and machine-readable pages."),
]

INDUSTRIES = ["Roofing","Car Rental","Cleaning Services","Real Estate","Household Staffing","Printing","NDIS Services","Small Business","Local Business","Brands"]


import json
LD = json.dumps({"@context":"https://schema.org","@type":"ProfessionalService","name":"Sami Ahmed Growth","founder":{"@type":"Person","name":"Sami Ahmed","jobTitle":"SEO Strategist & Business Growth Consultant","email":"sami.seoconsultant@gmail.com","knowsLanguage":["English","Hindi","Bengali"],"address":{"@type":"PostalAddress","addressLocality":"Mymensingh","addressCountry":"BD"},"sameAs":["https://www.linkedin.com/in/growwithsamiahmed","https://linktr.ee/samiahmedfreelancer","https://growwithsamiahmed.lovable.app/"],
 "knowsAbout":["SEO","Semantic SEO","Agentic SEO","AEO","GEO","Local SEO","Data driven SEO","Data driven digital marketing","Ecommerce SEO"]},
 "description":"Best SEO expert and SEO consultant in Bangladesh serving the USA, UK, Canada, Australia and the UAE. Data driven, semantic and agentic SEO.",
 "areaServed":["Bangladesh","United States","United Kingdom","Canada","Australia","United Arab Emirates"],"telephone":"+8801897750080","serviceType":["SEO","Local SEO","Ecommerce SEO","AI search optimization","SEO content writing"]})

LINKEDIN=_S["linkedin"]
LINKTREE=_S["linktree"]
PORTFOLIO="https://growwithsamiahmed.lovable.app/"
EMAIL=_S["email"]

IND_SERVICES = [
 ("Roofing Business SEO","Local SEO, service pages and Map Pack work that put roofers in front of homeowners ready to book an estimate."),
 ("Car Rental Business SEO","City and vehicle pages, semantic content and technical fixes that bring more bookings to car rental and car sharing sites."),
 ("Cleaning Service Business SEO","Local landing pages and Google Business Profile growth that bring more calls and quote requests for cleaning companies."),
 ("Real Estate Client SEO","Area pages, listing content and local visibility for agents who want to be found in their market."),
 ("Household Staffing Business SEO","Organic traffic and lead growth for staffing agencies, built around the countries and cities they serve."),
 ("Small Business SEO","Simple, affordable SEO that fixes the basics first and builds steady growth for owners with small teams."),
 ("Local Business SEO","Google Business Profile, local pages and reviews that win nearby customers and more calls."),
 ("Brand SEO","Topical authority, entity building and AI search visibility so your brand is trusted and cited online."),
]

COUNTRIES = [
 ("United States","Roofing businesses, real estate clients and cleaning service businesses."),
 ("United Arab Emirates","Household staffing and printing businesses."),
 ("Australia","NDIS service-based business."),
]

EXP = [
 ("CreatoCore","SEO Manager","November 2024 - December 2026","United States",""),
 ("Rent FYV - Car Sharing Marketplace","Search Engine Optimization Consultant","April 2026 - November 2026","United States","I worked remotely with Rent FYV, a US car sharing marketplace, as their SEO Consultant and SEO content writer. Most of my work was building website pages around semantic SEO, written to rank in search and to get picked up in AI Overviews and answer engines. I published and updated that content myself, and handled on-page and technical SEO along the way. I also worked on topical authority for the site, put together topical maps, and ran deep SEO audits to find what was holding pages back."),
 ("Insure Verify AI","SEO Specialist & Content Writer","April 2026 - November 2026","United States","Managed SEO and content strategy to improve organic visibility, strengthen website performance, and create search-focused content. Worked on keyword research, on-page SEO, content optimization, and technical improvements to support sustainable organic growth."),
 ("Clickital","AI Search Visibility & Local SEO Consultant","January 2025 - September 2026","United States","I work remotely with Clickital, a US marketing agency, as their Local SEO Specialist and Consultant. Most of my time goes into Google Business Profile: getting more organic calls, more profile interactions, more website clicks and more direction requests for local businesses. I also work on local map pack rankings and overall local visibility. On top of that, I write and publish GBP post captions and help out with technical SEO whenever a site needs it."),
 ("Fiverr","Search Engine Optimization Specialist","September 2024 - September 2026","",""),
 ("Docean Household Staffing","Search Engine Optimization Specialist for Organic Traffic & Sales Growth","May 2025 - June 2026","United Arab Emirates","Project duration: 6 months, completed. Website built on Wix. Targeted country: GCC based locations (Bahrain, Kuwait, Oman, Qatar, Saudi Arabia and the United Arab Emirates)."),
 ("Wegico Digital","Chief Projects Manager","February 2023 - May 2026","United Kingdom",""),
 ("Mr. Charles","Local SEO Specialist & Semantic Content Writer","September 2025 - February 2026","Stockholm County, Sweden",""),
 ("Boostora Digital","SEO Expert and Social Media Manager","January 2025 - October 2025","Dhaka, Bangladesh",""),
 ("Passive Journal","Search Engine Optimization Specialist","February 2022 - March 2023","Dhaka, Bangladesh",""),
]

def industries_section(L=lambda f:f):
    cards = "".join(f'<div class="card"><h3 style="font-size:19px"><a class="il" href="{L("quote.html")}">{t}</a></h3><p>{d}</p></div>' for t,d in IND_SERVICES)
    return f'<section><div class="wrap"><h2>Industry-Based SEO for <em class="g">Your Business Type</em></h2><p class="sub">I know how customers search in each industry, so your pages answer what they actually ask.</p><div class="grid g4">{cards}</div></div></section><div class="rule"></div>'

def countries_section():
    cards = "".join(f'<div class="card"><div class="num" style="border-radius:12px;width:auto;padding:0 14px;height:34px;font-size:14px;display:inline-flex">{t}</div><p style="margin-top:6px">{d}</p></div>' for t,d in COUNTRIES)
    return f'<section><div class="wrap"><h2>Where I Have <em class="g">Worked</em></h2><p class="sub">Real client work across three continents.</p><div class="grid g3">{cards}</div></div></section><div class="rule"></div>'

def experience_section():
    items = ""
    for co, role, dates, loc, desc in EXP:
        meta = dates + (" · " + loc if loc else "")
        d = f"<p>{html.escape(desc)}</p>" if desc else ""
        items += f'<div class="tli"><h3>{html.escape(role)}</h3><div class="co">{html.escape(co)}</div><div class="meta">{html.escape(meta)}</div>{d}</div>'
    return f'<section><div class="wrap"><h2>Work <em class="g">Experience</em></h2><p class="sub">Since 2021, working with businesses in different industries.</p><div class="tl">{items}</div></div></section><div class="rule"></div>'

CSS_EXTRA = """
body{animation:pgin .6s ease both}@keyframes pgin{from{opacity:0}to{opacity:1}}
.pbar{position:fixed;top:0;left:0;height:3px;width:0;z-index:60;background:linear-gradient(90deg,#c9954a,#8f6428);box-shadow:0 0 10px rgba(201,149,74,.7)}
.hero{position:relative;overflow:hidden}.hero .wrap{position:relative;z-index:1}
.blob{position:absolute;border-radius:50%;filter:blur(70px);opacity:.55;pointer-events:none;z-index:0}
.b1{width:360px;height:360px;background:#f1c98c;top:-90px;right:-60px;animation:drift 14s ease-in-out infinite alternate}
.b2{width:300px;height:300px;background:#f7dcc0;bottom:-80px;left:-60px;animation:drift 18s ease-in-out infinite alternate-reverse}
.b3{width:200px;height:200px;background:#e8b86f;top:38%;left:42%;opacity:.3;animation:drift 11s ease-in-out infinite alternate}
@keyframes drift{from{transform:translate(0,0) scale(1)}to{transform:translate(50px,40px) scale(1.18)}}
.hero .wrap>div:first-child>*{opacity:0;animation:up .8s cubic-bezier(.2,.7,.2,1) forwards}
.hero .wrap>div:first-child>*:nth-child(1){animation-delay:.1s}.hero .wrap>div:first-child>*:nth-child(2){animation-delay:.25s}
.hero .wrap>div:first-child>*:nth-child(3){animation-delay:.4s}.hero .wrap>div:first-child>*:nth-child(4){animation-delay:.55s}
.hero .wrap>div:first-child>*:nth-child(5){animation-delay:.7s}.hero .wrap>div:first-child>*:nth-child(6){animation-delay:.85s}
.hero .wrap>div:first-child>*:nth-child(7){animation-delay:1s}
@keyframes up{from{opacity:0;transform:translateY(28px)}to{opacity:1;transform:none}}
.rotate{font-size:20px;line-height:1.5;font-weight:600;margin:18px 0 6px;min-height:62px;color:var(--ink)}
.rotate span.lab{color:var(--muted);font-weight:500}
#rot{color:var(--gold2);border-right:2.5px solid var(--gold);padding-right:4px;animation:caret .8s steps(1) infinite}
@keyframes caret{50%{border-color:transparent}}
em.g{background-size:300% 100%;background-image:linear-gradient(90deg,#c9954a,#8f6428,#e3b673,#c9954a);animation:shine 6s linear infinite}
@keyframes shine{to{background-position:-300% 0}}
.photo{animation:float 6s ease-in-out infinite,glow 4s ease-in-out infinite;transform-style:preserve-3d}
.photo img{transition:transform .25s ease-out;will-change:transform}
@keyframes float{0%,100%{transform:translateY(0)}50%{transform:translateY(-12px)}}
@keyframes glow{0%,100%{box-shadow:0 24px 60px rgba(120,80,30,.22),0 0 0 0 rgba(201,149,74,.35)}50%{box-shadow:0 30px 70px rgba(120,80,30,.3),0 0 0 14px rgba(201,149,74,0)}}
.btn.p{position:relative;overflow:hidden}
.btn.p::after{content:"";position:absolute;top:0;left:-70%;width:45%;height:100%;background:linear-gradient(100deg,transparent,rgba(255,255,255,.55),transparent);transform:skewX(-20deg);animation:sheen 3.8s ease-in-out infinite}
@keyframes sheen{0%,60%{left:-70%}100%{left:130%}}
.card{position:relative;overflow:hidden}
.card::before{content:"";position:absolute;inset:0;pointer-events:none;opacity:0;transition:opacity .3s;background:radial-gradient(circle 170px at var(--mx,50%) var(--my,50%),rgba(201,149,74,.22),transparent 70%)}
.card:hover::before{opacity:1}
.num{animation:pulse 2.8s ease-in-out infinite}
@keyframes pulse{0%,100%{box-shadow:0 6px 18px rgba(156,110,44,.4)}50%{box-shadow:0 6px 18px rgba(156,110,44,.4),0 0 0 10px rgba(201,149,74,.15)}}
.js .rv{opacity:0;transform:translateY(30px);transition:opacity .75s ease,transform .75s cubic-bezier(.2,.7,.2,1)}
.js .rv.in{opacity:1;transform:none}
.nav{transition:box-shadow .3s}.nav.sc{box-shadow:0 8px 30px rgba(120,80,30,.14)}
.tl{position:relative}.tl::before{content:"";position:absolute;left:-2px;top:0;width:2px;height:var(--tlh,0);background:linear-gradient(var(--gold),var(--gold2));transition:height .2s linear}
.wafloat{position:fixed;right:20px;bottom:20px;z-index:55;display:flex;align-items:center;gap:10px;padding:13px 20px;border-radius:999px;background:linear-gradient(135deg,#2fbf71,#1c9a56);color:#fff;font-weight:700;font-size:15px;box-shadow:0 10px 28px rgba(28,154,86,.45);transition:transform .25s}
.wafloat:hover{transform:translateY(-3px) scale(1.04)}
.wafloat i{width:10px;height:10px;border-radius:50%;background:#fff;position:relative}
.wafloat i::after{content:"";position:absolute;inset:0;border-radius:50%;background:#fff;animation:ping 1.8s ease-out infinite}
@keyframes ping{to{transform:scale(3.2);opacity:0}}
details[open]{box-shadow:0 10px 30px rgba(120,80,30,.14);border-color:rgba(184,135,63,.55)}
details p{animation:dd .35s ease}@keyframes dd{from{opacity:0;transform:translateY(-6px)}to{opacity:1;transform:none}}
@media(max-width:560px){.wafloat span{display:none}.wafloat{padding:15px}}
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation:none!important;transition:none!important}.hero .wrap>div:first-child>*{opacity:1}.js .rv{opacity:1;transform:none}}
"""

JS = """
(function(){
var d=document,h=d.documentElement,rm=window.matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
function qa(s){return Array.prototype.slice.call(d.querySelectorAll(s))}
h.classList.add('js');
var pb=d.createElement('div');pb.className='pbar';d.body.appendChild(pb);
var nav=d.querySelector('.nav');
function onS(){var m=h.scrollHeight-innerHeight;pb.style.width=(m>0?scrollY/m*100:0)+'%';if(nav)nav.classList.toggle('sc',scrollY>10);
 var tl=d.querySelector('.tl');if(tl){var r=tl.getBoundingClientRect();var p=Math.min(Math.max((innerHeight*.6-r.top),0),r.height);tl.style.setProperty('--tlh',p+'px')}}
addEventListener('scroll',onS,{passive:true});onS();
var w=d.createElement('a');w.className='wafloat';w.href='https://wa.me/__WA__?text='+encodeURIComponent('Hi Sami, I found your website and would like to talk about SEO.');w.target='_blank';w.rel='noopener';w.innerHTML='<i></i><span>Chat on WhatsApp</span>';d.body.appendChild(w);
function count(el){var t=parseFloat(el.getAttribute('data-count')),sf=el.getAttribute('data-suf')||'';if(rm){el.textContent=t+sf;return}
 var st=null;function f(ts){if(!st)st=ts;var p=Math.min((ts-st)/1500,1),e=1-Math.pow(1-p,3);el.textContent=Math.round(t*e)+sf;if(p<1)requestAnimationFrame(f)}requestAnimationFrame(f)}
var targets=qa('.card,.tli,.stat,details,section h2,section .sub,.svc,.form,.stats');
targets.forEach(function(el,i){var sib=Array.prototype.indexOf.call(el.parentNode.children,el);el.classList.add('rv');el.style.transitionDelay=Math.min(sib*70,350)+'ms'});
if('IntersectionObserver' in window){var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){var el=e.target;el.classList.add('in');io.unobserve(el);
 qa('[data-count]').forEach(function(c){if(el.contains(c)&&!c.done){c.done=1;count(c)}});
 setTimeout(function(){el.classList.remove('rv','in');el.style.transitionDelay=''},1200)}})},{threshold:.12});
 targets.forEach(function(el){io.observe(el)})}else{targets.forEach(function(el){el.classList.add('in')})}
qa('.card').forEach(function(c){c.addEventListener('mousemove',function(e){var r=c.getBoundingClientRect();c.style.setProperty('--mx',(e.clientX-r.left)+'px');c.style.setProperty('--my',(e.clientY-r.top)+'px')})});
var ph=d.querySelector('.hero .photo img'),hero=d.querySelector('.hero');
if(ph&&hero&&!rm){hero.addEventListener('mousemove',function(e){var r=hero.getBoundingClientRect(),x=(e.clientX-r.left)/r.width-.5,y=(e.clientY-r.top)/r.height-.5;ph.style.transform='perspective(800px) rotateY('+(x*10)+'deg) rotateX('+(-y*8)+'deg) scale(1.03)'});hero.addEventListener('mouseleave',function(){ph.style.transform=''})}
var rot=d.getElementById('rot');
if(rot){var FULL=rot.textContent,W=['Rank on Google','Get Cited by AI','Increase Calls','Generate Qualified Leads'],wi=0,ci=0,del=false;
 if(rm){rot.textContent=FULL}else{(function tick(){var wd=W[wi];if(!del){ci++;rot.textContent=wd.slice(0,ci);if(ci===wd.length){del=true;return setTimeout(tick,1700)}return setTimeout(tick,60)}
 ci--;rot.textContent=wd.slice(0,ci);if(ci===0){del=false;wi=(wi+1)%W.length;return setTimeout(tick,350)}setTimeout(tick,28)})()}}
})();
"""

import re as _re
def slug(t): return _re.sub(r"[^a-z0-9]+","-",t.lower()).strip("-")
KWLINK = {
 "Best SEO Expert in Bangladesh":"about.html",
 "Best SEO Expert Internationally":"about.html",
 "Best SEO Expert in USA":"services.html#"+slug("Local SEO & Google Maps"),
 "Best SEO Consultant":"quote.html",
 "Data Driven SEO Expert":"services.html#"+slug("Technical & On-Page SEO"),
 "Data Driven Digital Marketer":"services.html#"+slug("SEO Audits & Keyword Research"),
 "Semantic SEO Expert":"services.html#"+slug("SEO Content Writing"),
 "Agentic SEO Expert":"services.html#"+slug("AI-First SEO (AEO & GEO)"),
}
def wa_link(msg=""):
    from urllib.parse import quote
    return f"https://wa.me/{WA}" + (f"?text={quote(msg)}" if msg else "")

def faq_html(items):
    return "".join(f"<details><summary>{html.escape(q)}</summary><p>{html.escape(a)}</p></details>" for q, a in items)

def cta_block():
    return f'''<section class="final"><div class="wrap"><h2>Ready to Grow With <em class="g">AI-Powered SEO?</em></h2>
<p class="sub">Tell me about your business and get a custom strategy and pricing.</p>
<div class="cta" style="justify-content:center"><a class="btn p" href="{wa_link("Hi Sami, I would like a free SEO strategy call.")}" target="_blank" rel="noopener">Talk on WhatsApp</a>
<a class="btn o" href="{{Q}}">Request a Quote</a></div></div></section>'''

def build(embed):
    out = {}
    def L(f): return link(f, embed)
    JS_FINAL = JS.replace('__WA__', WA)
    def wrapdoc(title, desc, cur, body):
        n = "" if embed else nav(cur)
        foot = f'''<footer><div class="wrap">{"" if embed else "".join(f'<a href="{f}">{t}</a>' for f,t in PAGES)}<p style="margin-top:12px">© 2026 Sami Ahmed · SEO, AEO &amp; GEO Specialist · WhatsApp <a class="il" href="https://wa.me/{WA}" target="_blank" rel="noopener">+880 1897 750080</a> · <a class="il" href="mailto:{EMAIL}">{EMAIL}</a></p><p><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a href="{PORTFOLIO}" target="_blank" rel="noopener">Portfolio</a><a href="{LINKTREE}" target="_blank" rel="noopener">Linktree</a></p></div></footer>'''
        return f'''<!DOCTYPE html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}"><script type="application/ld+json">{LD}</script><style>{CSS}{CSS_EXTRA}</style></head><body>{n}{body}{foot}<script>{JS_FINAL}</script></body></html>'''.replace("{Q}", L("quote.html"))

    pill = "".join(f'<div class="pill">{i}</div>' for i in INDUSTRIES * 2)
    home = f'''<header class="hero"><span class="blob b1"></span><span class="blob b2"></span><span class="blob b3"></span><div class="wrap"><div>
<h1>Best SEO Expert in Bangladesh for <em class="g">Google Rankings &amp; AI Search Visibility</em></h1>
<div class="rotate"><span class="lab">I help local, small, service businesses and brands</span> <b id="rot">Rank on Google, Get Cited by AI, Increase Calls and Generate Qualified Leads</b></div>
<div class="tags">Best SEO Consultant · Data Driven SEO Expert · Semantic SEO Expert · Agentic SEO Expert</div>
<p>I'm <b>Sami Ahmed</b>, a data driven SEO expert and business growth consultant. Since 2021 I have worked with brands in Bangladesh, the USA, the UK, Canada, Australia and the UAE. I build strategies that bring real revenue, helping brands rank on Google, Google Maps, and inside AI platforms like ChatGPT, Gemini, Perplexity and Copilot.</p>
<p>Websites don't fail because of effort. They fail because of the wrong strategy. I fix that with ethical, data-driven SEO built for modern search and real business growth.</p>
<div class="cta"><a class="btn p" href="{wa_link("Hi Sami, I would like a free SEO strategy call.")}" target="_blank" rel="noopener">Book a free strategy call</a><a class="btn o" href="{L("services.html")}">View my services</a></div>
</div><div class="photo"><img src="{PHOTO}" alt="Sami Ahmed, Best SEO Expert in Bangladesh and SEO Consultant"></div></div></header>
<section style="padding-top:24px"><div class="wrap"><div class="stats">
<div class="stat"><b data-count="5" data-suf="+">5+</b><span>Years of SEO Experience</span></div><div class="stat"><b data-count="6">6</b><span>Markets: BD, US, UK, CA, AU, UAE</span></div>
<div class="stat"><b data-count="7">7</b><span>Core Services</span></div><div class="stat"><b data-count="100" data-suf="%">100%</b><span>White-Hat Strategy</span></div></div>
<p class="trust">Industries I help grow</p><div class="marq"><div class="track">{pill}</div></div></div></section>
<section><div class="wrap"><h2>SEO Services Built to Win in <em class="g">Google, Maps &amp; AI Search</em></h2>
<p class="sub">No generic packages. Focused growth solutions that put your brand in front of customers when they search in 2026.</p>
<div class="grid g3">{"".join(f'<div class="card"><h3>{t}</h3><p>{d}</p><a class="more" href="{L("services.html#"+slug(t))}">Learn more</a></div>' for t,d,_ in SERVICES[:6])}</div></div></section>
<div class="rule"></div>
{industries_section(L)}{countries_section()}<section><div class="wrap"><h2>Why Brands Hire Me as Their <em class="g">SEO Expert</em></h2>
<p class="sub">Eight ways I help you grow on Google and in AI search.</p>
<div class="grid g4">{"".join(f'<div class="card"><h3 style="font-size:19px"><a class="il" href="{L(KWLINK[t])}">{t}</a></h3><p>{d}</p></div>' for t,d in KW)}</div></div></section>
<div class="rule"></div>
<section><div class="wrap"><h2>How Your SEO Project <em class="g">Works</em></h2><p class="sub">A clear, ethical process with no guesswork and no black-hat shortcuts.</p>
<div class="grid g4">
<div class="card"><div class="num">1</div><h3>Audit</h3><p>Technical, content and competitor analysis to find what is holding your site back.</p></div>
<div class="card"><div class="num">2</div><h3>Strategy</h3><p>A custom plan covering keywords, entities and AI search visibility.</p></div>
<div class="card"><div class="num">3</div><h3>Execution</h3><p>On-page, technical and authority work, done in line with Google's guidelines.</p></div>
<div class="card"><div class="num">4</div><h3>Reporting</h3><p>A detailed monthly report on rankings, traffic and completed work.</p></div></div></div></section>
<div class="rule"></div>
{experience_section()}<section><div class="wrap"><h2>SEO, AEO &amp; GEO: <em class="g">Common Questions</em></h2><p class="sub"></p>
<div class="faq">{faq_html(FAQ[:5])}</div><div class="center"><a class="btn o" href="{L("faq.html")}">Read the Full FAQ</a></div></div></section>
<div class="rule"></div>{cta_block()}'''
    out["index.html"] = wrapdoc("Best SEO Expert in Bangladesh | Best SEO Consultant | Sami Ahmed",
        "Sami Ahmed is a data driven, semantic and agentic SEO expert in Bangladesh serving the USA and worldwide. Rank on Google, Maps and AI search.", "index.html", home)

    svc = '<div class="pagehead"><div class="wrap"><h1>SEO Services Built for <em class="g">Real Growth</em></h1><p>Every service is custom. Here is what I do and what you get.</p></div></div><section style="padding-top:30px"><div class="wrap">'
    for t, d, bl in SERVICES:
        svc += f'<div class="svc" id="{slug(t)}"><div><h3>{t}</h3><p>{d}</p><a class="btn p" style="margin-top:8px" href="{wa_link("Hi Sami, I am interested in "+t+".")}" target="_blank" rel="noopener">Ask about this</a></div><ul>{"".join(f"<li>{x}</li>" for x in bl)}</ul></div>'
    svc += '</div></section>' + cta_block()
    out["services.html"] = wrapdoc("SEO Services | Sami Ahmed", "AI-first SEO, local SEO, ecommerce SEO, technical SEO, content writing and website design by Sami Ahmed.", "services.html", svc)

    about = f'''<div class="pagehead"><div class="wrap"><h1>About <em class="g">Sami Ahmed</em></h1><p>SEO Strategist &amp; Business Growth Consultant | AI Search &amp; Agentic SEO Specialist</p></div></div>
<section style="padding-top:30px"><div class="wrap about"><div class="photo"><img src="{PHOTO}" alt="Sami Ahmed"></div><div>
<p>Most businesses think SEO is about getting a good ranking. I think about what matters for a business: being seen, getting good leads, and growing in a way that lasts.</p>
<p>I'm Sami Ahmed, an SEO Strategist and Growth Consultant helping brands grow through modern SEO, digital marketing and AI-powered search visibility. Since 2021, I have worked with businesses in different industries. I help them rank better, get leads from people who are truly interested, and build growth systems that do not rely only on paid ads.</p>
<p>People no longer search only on Google. They find businesses through ChatGPT, Gemini, Perplexity, AI Overviews, voice search and maps before they decide to buy. So my approach blends classic SEO with newer methods: SEO strategy, Semantic SEO, GEO, AEO, AI search visibility, local SEO, website optimization and full digital marketing growth strategy.</p>
<p>My goal is not only a good ranking. It is to make your business visible wherever people decide what to buy.</p>
<div class="cta"><a class="btn p" href="{wa_link("Hi Sami, I would like to talk about my website.")}" target="_blank" rel="noopener">Talk on WhatsApp</a><a class="btn o" href="{L("services.html")}">See services</a></div></div></div></section>
<section style="padding-top:0"><div class="wrap"><h2>My Work Is Built Around <em class="g">Three Priorities</em></h2><p class="sub"></p><div class="grid g3">
<div class="card"><div class="num">1</div><h3>Clear Strategy</h3><p>Knowing what will help the business grow.</p></div>
<div class="card"><div class="num">2</div><h3>Strong Execution</h3><p>Doing things consistently that have a big impact over time.</p></div>
<div class="card"><div class="num">3</div><h3>Real Outcomes</h3><p>More visitors to the website, more inquiries and more chances to earn.</p></div></div></div></section>
<div class="rule"></div>
<section><div class="wrap"><h2>Profile <em class="g">Details</em></h2><p class="sub">Location: Mymensingh, Bangladesh</p><div class="grid g4">
<div class="card"><h3 style="font-size:19px">Top Skills</h3><p>SEO Manager<br>Topical Authority<br>Semantic SEO</p></div>
<div class="card"><h3 style="font-size:19px">Languages</h3><p>English (Professional Working)<br>Hindi (Professional Working)<br>Bengali (Full Professional)</p></div>
<div class="card"><h3 style="font-size:19px">Certification</h3><p>HubSpot Academy AEO Fundamentals Certification</p></div>
<div class="card"><h3 style="font-size:19px">Education</h3><p>Dhaka Polytechnic Institute, Diploma of Education (February 2021 - January 2025)<br>University of Dhaka</p></div></div>
<div class="pf" style="margin-top:34px"><a class="btn o" href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a><a class="btn o" href="{PORTFOLIO}" target="_blank" rel="noopener">Portfolio</a><a class="btn o" href="{LINKTREE}" target="_blank" rel="noopener">Linktree</a><a class="btn o" href="mailto:{EMAIL}">{EMAIL}</a></div></div></section>'''
    out["about.html"] = wrapdoc("About Sami Ahmed | Best SEO Consultant and Data Driven SEO Expert", "Meet Sami Ahmed, an SEO specialist helping brands grow on Google and AI search.", "about.html", about)

    faq = f'<div class="pagehead"><div class="wrap"><h1>SEO, AEO &amp; GEO: <em class="g">Common Questions</em></h1><p>Clear answers about strategy, process, pricing and results.</p></div></div><section style="padding-top:30px"><div class="wrap"><div class="faq">{faq_html(FAQ)}</div></div></section>' + cta_block()
    out["faq.html"] = wrapdoc("SEO FAQs | Sami Ahmed", "Answers about SEO, AEO, GEO, pricing, timelines and results.", "faq.html", faq)

    quote = f'''<div class="pagehead"><div class="wrap"><h1>Request a <em class="g">Custom Quote</em></h1><p>Tell me about your business. I will reply on WhatsApp with a strategy and price.</p></div></div>
<section style="padding-top:30px"><div class="wrap"><form class="form" id="qf">
<label>Your name<input id="n" required placeholder="Your full name"></label>
<label>Website<input id="w" placeholder="https://yourwebsite.com"></label>
<label>What do you need?<select id="s"><option>SEO strategy and audit</option><option>Local SEO and Google Maps</option><option>AI search (AEO and GEO)</option><option>Ecommerce SEO</option><option>SEO content writing</option><option>Website design</option></select></label>
<label>Your country<input id="c" placeholder="USA, UK, Canada, Australia, UAE..."></label>
<label>Tell me about your goals<textarea id="m" rows="4" placeholder="What do you want to achieve?"></textarea></label>
<button class="btn p" type="submit">Send on WhatsApp</button>
<p class="note">This opens WhatsApp with your message ready to send. Or message +880 1897 750080 directly.</p></form></div></section>
<script>document.getElementById('qf').addEventListener('submit',function(e){{e.preventDefault();
var g=function(i){{return document.getElementById(i).value.trim()}};
var t="Hi Sami, I would like a quote.\\nName: "+g('n')+"\\nWebsite: "+g('w')+"\\nService: "+g('s')+"\\nCountry: "+g('c')+"\\nGoals: "+g('m');
var a=document.createElement('a');a.href="https://wa.me/{WA}?text="+encodeURIComponent(t);a.target="_blank";a.rel="noopener";document.body.appendChild(a);a.click();a.remove();}});</script>'''
    out["quote.html"] = wrapdoc("Request a Quote | Sami Ahmed", "Get a custom SEO strategy and pricing from Sami Ahmed.", "quote.html", quote)
    return out

# (page output is produced by build_site.py)

_S_EXPORT = _S
