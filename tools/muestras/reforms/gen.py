import json, os, shutil, sys
from urllib.parse import quote

BASE = os.path.dirname(os.path.abspath(__file__))
ICONS = json.load(open(os.path.join(BASE, '..', 'randy', 'icons.json')))


def ic(name, cls='ic'):
    return f'<svg class="{cls}" viewBox="0 0 24 24">{ICONS[name]}</svg>'


CSS = """
:root{--ink:%(ink)s;--dark:%(dark)s;--text:%(text)s;--soft:%(soft)s;--acc:%(acc)s;--acc2:%(acc2)s;--tint:%(tint)s;
--cream:%(cream)s;--line:%(line)s;--wa:#1faa59;--r:22px;--head:%(headf)s;--body:%(bodyf)s}
*{box-sizing:border-box;margin:0;padding:0}
html{scroll-behavior:smooth}
body{font:400 16px/1.65 var(--body);color:var(--text);background:#fff;overflow-x:hidden;-webkit-font-smoothing:antialiased}
img{display:block;max-width:100%%}
a{color:inherit;text-decoration:none}
.ic{fill:none;stroke:currentColor;stroke-width:1.5}
.w{max-width:1180px;margin:0 auto;padding:0 24px}
h1,h2,h3{font-family:var(--head);color:var(--ink);font-weight:600;letter-spacing:-.04em;line-height:1.04}
h2{font-size:clamp(34px,4.6vw,56px)}
h2 em,h1 em{font-style:normal;color:var(--acc)}
.dark h2 em,.hero h1 em,.ct h2 em{color:var(--acc2)}
.btn{display:inline-flex;align-items:center;gap:12px;font:600 16px/1 var(--head);letter-spacing:-.01em;border-radius:12px;padding:17px 20px 17px 24px;transition:transform .2s}
.btn i{width:24px;height:24px;border-radius:50%%;display:grid;place-items:center;background:rgba(255,255,255,.22);font-style:normal}
.btn i svg{width:12px;height:12px;stroke:currentColor;stroke-width:2.4;fill:none}
.btn:hover{transform:translateY(-2px)}
.b-pri{background:var(--acc);color:#fff;box-shadow:0 14px 30px -14px var(--acc)}
.b-wa{background:var(--wa);color:#fff;box-shadow:0 14px 30px -12px rgba(31,170,89,.7)}
.b-out{border:1.5px solid var(--acc);color:var(--acc);background:#fff}
.b-out i{background:var(--acc);color:#fff}
.b-ghost{border:1.5px solid rgba(255,255,255,.55);color:#fff}
.wa-ic{width:20px;height:20px;fill:currentColor}
.hero-wrap{padding:20px 20px 0}
.hero{position:relative;border-radius:28px;overflow:hidden;background:var(--dark);color:#fff;padding:0 0 300px;isolation:isolate}
.hero:before{content:"";position:absolute;inset:0;background:url(img/%(herobg)s.jpg) center/cover;z-index:-2;transform:scale(1.04)}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,%(ov1)s 0%%,%(ov2)s 55%%,%(ov1)s 100%%);z-index:-1}
.nav{display:flex;align-items:center;justify-content:space-between;padding:26px 36px;gap:20px}
.logo{display:flex;align-items:center;gap:12px}
.logo .mk{width:40px;height:40px;border-radius:11px;background:var(--acc);display:grid;place-items:center;color:#fff;flex:none}
.logo .mk svg{width:24px;height:24px}
.logo strong{font:700 21px/1 var(--head);letter-spacing:.01em;color:#fff}
.logo small{display:block;font:600 9.5px/1 var(--body);letter-spacing:.16em;color:var(--acc2);margin-top:6px}
.links{display:flex;gap:30px;font:500 15px var(--head);color:rgba(255,255,255,.82)}
.links a:hover{color:#fff}
.nav .btn{padding:12px 18px;font-size:14.5px;border-radius:10px}
.hero-t{text-align:center;padding:64px 24px 0;max-width:980px;margin:0 auto}
.tag{display:inline-flex;align-items:center;gap:8px;font:600 13px var(--head);letter-spacing:.02em;color:#fff;border:1px solid rgba(255,255,255,.25);background:rgba(255,255,255,.06);padding:8px 14px;border-radius:99px;margin-bottom:26px}
.tag:before{content:"";width:7px;height:7px;border-radius:50%%;background:var(--acc2);box-shadow:0 0 0 4px rgba(255,255,255,.15)}
.hero h1{color:#fff;font-size:clamp(42px,6.6vw,88px)}
.hero p{color:rgba(255,255,255,.8);font-size:19px;max-width:600px;margin:24px auto 0}
.inset{position:relative;max-width:900px;margin:-260px auto 0;padding:0 24px;z-index:2}
.inset .fr{border-radius:26px;overflow:hidden;border:6px solid #fff;box-shadow:0 40px 80px -40px rgba(0,0,0,.6);aspect-ratio:16/8.6}
.inset img{width:100%%;height:100%%;object-fit:cover}
.chip{position:absolute;background:#fff;border-radius:16px;box-shadow:0 20px 40px -18px rgba(0,0,0,.45);padding:14px 18px;display:flex;align-items:center;gap:12px;font:600 14px/1.25 var(--head);color:var(--ink);letter-spacing:-.01em}
.chip .n{font:700 30px/1 var(--head);color:var(--acc);letter-spacing:-.04em}
.chip.l{left:-6px;bottom:44px}.chip.r{right:-6px;top:40px}
.chip .dot{width:38px;height:38px;border-radius:12px;background:var(--tint);display:grid;place-items:center;color:var(--acc)}
.chip .dot svg{width:21px;height:21px}
.hero-cta{display:flex;justify-content:center;gap:12px;flex-wrap:wrap;margin:40px auto 0}
section{padding:120px 0}
.eyebrow{display:block;font:600 13px var(--head);letter-spacing:.12em;text-transform:uppercase;color:var(--acc);margin-bottom:16px}
.c{text-align:center;margin-left:auto;margin-right:auto;max-width:780px}
.quad{display:grid;grid-template-columns:1fr 1fr;gap:14px;max-width:1040px;margin:0 auto}
.q{border-radius:var(--r);padding:34px 32px 30px;min-height:230px;display:flex;flex-direction:column;justify-content:space-between;gap:40px}
.q.l{background:var(--cream)}.q.l .ic{color:var(--acc)}
.q.d{background:var(--dark);color:%(dtext)s}.q.d h3{color:#fff}.q.d .ic{color:var(--acc2)}
.q .ic{width:32px;height:32px}
.q h3{font-size:27px;margin-bottom:10px}
.q p{font-size:15.5px;max-width:40ch}
.stmt{position:relative;padding:40px 0 20px}
.stmt .side{position:absolute;top:30px;width:200px;aspect-ratio:3/3.6;border-radius:22px;overflow:hidden}
.stmt .side img{width:100%%;height:100%%;object-fit:cover}
.stmt .s1{left:-40px}.stmt .s2{right:-40px;top:120px}
.stmt h2{max-width:780px;margin:0 auto;text-align:center}
.stmt p{max-width:600px;margin:26px auto 0;text-align:center;font-size:18px}
.stmt p b{color:var(--ink);font-weight:600}
.row{display:grid;grid-template-columns:1fr 1fr;gap:80px;align-items:center;padding:60px 0}
.row .ph{position:relative}
.row .ph .im{border-radius:26px;overflow:hidden;aspect-ratio:4/3.5}
.row .ph img{width:100%%;height:100%%;object-fit:cover}
.row .cap{font-size:12.5px;color:var(--soft);margin-top:12px}
.row h2{font-size:clamp(34px,4vw,50px);margin-bottom:22px}
.row p{font-size:17px;margin-bottom:28px;max-width:46ch}
.row.rev .ph{order:2}
.pill{position:absolute;background:#fff;border-radius:18px;box-shadow:0 24px 48px -20px rgba(0,0,0,.45);padding:16px 18px;font:600 15px/1.3 var(--head);color:var(--ink);display:flex;gap:12px;align-items:center;letter-spacing:-.01em;max-width:260px}
.pill small{display:block;font:500 13px var(--body);color:var(--soft);letter-spacing:0}
.pill .dot{flex:none;width:42px;height:42px;border-radius:12px;background:var(--dark);display:grid;place-items:center;color:var(--acc2)}
.pill .dot svg{width:22px;height:22px}
.p-bl{left:-34px;bottom:34px}.p-tr{right:-30px;top:34px}
.list{list-style:none;display:grid;gap:12px;margin:-6px 0 32px}
.list li{display:flex;gap:12px;color:var(--ink);font-weight:500}
.list li svg{flex:none;width:22px;height:22px;color:var(--acc);margin-top:2px}
.sv{background:var(--cream)}
.svg{display:grid;grid-template-columns:repeat(3,1fr);gap:14px;margin-top:56px}
.sc{position:relative;border-radius:20px;overflow:hidden;aspect-ratio:4/4.2;isolation:isolate;color:#fff}
.sc img{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover;z-index:-2;transition:transform .7s}
.sc:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,0) 38%%,%(ov1)s);z-index:-1}
.sc:hover img{transform:scale(1.06)}
.sc .t{position:absolute;left:22px;right:22px;bottom:22px}
.sc .t svg{width:30px;height:30px;color:var(--acc2);margin-bottom:12px}
.sc h3{color:#fff;font-size:23px;letter-spacing:-.03em;margin-bottom:6px}
.sc p{font-size:14px;line-height:1.45;color:rgba(255,255,255,.82)}
.ic-card{background:#fff;border-radius:22px;padding:32px 28px 30px;border:1px solid var(--line)}
.ic-card .bx{width:56px;height:56px;border-radius:16px;background:var(--tint);color:var(--acc);display:grid;place-items:center;margin-bottom:34px}
.ic-card .bx svg{width:28px;height:28px}
.ic-card h3{font-size:24px;margin-bottom:10px}
.ic-card p{font-size:15px}
.ic-card.dk2{background:var(--dark);border-color:var(--dark);color:%(dtext)s}.ic-card.dk2 h3{color:#fff}.ic-card.dk2 .bx{background:rgba(255,255,255,.08);color:var(--acc2)}
.also{margin-top:30px;text-align:center;font-size:15px}
.also b{color:var(--ink);font-weight:600}
.why3{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:56px}
.wc{border:1.5px solid var(--acc);border-radius:24px;padding:34px 30px 32px}
.wc svg{width:34px;height:34px;color:var(--acc);margin-bottom:28px}
.wc h3{font-size:27px;margin-bottom:14px}
.wc p{font-size:15.5px}
.band{padding:70px 0 110px}
.dk{position:relative;background:var(--dark);border-radius:28px;display:grid;grid-template-columns:420px 1fr;gap:60px;padding:0 60px 0 0;align-items:center}
.dk .ph{margin:-70px 0 -40px 60px;border-radius:24px;overflow:hidden;aspect-ratio:3/3.7;box-shadow:0 40px 80px -30px rgba(0,0,0,.6)}
.dk .ph img{width:100%%;height:100%%;object-fit:cover}
.dk .tx{padding:70px 0}
.dk h2{color:#fff;margin-bottom:22px}
.dk p{color:%(dtext)s;font-size:17px;max-width:52ch}
.stats{display:grid;grid-template-columns:repeat(3,auto);justify-content:start;gap:48px;margin-top:40px}
.stats b{display:flex;align-items:center;gap:8px;font:600 44px/1 var(--head);letter-spacing:-.04em;color:var(--acc2);margin-bottom:8px}
.stats b svg{width:30px;height:30px}
.stats span{font-size:14.5px;color:%(dtext)s;line-height:1.35;display:block}
.steps{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:56px}
.st{background:var(--cream);border-radius:24px;padding:30px}
.st .k{display:inline-grid;place-items:center;width:48px;height:48px;border-radius:14px;background:var(--dark);color:var(--acc2);margin-bottom:46px}
.st .k svg{width:24px;height:24px}
.st h3{font-size:25px;margin-bottom:10px}
.st p{font-size:15.5px}
.gal{display:grid;grid-template-columns:repeat(4,1fr);grid-auto-rows:220px;gap:14px;margin-top:56px}
.gal div{border-radius:18px;overflow:hidden}
.gal img{width:100%%;height:100%%;object-fit:cover;transition:transform .7s}
.gal div:hover img{transform:scale(1.05)}
.gal .t2{grid-row:span 2}.gal .w2{grid-column:span 2}
.note{margin-top:16px;text-align:center;font-size:13.5px;color:var(--soft)}
.faq{max-width:840px;margin:56px auto 0}
details{border:1px solid var(--line);border-radius:18px;padding:22px 26px;margin-bottom:12px;background:#fff}
details[open]{background:var(--cream);border-color:transparent}
summary{cursor:pointer;list-style:none;display:flex;justify-content:space-between;align-items:center;gap:20px;font:600 19px/1.3 var(--head);letter-spacing:-.02em;color:var(--ink)}
summary::-webkit-details-marker{display:none}
summary i{flex:none;width:32px;height:32px;border-radius:50%%;background:var(--dark);display:grid;place-items:center;transition:transform .25s}
summary i svg{width:12px;height:12px;stroke:#fff;stroke-width:2.6;fill:none}
details[open] summary i{transform:rotate(45deg);background:var(--acc)}
details p{margin-top:12px;font-size:16px;max-width:66ch}
.cta{padding:40px 0 120px}
.ct{position:relative;border-radius:28px;overflow:hidden;color:#fff;text-align:center;padding:110px 24px;isolation:isolate}
.ct:before{content:"";position:absolute;inset:0;background:url(img/%(ctabg)s.jpg) center/cover;z-index:-2}
.ct:after{content:"";position:absolute;inset:0;background:%(ov1)s;z-index:-1}
.ct h2{color:#fff;max-width:760px;margin:0 auto}
.ct p{color:rgba(255,255,255,.8);font-size:18px;max-width:520px;margin:22px auto 36px}
.ct .bt{display:flex;gap:12px;justify-content:center;flex-wrap:wrap}
footer{background:var(--cream);padding:80px 0 34px}
.fg{display:grid;grid-template-columns:1.4fr 1fr 1fr 1.2fr;gap:40px;padding-bottom:50px;border-bottom:1px solid var(--line)}
footer .logo strong{color:var(--ink)}footer .logo small{color:var(--acc)}
footer h4{font:600 15px var(--head);color:var(--ink);margin-bottom:16px}
footer ul{list-style:none;display:grid;gap:10px;font-size:15px}
footer li{display:flex;gap:10px;align-items:flex-start}
footer li svg{flex:none;width:19px;height:19px;color:var(--acc);margin-top:3px}
footer a:hover{color:var(--acc)}
.fsub{margin-top:18px;font:600 20px/1.3 var(--head);color:var(--ink);letter-spacing:-.03em;max-width:18ch}
.fb{display:flex;justify-content:space-between;gap:16px;flex-wrap:wrap;padding-top:26px;font-size:13.5px;color:var(--soft)}
.map{border-radius:18px;overflow:hidden;height:180px;margin-top:14px}
.map iframe{width:100%%;height:100%%;border:0}
.float{position:fixed;right:20px;bottom:20px;z-index:30;width:60px;height:60px;border-radius:50%%;background:var(--wa);display:grid;place-items:center;box-shadow:0 14px 30px -8px rgba(31,170,89,.6)}
.float svg{width:30px;height:30px;fill:#fff}
@media(max-width:1040px){
  .links{display:none}
  .svg{grid-template-columns:repeat(2,1fr)}
  .stmt .side{display:none}
  .dk{grid-template-columns:1fr;padding:0 32px 40px}
  .dk .ph{margin:-60px 0 0;max-width:420px}
  .dk .tx{padding:10px 0 0}
  .fg{grid-template-columns:1fr 1fr}
}
@media(max-width:820px){
  section{padding:84px 0}
  .hero-wrap{padding:10px 10px 0}
  .hero{padding-bottom:180px;border-radius:22px}
  .nav{padding:18px}
  .nav .btn span{display:none}.nav .btn{padding:11px}
  .logo strong{font-size:17px}.logo small{font-size:8px;letter-spacing:.12em}.logo .mk{width:36px;height:36px}
  .hero-t{padding-top:36px}
  .hero p{font-size:17px}
  .inset{margin-top:-150px;padding:0 16px}
  .inset .fr{aspect-ratio:4/3.2;border-width:4px}
  .chip{padding:10px 12px;font-size:12.5px}.chip .n{font-size:24px}
  .chip.l{left:4px;bottom:-24px}.chip.r{display:none}
  .hero-cta{margin-top:52px;padding:0 16px}.hero-cta .btn{width:100%%;justify-content:center}
  .quad,.row,.why3,.steps{grid-template-columns:1fr}
  .row{gap:36px;padding:40px 0}.row.rev .ph{order:0}
  .pill{padding:12px 14px;font-size:14px}.pill .dot{width:36px;height:36px}
  .p-bl{left:8px;bottom:-22px}.p-tr{right:8px;top:-20px}
  .row .cap{margin-top:34px}
  .q{min-height:0;gap:28px}
  .gal{grid-template-columns:repeat(2,1fr);grid-auto-rows:160px}.gal .w2,.gal .t2{grid-column:auto;grid-row:auto}.gal div:first-child{grid-column:span 2;grid-row:span 1}.gal div:last-child:nth-child(even){grid-column:span 2}
  .stats{grid-template-columns:repeat(2,auto);gap:22px 34px}.stats b{font-size:34px}
  .band{padding:70px 0 60px}
  .ct{padding:80px 22px}
}
@media(max-width:520px){
  .w{padding:0 18px}
  .svg{grid-template-columns:1fr;gap:12px}.sc{aspect-ratio:4/3}
  .tag{font-size:12px}
  .fg{grid-template-columns:1fr}
}
"""

