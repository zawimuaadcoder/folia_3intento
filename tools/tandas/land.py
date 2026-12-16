import json,base64,html
S={
'reformas':dict(img='reformas',acc='#e0782b',h='Reformas que se notan desde el primer día',sv=[('Reformas integrales','Pisos y casas completas, de principio a fin.'),('Cocinas y baños','Cambio de alicatado, platos de ducha y muebles.'),('Albañilería','Tabiques, suelos, enlucidos y pequeñas obras.'),('Pintura y acabados','Paredes lisas, techos y remates.')],g=['reformas','bano','pintura']),
'pintura':dict(img='pintura',acc='#2f7de1',h='Pintura limpia, rápida y sin sorpresas',sv=[('Pisos y casas','Paredes y techos con protección de muebles y suelos.'),('Quitar gotelé','Paredes lisas listas para pintar.'),('Fachadas y comunidades','Exteriores, portales y escaleras.'),('Locales','Pintamos fuera de horario si hace falta.')],g=['pintura','reformas','bano']),
'electricista':dict(img='electricista',acc='#f2b01e',h='Tu electricista de confianza',sv=[('Averías','Saltan los plomos o no hay luz, vamos a mirarlo.'),('Cuadros eléctricos','Cambio y puesta al día del cuadro.'),('Instalaciones nuevas','Reformas, locales y viviendas.'),('Iluminación','Puntos de luz, LED y enchufes.')],g=['electricista','reformas','bano']),
'mudanzas':dict(img='mudanzas',acc='#18a37a',h='Tu mudanza sin estrés',sv=[('Mudanzas','Pisos, casas y oficinas, con embalaje.'),('Portes','Muebles y electrodomésticos sueltos.'),('Vaciados','Pisos, trasteros y locales.'),('Montaje','Desmontamos y montamos tus muebles.')],g=['mudanzas']),
'jardineria':dict(img='jardineria',acc='#3f9b3a',h='Tu jardín, siempre a punto',sv=[('Mantenimiento','Corte de césped, setos y limpieza.'),('Poda','Árboles y arbustos con seguridad.'),('Diseño de jardines','Plantas, riego y césped nuevo.'),('Limpieza de parcelas','Desbroce y retirada de restos.')],g=['jardineria']),
'carpinteria':dict(img='carpinteria',acc='#b5733a',h='Carpintería a medida, hecha a mano',sv=[('Muebles a medida','Armarios, estanterías y vestidores.'),('Puertas','Interior y exterior, cambio y ajuste.'),('Cocinas','Muebles de cocina y encimeras.'),('Reparaciones','Ajustes, bisagras y restauración.')],g=['carpinteria']),
'fontaneria':dict(img='bano',acc='#1f8fd0',h='Tu fontanero de confianza',sv=[('Averías y fugas','Goteos, atascos y tuberías rotas.'),('Baños','Platos de ducha, sanitarios y grifería.'),('Calentadores y termos','Instalación y cambio.'),('Instalaciones','Agua y desagües en pisos y locales.')],g=['bano','reformas']),
'ventanas':dict(img='ventanas',acc='#1f8fd0',h='Ventanas que aíslan de verdad',sv=[('Ventanas de PVC','Menos ruido y menos frío en casa.'),('Aluminio','Correderas y abatibles a medida.'),('Cerramientos','Terrazas y balcones cerrados.'),('Puertas','Entrada, balconeras y correderas.')],g=['ventanas']),
}
def b64(n): return 'data:image/jpeg;base64,'+base64.b64encode(open(f'img/{n}.jpg','rb').read()).decode()
T='''<!doctype html><html lang=es><head><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1">
<link href="https://fonts.googleapis.com/css2?family=Manrope:wght@500;700;800&display=swap" rel=stylesheet>
<style>
*{box-sizing:border-box;margin:0}body{font:16px/1.5 Manrope,sans-serif;background:#f5f3ef;color:#15171c}
nav{display:flex;justify-content:space-between;align-items:center;padding:16px 18px;background:#fff}
.lg{font-weight:800;font-size:17px;line-height:1.15;max-width:230px}.lg small{display:block;font-weight:600;font-size:12px;color:#6b6f78}
.mini{background:ACC;color:#111;font-weight:800;font-size:13px;padding:9px 13px;border-radius:99px;text-decoration:none}
.hero{position:relative;height:520px;background:url(@@IMG@@) center/cover;display:flex;align-items:flex-end}
.hero:after{content:"";position:absolute;inset:0;background:linear-gradient(180deg,rgba(0,0,0,.05) 30%,rgba(0,0,0,.78))}
.hc{position:relative;z-index:1;padding:24px 20px;color:#fff}
.tag{display:inline-block;background:rgba(255,255,255,.18);backdrop-filter:blur(6px);border-radius:99px;padding:5px 12px;font-size:13px;font-weight:700;margin-bottom:12px}
h1{font-size:34px;line-height:1.08;font-weight:800;letter-spacing:-.02em;margin-bottom:12px}
.hc p{opacity:.9;margin-bottom:18px}
.b{display:flex;gap:10px}.b a{flex:1;text-align:center;padding:14px;border-radius:14px;font-weight:800;text-decoration:none}
.wa{background:#25d366;color:#08331a}.tel{background:#fff;color:#111}
section{padding:34px 20px}h2{font-size:26px;line-height:1.15;letter-spacing:-.01em;margin-bottom:18px}
.k{font-size:13px;font-weight:800;color:ACCD;text-transform:uppercase;letter-spacing:.08em;margin-bottom:8px}
.sv{display:grid;gap:10px}.c{background:#fff;border-radius:16px;padding:16px 16px 16px 18px;border-left:5px solid ACC}
.c b{display:block;font-size:17px}.c span{color:#5d626c;font-size:14.5px}
.gal{display:grid;grid-template-columns:1fr 1fr;gap:8px}.gal div{aspect-ratio:1;border-radius:14px;background:center/cover}
.gal div:first-child{grid-column:1/3;aspect-ratio:16/10}
.note{font-size:12px;color:#8a8f98;margin-top:10px}
.cta{background:#15171c;color:#fff;border-radius:22px;margin:0 14px 30px;padding:28px 20px}
.cta h2{color:#fff}.cta p{color:#c9ccd3;margin-bottom:18px}
.st{display:grid;gap:12px;counter-reset:s}.st div{display:flex;gap:12px;align-items:flex-start}
.st i{flex:none;width:30px;height:30px;border-radius:50%;background:ACC;color:#111;font-style:normal;font-weight:800;display:grid;place-items:center}
footer{padding:22px 20px 40px;font-size:13px;color:#6b6f78}
</style></head><body>
<nav><div class=lg>NAME<small>SECTOR en CITY</small></div><a class=mini href=#>Llamar</a></nav>
<div class=hero><div class=hc><span class=tag>CITY y alrededores</span><h1>HEAD</h1><p>Pide tu presupuesto por WhatsApp y te contestamos lo antes posible.</p>
<div class=b><a class=wa href=#>WhatsApp</a><a class=tel href=#>PHONE</a></div></div></div>
<section><div class=k>Servicios</div><h2>Qué hacemos</h2><div class=sv>SERV</div></section>
<section style="padding-top:0"><div class=k>Trabajos</div><h2>Algunos trabajos</h2><div class=gal>@@GAL@@</div><p class=note>Fotos de muestra. En vuestra web irían las de vuestros trabajos.</p></section>
<section style="padding-top:0"><div class=k>Cómo trabajamos</div><h2>Así de fácil</h2><div class=st><div><i>1</i><p>Nos escribes por WhatsApp y nos cuentas qué necesitas.</p></div><div><i>2</i><p>Vamos a verlo o nos mandas unas fotos.</p></div><div><i>3</i><p>Te pasamos el presupuesto cerrado y fijamos el día.</p></div></div></section>
<div class=cta><h2>¿Hablamos?</h2><p>Cuéntanos tu caso y te damos presupuesto sin compromiso.</p><div class=b><a class=wa href=#>WhatsApp</a><a class=tel href=#>Llamar</a></div></div>
<footer><b>NAME</b><br>CITY · PHONE</footer></body></html>'''
SEC_LABEL={'reformas':'Reformas','pintura':'Pintura','electricista':'Electricista','mudanzas':'Mudanzas y portes','jardineria':'Jardinería','carpinteria':'Carpintería','ventanas':'Ventanas y cerramientos','fontaneria':'Fontanería'}
def accd(a): return {'#f2b01e':'#a87406','#e0782b':'#b4561a'}.get(a,a)
def build(name,sector,city,phone):
    s=S[sector]; g=s['g']*3
    gal=''.join(f'<div style="background-image:url({b64(x)})"></div>' for x in list(dict.fromkeys([s['img']]+s['g']))[:3])
    sv=''.join(f'<div class=c><b>{html.escape(a)}</b><span>{html.escape(b)}</span></div>' for a,b in s['sv'])
    ph=f'{phone[:3]} {phone[3:5]} {phone[5:7]} {phone[7:]}'
    out=T.replace('ACCD',accd(s['acc'])).replace('ACC',s['acc']).replace('NAME',html.escape(name)).replace('SECTOR',SEC_LABEL[sector]).replace('CITY',city).replace('HEAD',s['h']).replace('PHONE',ph).replace('SERV',sv).replace('@@IMG@@',b64(s['img'])).replace('@@GAL@@',gal)
    if len(set(s['g']+[s['img']]))<3:
        import re; out=re.sub(r'<section style="padding-top:0"><div class=k>Trabajos</div>.*?</section>','',out,flags=re.S)
    return out
if __name__=='__main__':
    L=json.load(open('land_sel.json'))
    for i,x in enumerate(L,1):
        open(f'site_{i:02d}.html','w').write(build(x['show'],x['sector'],x['city'],x['phone']))
