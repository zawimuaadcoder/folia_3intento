import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reforms'))
import gen
from gen import ic
gen.BASE = os.path.dirname(os.path.abspath(__file__))
TEL = '600 04 33 67'
SLUG = 'garcia-motor'
C = dict(
    title='García Motor · Taller mecánico en Cuenca',
    desc='Taller mecánico en Cuenca. Averías, revisiones y puesta a punto antes de la ITV. 5,0 en Google. Llama o escribe por WhatsApp.',
    fonts='https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap',
    pal=dict(ink='#14161a', dark='#17191e', text='#555a63', soft='#8d929b', acc='#D7062C', acc2='#ff5a6e',
             tint='#fde6ea', cream='#f7f6f5', line='#e6e3e2', ov1='rgba(14,15,18,.88)', ov2='rgba(14,15,18,.55)',
             dtext='#c9ccd3', headf='Outfit,system-ui,sans-serif', bodyf='Manrope,system-ui,sans-serif',
             herobg='nave', ctabg='taller'),
    wa='34600043367', phone=TEL,
    logo='GARCÍA MOTOR', logo_sub='TALLER EN CUENCA', logo_ic='wheel',
    links=[('servicios', 'Servicios'), ('trabajos', 'Taller'), ('faq', 'Preguntas'), ('contacto', 'Contacto')],
    tag='Taller mecánico en Cuenca · 5,0 en Google',
    h1='Tu coche en buenas manos,<br><em>con trato de confianza</em>',
    lead='Averías, revisiones y puesta a punto antes de la ITV en Cuenca. Te explicamos qué tiene tu coche y lo dejamos listo.',
    inset='mecanico', inset_alt='Mecánico trabajando en el taller de García Motor en Cuenca',
    chip_l='<span class="n">5,0</span>28 reseñas<br>en Google',
    chip_r=('clock', 'Lunes a viernes<br>mañana y tarde'),
    quad=[('l', 'wheel', 'x', 'x'), ('d', 'check', 'x', 'x'), ('d', 'check', 'x', 'x'), ('l', 'check', 'x', 'x')],
    side=['elevadores', 'taller'],
    stmt_h='x', stmt_p='x',
    rows=[dict(eye='Nuestro taller', h='Averías y revisiones, <em>bien explicadas</em>',
               p='Traes el coche, lo revisamos y te contamos qué le pasa antes de tocar nada. Así nos lo cuentan nuestros clientes en Google, rapidez, trato cercano y el problema solucionado.',
               list=['Reparación de averías', 'Revisiones periódicas', 'Puesta a punto antes de la ITV'],
               img='elevadores', alt='Elevadores del taller García Motor en el Polígono Peri de Cuenca', pill_ic='wheel', pill='Taller real', pill_s='foto de su ficha de Google',
               cap='Elevadores del taller de García Motor en Cuenca. Foto real de su ficha de Google.',
               btn='Pedir cita', wa='Hola, quiero pedir cita en el taller')],
    svc_mode='icon', svc_h='Lo que <em>hacemos</em>',
    svc=[('wheel', 'Averías', 'Buscamos el fallo y lo reparamos con rapidez.'),
         ('check', 'Revisiones', 'Mantenimiento periódico de tu coche.'),
         ('shield', 'Antes de la ITV', 'Lo revisamos para que vayas tranquilo.'),
         ('chat', 'Te lo explicamos', 'Sabes qué tiene tu coche antes de arreglarlo.')],
    also='Estamos en el <b>Polígono Peri Im 2 de Cuenca</b>. Abrimos de lunes a viernes, de 9.30 a 14.00 y de 16.00 a 19.00.',
    why_h='¿Por qué <em>García Motor</em>?', why=[('check', 'x', 'x')],
    band_img='taller', band_h='Así nos valoran <em>nuestros clientes</em>',
    band_p='«Carlos y Sergio nos atendieron con una profesionalidad y una rapidez impecables. Da gusto encontrar talleres con un trato tan cercano, honesto y profesional.» <b>Nuria, reseña en Google</b>',
    stats=[('5,0' + ic('star'), 'valoración<br>en Google'), ('28', 'reseñas<br>de clientes')],
    steps_h='x', steps=[('phone', 'x', 'x')],
    gal=[('w2 t2', 'nave', 'Nave del taller García Motor'), ('', 'mecanico', 'Mecánico trabajando'), ('t2', 'elevadores', 'Elevadores del taller'),
         ('', 'taller', 'Coche en el elevador')],
    faq=[('¿Qué horario tenéis?', 'De lunes a viernes, de 9.30 a 14.00 y de 16.00 a 19.00. Sábados y domingos cerrado.'),
         ('¿Dónde estáis?', 'En el Polígono Peri Im 2, 3, 16004 Cuenca.'),
         ('¿Me revisáis el coche antes de la ITV?', 'Sí. Tráelo antes de la cita y lo revisamos para que vayas tranquilo.'),
         ('¿Me dais presupuesto antes?', 'Sí. Nos cuentas qué le pasa al coche y te decimos el precio antes de empezar.')],
    cta_h='¿Le pasa algo a tu <em>coche</em>?', cta_p='Llámanos o escríbenos por WhatsApp y te damos cita.',
    fsub='Taller mecánico en Cuenca. Lunes a viernes, de 9.30 a 14.00 y de 16.00 a 19.00.',
    addr='Polígono Peri Im 2, 3<br>16004 Cuenca', mapq='GARCÍA MOTOR, Polígono Peri Im-2, 3, 16004 Cuenca',
    legal='García Motor',
)
HDR = '<a class="logo lg" href="#" aria-label="García Motor"><img src="/garcia-motor/img/logo-w.png" alt="García Motor" width="600" height="161"></a>'
FTR = '<a class="logo lg" href="#" aria-label="García Motor"><img src="/garcia-motor/img/logo-d.png" alt="García Motor" width="600" height="161"></a>'
CSS = '''<style>
.logo.lg img{height:42px;width:auto;display:block}
footer .logo.lg img{height:46px}
.inset .fr{aspect-ratio:16/7}
.row .ph .im{aspect-ratio:4/3}
.dk .ph{aspect-ratio:3/3.1}
@media(min-width:1000px){.svg{grid-template-columns:repeat(4,1fr)}}
@media(max-width:760px){.logo.lg img{height:34px}.inset .fr{aspect-ratio:16/10}.row .ph .im{aspect-ratio:16/11}.dk .ph{aspect-ratio:4/3}.gal{grid-auto-rows:130px}}
</style>'''
if __name__ == '__main__':
    out = os.path.join(gen.BASE, 'site')
    gen.build(C, out)
    import shutil
    for n in ['logo-w', 'logo-d']:
        shutil.copy(os.path.join(gen.BASE, 'opt', n + '.png'), os.path.join(out, 'img', n + '.png'))
    p = os.path.join(out, 'index.html'); h = open(p).read()
    h, k = re.subn(r'Fotos de muestra\. En tu web irían las fotos de tus obras\.', 'Las fotos de la nave, el mecánico y los elevadores son reales, de vuestra ficha de Google. La del coche en el elevador es de muestra.', h); assert k == 1
    for pat in [r'<section style="padding-bottom:60px"><div class="w"><div class="quad">.*?</section>\s*',
                r'<section class="stmt" id="empresa">.*?</section>\s*',
                r'<section><div class="w">\s*<h2 class="c" style="text-align:center">[^<]*<em>García Motor</em>.*?</section>\s*',
                r'<section style="padding-top:0"><div class="w">\s*<span class="eyebrow" style="text-align:center">Cómo trabajamos.*?</section>\s*']:
        h, k = re.subn(pat, '', h, count=1, flags=re.S); assert k == 1, pat
    lg = re.findall(r'<a class="logo" href="#">.*?</a>', h, flags=re.S); assert len(lg) == 2
    h = h.replace(lg[0], HDR, 1); h = h.replace(lg[1], FTR, 1)
    h = h.replace('</head>', CSS + '\n</head>', 1)
    h = h.replace('src="img/', f'src="/{SLUG}/img/').replace('url(img/', f'url(/{SLUG}/img/')
    open(p, 'w').write(h)