SPRITE = """<svg width="0" height="0" style="position:absolute" aria-hidden="true">
<symbol id="wa" viewBox="0 0 24 24"><path d="M17.5 14.4c-.3-.1-1.7-.8-2-.9-.3-.1-.5-.1-.7.1-.2.3-.8.9-.9 1.1-.2.2-.3.2-.6.1-.3-.1-1.2-.5-2.3-1.4-.9-.8-1.4-1.7-1.6-2-.2-.3 0-.5.1-.6l.4-.5c.2-.2.2-.3.3-.5.1-.2 0-.4 0-.5l-.9-2.2c-.2-.6-.5-.5-.7-.5h-.6c-.2 0-.5.1-.8.4-.3.3-1 1-1 2.5s1.1 2.9 1.2 3.1c.1.2 2.1 3.2 5.1 4.5.7.3 1.3.5 1.7.6.7.2 1.4.2 1.9.1.6-.1 1.7-.7 2-1.4.2-.7.2-1.2.2-1.4-.1-.1-.3-.2-.6-.3zM12 21.8c-1.8 0-3.5-.5-5-1.4l-.4-.2-3.7 1 1-3.6-.2-.4C2.7 15.7 2.2 13.9 2.2 12 2.2 6.6 6.6 2.2 12 2.2c2.6 0 5.1 1 6.9 2.9 1.8 1.8 2.9 4.3 2.9 6.9 0 5.4-4.4 9.8-9.8 9.8zm8.4-18.2C18.1 1.3 15.2.1 12 .1 5.5.1.2 5.4.2 11.9c0 2.1.5 4.1 1.6 5.9L.1 24l6.3-1.7c1.7.9 3.7 1.4 5.6 1.4 6.5 0 11.8-5.3 11.8-11.8 0-3.2-1.2-6.1-3.4-8.3z"/></symbol>
<symbol id="ar" viewBox="0 0 12 12"><path d="M3 9L9 3M4 3h5v5"/></symbol>
<symbol id="pl" viewBox="0 0 12 12"><path d="M6 1v10M1 6h10"/></symbol>
</svg>"""


