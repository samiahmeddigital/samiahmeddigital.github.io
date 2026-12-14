import json, os, html
from PIL import Image
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RES = json.load(open(os.path.join(ROOT, "content", "results.json"), encoding="utf8"))
def e(x): return html.escape(x, quote=True)
_SZ = {}
def _size(p):
    if p not in _SZ:
        _SZ[p] = Image.open(os.path.join(ROOT, p)).size
    return _SZ[p]
G = [(g["id"], g["label"], g["heading"], g["lead"], g["slides"]) for g in RES["groups"]]

def _img(s, lazy=True):
    w, h = _size(s["image"])
    return f'<img src="{e(s["image"])}" width="{w}" height="{h}" alt="{e(s["alt"])}" loading="lazy" decoding="async">'

def slide(s):
    ch = "".join(f"<span>{e(c)}</span>" for c in s["chips"])
    return (f'<article class="dss"><figure>{_img(s)}</figure>'
            f'<div class="dsx"><small>{e(s["tag"])}</small><h3>{e(s["title"])}</h3><p>{e(s["text"])}</p><div class="rs-ch">{ch}</div></div></article>')
def groups_html(start_pad="0"):
    out = ""
    for gid, lbl, h2, lead, sl in G:
        out += (f'<section id="r-{gid}" style="padding-top:{start_pad}"><div class="wrap"><div class="lbl">{e(lbl)}</div><h2 class="h2">{h2}</h2><p class="lead">{e(lead)}</p>'
                f'<div class="dsl"><div class="dst">{"".join(slide(s) for s in sl)}</div><div class="dsn"><div class="dsd"></div><div class="dsa"><button type="button" class="dsp" aria-label="Previous slide">&larr;</button><button type="button" class="dsq" aria-label="Next slide">&rarr;</button></div></div></div></div></section>')
    return out

DSL_CSS = """
.dsl{margin-top:34px}
.dst{display:flex;align-items:flex-start;transition:height .4s;border:1px solid var(--line);background:rgba(255,255,255,.78);overflow-x:auto;scroll-snap-type:x mandatory;scrollbar-width:none;border-radius:30px;-webkit-overflow-scrolling:touch}
.dst::-webkit-scrollbar{display:none}
.dss{flex:0 0 100%;scroll-snap-align:start;box-sizing:border-box;display:grid;grid-template-columns:1.45fr 1fr;gap:36px;align-items:center;padding:26px}
.dss figure{margin:0;border-radius:20px;overflow:hidden;border:1px solid var(--line);background:#fff;box-shadow:0 22px 54px rgba(2,49,37,.16);display:flex;justify-content:center}
.dss img{display:block;width:100%;height:auto;max-height:480px;object-fit:contain}
.dsx small{display:block;font-size:13px;font-weight:700;letter-spacing:.12em;text-transform:uppercase;color:var(--ink);margin-bottom:10px}
.dsx h3{font-size:clamp(24px,2.6vw,36px);letter-spacing:-.03em;line-height:1.12;margin-bottom:14px}.dsx p{color:var(--mut);margin-bottom:18px;font-size:17px}
.dsn{display:flex;align-items:center;justify-content:space-between;margin-top:18px;gap:16px}
.dsd{display:flex;gap:8px;flex-wrap:wrap}.dsd i{width:10px;height:10px;border-radius:50%;background:rgba(2,49,37,.22);cursor:pointer;transition:.3s}.dsd i.on{width:30px;border-radius:6px;background:var(--ink)}
.dsa{display:flex;gap:10px}.dsa button{width:48px;height:48px;border-radius:50%;border:1px solid var(--line);background:#fff;font-size:20px;cursor:pointer;transition:.25s}.dsa button:hover{background:var(--ink);color:#fff}
@media(max-width:900px){.dst{border-radius:24px}.dss{grid-template-columns:1fr;gap:18px;padding:14px}.dss img{max-height:420px}.dsx h3{font-size:24px}.dsx p{font-size:16px}}
"""
DSL_JS = """<script>(function(){var L=document.querySelectorAll('.dsl');var rm=matchMedia('(prefers-reduced-motion:reduce)').matches;
[].forEach.call(L,function(d){var t=d.querySelector('.dst'),s=[].slice.call(t.children),n=s.length,dots=d.querySelector('.dsd'),i=0,hold=false,vis=false,tm;
for(var k=0;k<n;k++){var q=document.createElement('i');q.setAttribute('data-i',k);dots.appendChild(q)}
function w(){return t.clientWidth}
function fit(){t.style.height=s[i].offsetHeight+'px'}
function mark(){i=Math.round(t.scrollLeft/w());fit();[].forEach.call(dots.children,function(x,j){x.className=j===i?'on':''})}
function go(j){i=(j+n)%n;t.scrollTo({left:i*w(),behavior:'smooth'})}
t.addEventListener('scroll',function(){clearTimeout(tm);tm=setTimeout(mark,60)});mark();
d.querySelector('.dsp').addEventListener('click',function(){go(i-1);hold=true});
d.querySelector('.dsq').addEventListener('click',function(){go(i+1);hold=true});
dots.addEventListener('click',function(e){var x=e.target.getAttribute('data-i');if(x!==null){go(+x);hold=true}});
['mouseenter','touchstart','focusin'].forEach(function(ev){d.addEventListener(ev,function(){hold=true},{passive:true})});
d.addEventListener('mouseleave',function(){hold=false});
d.addEventListener('touchend',function(){setTimeout(function(){hold=false},6000)},{passive:true});
if('IntersectionObserver' in window){new IntersectionObserver(function(e){vis=e[0].isIntersecting}).observe(d)}else{vis=true}
if(!rm){setInterval(function(){if(vis&&!hold)go(i+1)},5200)}
window.addEventListener('resize',function(){t.scrollLeft=i*w();fit()});window.addEventListener('load',fit);});})();</script>"""

