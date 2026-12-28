import sys, os, re
sys.path.insert(0, '/home/user/folia_3intento/tools/muestras/reforms')
sys.path.insert(0, '/home/user/folia_3intento/tools/muestras/ejemplos/fiore')
import gen
from gen import ic
gen.BASE = os.path.dirname(os.path.abspath(__file__))
TEL = '641 08 17 02'
SLUG = 'nitapint'
C = dict(
    title='NitaPint · Pintores en Navarra',
    desc='NitaPint, pintores en Navarra. Pintura de pisos, casas, locales y comunidades. 5,0 en Google. Pide presupuesto por WhatsApp.',
    fonts='https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap',
    pal=dict(ink='#1a1712', dark='#24201a', text='#5c564c', soft='#9a9284', acc='#1f6fd1', acc2='#93c5fd',
             tint='#e8f0fb', cream='#faf6f1', line='#ece4da', ov1='rgba(26,23,18,.86)', ov2='rgba(26,23,18,.55)',
             dtext='#d6cdc0', headf='Outfit,system-ui,sans-serif', bodyf='Manrope,system-ui,sans-serif',
             herobg='salon', ctabg='rustico'),
    wa='34641081702', phone=TEL,
    logo='NITAPINT', logo_sub='PINTURA EN NAVARRA', logo_ic='roller',
    links=[('servicios', 'Servicios'), ('empresa', 'Nosotros'), ('trabajos', 'Trabajos'), ('faq', 'Preguntas')],
    tag='Pintores en Navarra · 5,0 en Google',
    h1='Tu casa recién pintada,<br><em>sin líos ni manchas</em>',
    lead='Pintamos pisos, casas, locales y comunidades en Navarra. Protegemos todo antes de empezar y te lo dejamos limpio y listo para vivir.',
    inset='pintor', inset_alt='Pintor de NitaPint pintando una pared',
    chip_l='<span class="n">5,0</span>valoración<br>en Google',
    chip_r=('clock', 'Abierto<br>24 horas'),
    quad=[('l', 'roller', 'Interiores', 'Paredes y techos de pisos y casas.'),
          ('d', 'home', 'Exteriores', 'Fachadas, terrazas y muros.'),
          ('d', 'layers', 'Alisado de paredes', 'Quitamos el gotelé y dejamos la pared lisa.'),
          ('l', 'shine', 'Locales', 'Tiendas, oficinas y portales.')],
    side=['cocina', 'terraza'],
    stmt_h='Pintores de <em>confianza</em> en Navarra',
    stmt_p='Te damos el precio antes de empezar y cuidamos tu casa como si fuera la nuestra. <b>Muebles y suelos protegidos, trabajo limpio y todo recogido al terminar.</b>',
    rows=[dict(eye='Interiores', h='Paredes y techos <em>como nuevos</em>',
               p='Pintamos el piso entero o solo la habitación que necesites. Tapamos grietas, alisamos y damos el color que elijas.',
               list=['Pisos y casas completos', 'Quitar gotelé y alisar paredes', 'Reparación de grietas y humedades'],
               img='pintor', alt='Pintor pintando un salón', pill_ic='check', pill='Todo protegido', pill_s='muebles y suelos tapados',
               btn='Pedir presupuesto', wa='Hola, quiero presupuesto para pintar mi piso')],
    svc_mode='icon', svc_h='Lo que <em>hacemos</em>',
    svc=[('roller', 'Pintura interior', 'Paredes y techos de pisos y casas.'),
         ('layers', 'Alisado', 'Quitamos el gotelé y dejamos la pared lisa.'),
         ('drops', 'Humedades', 'Tratamos manchas y grietas antes de pintar.'),
         ('home', 'Fachadas', 'Exteriores, terrazas y muros.'),
         ('shine', 'Locales y comunidades', 'Tiendas, oficinas y portales.'),
         ('bill', 'Presupuesto cerrado', 'Sabes el precio antes de empezar.')],
    also='Trabajamos en <b>toda Navarra</b>, en pisos, casas, comunidades y locales.',
    why_h='x',
    why=[('bill', 'Precio claro', 'Te decimos cuánto cuesta antes de empezar.'),
         ('shield', 'Todo protegido', 'Tapamos muebles y suelos antes de pintar.'),
         ('broom', 'Trabajo limpio', 'Lo dejamos todo recogido al terminar.')],
    band_img='salon', band_h='Así nos valoran <em>nuestros clientes</em>',
    band_p='Tenemos un <b>5,0 en Google</b>. Pregunta a quien ya nos ha llamado.',
    stats=[('5,0' + ic('star'), 'valoración<br>en Google'), ('24 h', 'abierto<br>todos los días')],
    steps_h='Así de <em>fácil</em>',
    steps=[('chat', 'Nos escribes', 'Por WhatsApp o por teléfono. Si mandas fotos, mejor.'),
           ('bill', 'Te damos precio', 'Lo vemos y te damos presupuesto cerrado.'),
           ('roller', 'Pintamos', 'En la fecha acordada y dejándolo todo limpio.')],
    gal=[('w2 t2', 'salon', 'Salón pintado'), ('', 'cocina', 'Cocina pintada'), ('t2', 'pintor', 'Pintando un salón'),
         ('', 'rustico', 'Casa pintada'), ('w2', 'terraza', 'Terraza exterior')],
    faq=[('¿En qué zonas trabajáis?', 'En Navarra. Pregúntanos por tu zona.'),
         ('¿El presupuesto tiene compromiso?', 'No. Nos cuentas qué necesitas y te damos precio. Tú decides después.'),
         ('¿Quitáis el gotelé?', 'Sí. Alisamos las paredes y las dejamos listas para pintar.'),
         ('¿Pintáis fachadas y comunidades?', 'Sí. Fachadas, terrazas, portales y escaleras de comunidades.'),
         ('¿Cómo pido presupuesto?', f'Escríbenos por WhatsApp al {TEL} con fotos de lo que quieres pintar.')],
    cta_h='¿Toca <em>pintar</em>?', cta_p='Mándanos unas fotos por WhatsApp y te decimos precio.',
    fsub='Pintura de pisos, casas y locales en Navarra.',
    addr='Navarra<br>Abierto 24 horas', mapq='Navarra',
    legal='NitaPint',
)
if __name__ == '__main__':
    out = os.path.join(gen.BASE, 'site')
    gen.build(C, out)
    p = os.path.join(out, 'index.html'); h = open(p).read()
    k0 = h.count('Fotos de muestra. En tu web irían las fotos de tus obras.'); assert k0 == 1
    h = h.replace('Fotos de muestra. En tu web irían las fotos de tus obras.', 'Fotos de muestra. En tu web irían las fotos de vuestros trabajos.')
    for pat in [r'<section style="padding-bottom:60px"><div class="w"><div class="quad">.*?</section>\s*',
                r'<section class="stmt" id="empresa">.*?</section>\s*',
                r'<section><div class="w">\s*<h2 class="c" style="text-align:center">x</h2>.*?</section>\s*',
                r'<section style="padding-top:0"><div class="w">\s*<span class="eyebrow" style="text-align:center">Cómo trabajamos.*?</section>\s*']:
        h, k = re.subn(pat, '', h, count=1, flags=re.S); assert k == 1, pat
    from logo_parts import CSS
    h = h.replace('</head>', CSS.replace('.logo.lg svg{height:40px;width:auto;display:block}\nfooter .logo.lg svg{height:44px}\n', '') + '\n</head>', 1)
    h = h.replace('src="img/', f'src="/{SLUG}/img/').replace('url(img/', f'url(/{SLUG}/img/')
    open(p, 'w').write(h)