def page(c):
    wa = lambda txt: f"https://wa.me/{c['wa']}?text={quote(txt)}"
    WA = wa('Hola, quiero pedir presupuesto')
    arr = '<i><svg><use href="#ar"/></svg></i>'
    waic = '<svg class="wa-ic"><use href="#wa"/></svg>'
    logo = f'<a class="logo" href="#"><span class="mk">{ic(c["logo_ic"])}</span><span><strong>{c["logo"]}</strong><small>{c["logo_sub"]}</small></span></a>'
    links = ''.join(f'<a href="#{h}">{t}</a>' for h, t in c['links'])
    quad = ''.join(f'<div class="q {k}">{ic(i)}<div><h3>{h}</h3><p>{p}</p></div></div>' for k, i, h, p in c['quad'])
    rows = ''
    for n, r in enumerate(c['rows']):
        lis = ''.join(f'<li>{ic("check")}{x}</li>' for x in r['list'])
        cap = f'<p class="cap">{r["cap"]}</p>' if r.get('cap') else ''
        btn = 'b-pri' if n == 0 else 'b-out'
        rows += f'''<div class="row{' rev' if n % 2 else ''}"{f' id="{r["id"]}"' if r.get('id') else ''}>
    <div class="ph"><div class="im"><img src="img/{r['img']}.jpg" alt="{r['alt']}" loading="lazy"></div>
      <div class="pill {'p-tr' if (n % 2 or r.get('cap')) else 'p-bl'}"><span class="dot">{ic(r['pill_ic'])}</span><span>{r['pill']}<small>{r['pill_s']}</small></span></div>{cap}</div>
    <div><span class="eyebrow">{r['eye']}</span><h2>{r['h']}</h2>
      <p>{r['p']}</p>
      <ul class="list">{lis}</ul>
      <a class="btn {btn}" href="{wa(r['wa'])}" target="_blank" rel="noopener">{r['btn']}{arr}</a></div>
  </div>'''
    if c['svc_mode'] == 'photo':
        svc = ''.join(f'<a class="sc" href="#contacto"><img src="img/{im}.jpg" alt="" loading="lazy"><div class="t">{ic(i)}<h3>{h}</h3><p>{p}</p></div></a>' for im, i, h, p in c['svc'])
    else:
        svc = ''.join(f'<div class="ic-card{" dk2" if n in (1, 3) else ""}"><span class="bx">{ic(i)}</span><h3>{h}</h3><p>{p}</p></div>' for n, (i, h, p) in enumerate(c['svc']))
    why = ''.join(f'<div class="wc">{ic(i)}<h3>{h}</h3><p>{p}</p></div>' for i, h, p in c['why'])
    stats = ''.join(f'<div><b>{b}</b><span>{s}</span></div>' for b, s in c['stats'])
    steps = ''.join(f'<div class="st"><span class="k">{ic(i)}</span><h3>{h}</h3><p>{p}</p></div>' for i, h, p in c['steps'])
    gal = ''.join(f'<div class="{k}"><img src="img/{im}.jpg" alt="{a}" loading="lazy"></div>' for k, im, a in c['gal'])
    faq = ''.join(f'<details{" open" if n == 0 else ""}><summary>{q}<i><svg><use href="#pl"/></svg></i></summary><p>{a}</p></details>' for n, (q, a) in enumerate(c['faq']))
    side = ''.join(f'<div class="side s{n+1}"><img src="img/{im}.jpg" alt="" loading="lazy"></div>' for n, im in enumerate(c['side']))
    chip_r = f'<div class="chip r"><span class="dot">{ic(c["chip_r"][0])}</span>{c["chip_r"][1]}</div>'
    css = CSS % c['pal']
    return f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{c['title']}</title>