ALLS = [(lbl, s) for gid, lbl, h2, lead, sl in G for s in sl]
def pin_html():
    n = len(ALLS)
    sl = ""
    for lbl, s in ALLS:
        ch = "".join(f"<span>{e(c)}</span>" for c in s["chips"])
        sl += (f'<article class="pns"><figure>{_img(s)}</figure>'
               f'<div class="dsx"><em class="pg">{e(lbl)}</em><small>{e(s["tag"])}</small><h3>{e(s["title"])}</h3><p>{e(s["text"])}</p><div class="rs-ch">{ch}</div></div></article>')
    return (f'<section class="pin" id="results-slider" data-n="{n}" style="height:{n*42+100}vh;padding:0"><div class="pin-in"><div class="wrap">'
            f'<div class="pin-h"><div><div class="lbl">Proof</div><h2 class="h2">Every result, <em>one scroll</em></h2></div><div class="pin-c"><span class="pin-n">1</span> / {n}</div></div>'
            f'<div class="pin-v"><div class="pin-t">{sl}</div></div>'
            f'<div class="pin-b"><div class="pin-bar"><i></i></div><div class="dsa"><button type="button" class="pp" aria-label="Previous">&larr;</button><button type="button" class="pq" aria-label="Next">&rarr;</button></div></div>'
            f'</div></div></section>')