<meta name="description" content="{c['desc']}">
<meta name="robots" content="noindex">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="{c['fonts']}" rel="stylesheet">
<style>{css}</style>
</head>
<body>
{SPRITE}
<div class="hero-wrap"><div class="hero">
  <div class="nav">
    {logo}
    <nav class="links">{links}</nav>
    <a class="btn b-wa" href="{WA}" target="_blank" rel="noopener">{waic}<span>Pedir presupuesto</span></a>
  </div>
  <div class="hero-t">
    <span class="tag">{c['tag']}</span>
    <h1>{c['h1']}</h1>
    <p>{c['lead']}</p>
  </div>
</div></div>
<div class="inset">
  <div class="fr"><img src="img/{c['inset']}.jpg" alt="{c['inset_alt']}"></div>
  <div class="chip l">{c['chip_l']}</div>
  {chip_r}
</div>
<div class="hero-cta">
  <a class="btn b-out" href="#trabajos">Ver trabajos{arr}</a>
  <a class="btn b-wa" href="{WA}" target="_blank" rel="noopener">{waic}Pedir presupuesto por WhatsApp</a>
</div>

<section style="padding-bottom:60px"><div class="w"><div class="quad">{quad}</div></div></section>

<section class="stmt" id="empresa"><div class="w" style="position:relative">
  {side}
  <h2>{c['stmt_h']}</h2>
  <p>{c['stmt_p']}</p>
</div></section>

<section style="padding-top:60px;padding-bottom:40px"><div class="w">
  {rows}
</div></section>

<section class="sv" id="servicios"><div class="w">
  <span class="eyebrow" style="text-align:center">Servicios</span>
  <h2 class="c" style="text-align:center">{c['svc_h']}</h2>
  <div class="svg">{svc}</div>
  <p class="also">{c['also']}</p>
</div></section>

<section><div class="w">
  <h2 class="c" style="text-align:center">{c['why_h']}</h2>
  <div class="why3">{why}</div>
</div></section>

<div class="band"><div class="w">
  <div class="dk dark">
    <div class="ph"><img src="img/{c['band_img']}.jpg" alt="" loading="lazy"></div>
    <div class="tx">
      <h2>{c['band_h']}</h2>
      <p>{c['band_p']}</p>
      <div class="stats">{stats}</div>
    </div>
  </div>
</div></div>

<section style="padding-top:0"><div class="w">
  <span class="eyebrow" style="text-align:center">Cómo trabajamos</span>
  <h2 class="c" style="text-align:center">{c['steps_h']}</h2>
  <div class="steps">{steps}</div>
</div></section>

<section id="trabajos" style="padding-top:0"><div class="w">
  <span class="eyebrow" style="text-align:center">Trabajos</span>
  <h2 class="c" style="text-align:center">Algunos de nuestros <em>trabajos</em></h2>
  <div class="gal">{gal}</div>
  <p class="note">Fotos de muestra. En tu web irían las fotos de tus obras.</p>