PIN_CSS = """
.pin{position:relative}.pin-in{position:sticky;top:0;padding-top:78px;box-sizing:border-box;height:100vh;height:100svh;display:flex;align-items:center;overflow:hidden}
.pin-in .wrap{width:100%}
.pin-h{display:flex;justify-content:space-between;align-items:flex-end;gap:20px;margin-bottom:16px}.pin-h .h2{font-size:clamp(28px,3.6vw,52px);margin:0}.pin-h .lbl{margin-bottom:8px}
.pin-c{font-family:var(--disp);font-size:clamp(22px,2.6vw,34px);color:var(--ink);white-space:nowrap}.pin-c .pin-n{background:var(--lime);padding:0 .3em;border-radius:8px}
.pin-v{overflow:hidden;transition:height .5s;border:1px solid var(--line);border-radius:30px;background:rgba(255,255,255,.8)}
.pin-t{display:flex;align-items:flex-start;transition:transform .7s cubic-bezier(.65,0,.25,1)}
.pns{flex:0 0 100%;box-sizing:border-box;display:grid;grid-template-columns:1.5fr 1fr;gap:34px;align-items:center;padding:22px 26px}
.pns figure{margin:0;border-radius:18px;overflow:hidden;border:1px solid var(--line);background:#fff;box-shadow:0 20px 50px rgba(2,49,37,.16);display:flex;justify-content:center}
.pns img{display:block;width:100%;height:auto;max-height:calc(100vh - 300px);max-height:calc(100svh - 300px);min-height:200px;object-fit:contain}
.pns .pg{display:inline-block;font-style:normal;font-size:12px;font-weight:700;letter-spacing:.08em;text-transform:uppercase;background:var(--lime);color:#023125;padding:5px 12px;border-radius:99px;margin-bottom:10px}
.pns .dsx h3{font-size:clamp(22px,2.4vw,34px)}.pns .dsx p{font-size:16px;margin-bottom:14px}
.pin-b{display:flex;align-items:center;gap:20px;margin-top:14px}.pin-bar{flex:1;height:6px;border-radius:6px;background:rgba(2,49,37,.14);overflow:hidden}.pin-bar i{display:block;height:100%;width:0;background:var(--ink);border-radius:6px;transition:width .3s}
@media(max-width:900px){.pin-in{padding-top:70px}.pns .pg{font-size:11px;padding:4px 10px;margin-bottom:6px}.pin-h{margin-bottom:10px}.pin-h .lbl{display:none}.pin-v{border-radius:22px}.pns{grid-template-columns:1fr;gap:12px;padding:12px}.pns img{max-height:calc(100svh - 470px);min-height:140px}.pns .dsx p{font-size:14.5px;margin-bottom:10px;display:-webkit-box;-webkit-line-clamp:4;-webkit-box-orient:vertical;overflow:hidden}.pns .dsx h3{font-size:20px;margin-bottom:8px}.pns .dsx small{display:none}.dsa button{width:42px;height:42px}}
"""
PIN_JS = """<script>(function(){var P=document.getElementById('results-slider');if(!P)return;var n=+P.getAttribute('data-n'),t=P.querySelector('.pin-t'),no=P.querySelector('.pin-n'),bar=P.querySelector('.pin-bar i'),cur=-1;
function top(){return P.getBoundingClientRect().top+window.pageYOffset}
function upd(){var r=P.getBoundingClientRect(),span=P.offsetHeight-window.innerHeight,p=Math.min(1,Math.max(0,-r.top/span)),i=Math.min(n-1,Math.floor(p*n));bar.style.width=(p*100)+'%';if(i!==cur){cur=i;t.style.transform='translateX(-'+(i*100)+'%)';no.textContent=i+1;fit()}}
function fit(){var v=P.querySelector('.pin-v'),a=t.children[cur];if(a)v.style.height=a.offsetHeight+'px'}
function jump(i){i=Math.max(0,Math.min(n-1,i));var span=P.offsetHeight-window.innerHeight;window.scrollTo({top:top()+(i+.5)/n*span,behavior:'smooth'})}
window.addEventListener('scroll',upd,{passive:true});window.addEventListener('resize',function(){fit();upd()});window.addEventListener('load',fit);upd();
P.querySelector('.pp').addEventListener('click',function(){jump(cur-1)});P.querySelector('.pq').addEventListener('click',function(){jump(cur+1)});})();</script>"""