</div></section>

<section id="faq" style="padding-top:0"><div class="w">
  <h2 class="c" style="text-align:center">Lo que más <em>nos preguntan</em></h2>
  <div class="faq">{faq}</div>
</div></section>

<section class="cta" id="contacto"><div class="w"><div class="ct">
  <h2>{c['cta_h']}</h2>
  <p>{c['cta_p']}</p>
  <div class="bt">
    <a class="btn b-wa" href="{WA}" target="_blank" rel="noopener">{waic}Escribir por WhatsApp</a>
    <a class="btn b-ghost" href="tel:+{c['wa']}">Llamar al {c['phone']}</a>
  </div>
</div></div></section>

<footer><div class="w">
  <div class="fg">
    <div>{logo}<p class="fsub">{c['fsub']}</p></div>
    <div><h4>Páginas</h4><ul>{''.join(f'<li><a href="#{h}">{t}</a></li>' for h, t in c['links'])}</ul></div>
    <div><h4>Contacto</h4><ul><li>{ic('chat')}<a href="{WA}" target="_blank" rel="noopener">WhatsApp</a></li><li>{ic('phone')}<a href="tel:+{c['wa']}">{c['phone']}</a></li></ul></div>
    <div><h4>Dónde estamos</h4><ul><li>{ic('map')}<span>{c['addr']}</span></li></ul>
      <div class="map"><iframe title="Mapa" loading="lazy" src="https://maps.google.com/maps?q={quote(c['mapq'])}&z=15&output=embed"></iframe></div></div>
  </div>
  <div class="fb"><span>© 2026 {c['legal']}</span><span>Aviso legal · Privacidad · Cookies</span></div>
</div></footer>

<a class="float" href="{WA}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp"><svg><use href="#wa"/></svg></a>
</body>
</html>
'''


def build(c, out):
    os.makedirs(os.path.join(out, 'img'), exist_ok=True)
    used = set()
    html = page(c)
    import re
    for m in re.findall(r'img/([a-z0-9]+)\.jpg', html):
        used.add(m)
    for u in used:
        shutil.copy(os.path.join(BASE, 'opt', u + '.jpg'), os.path.join(out, 'img', u + '.jpg'))
    open(os.path.join(out, 'index.html'), 'w').write(html)
    print(out, sorted(used))


if __name__ == '__main__':
    sys.path.insert(0, BASE)
    from sites import SITES
    for k, c in SITES.items():
        build(c, os.path.join(BASE, 'site_' + k))
