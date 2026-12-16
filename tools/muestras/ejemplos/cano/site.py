import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reforms'))
import gen
from gen import ic
gen.BASE = os.path.dirname(os.path.abspath(__file__))
TEL = '641 83 06 46'
SLUG = 'pintores-cano'
C = dict(
    title='Pintores Cano · Pintores en Gijón',
    desc='Pintores en Gijón. Pintura de pisos, casas, locales y comunidades. 5,0 en Google. Pide presupuesto por WhatsApp.',
    fonts='https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap',
    pal=dict(ink='#1a1712', dark='#24201a', text='#5c564c', soft='#9a9284', acc='#c2410c', acc2='#fdba74',
             tint='#fbeee4', cream='#faf6f1', line='#ece4da', ov1='rgba(26,23,18,.86)', ov2='rgba(26,23,18,.55)',
             dtext='#d6cdc0', headf='Outfit,system-ui,sans-serif', bodyf='Manrope,system-ui,sans-serif',
             herobg='salon', ctabg='rustico'),
    wa='34641830646', phone=TEL,
    logo='PINTORES CANO', logo_sub='PINTORES EN GIJÓN', logo_ic='roller',
    links=[('servicios', 'Servicios'), ('empresa', 'Nosotros'), ('trabajos', 'Trabajos'), ('faq', 'Preguntas')],
    tag='Pintores en Gijón · 5,0 en Google',
    h1='Tu casa recién pintada,<br><em>sin líos ni manchas</em>',
    lead='Pintamos pisos, casas, locales y comunidades en Gijón. Protegemos todo antes de empezar y te lo dejamos limpio y listo para vivir.',
    inset='pintor', inset_alt='Pintor de Pintores Cano pintando una pared',
    chip_l='<span class="n">5,0</span>valoración<br>en Google',
    chip_r=('map', 'Centro<br>de Gijón'),
    quad=[('l', 'roller', 'Interiores', 'Paredes y techos de pisos y casas.'),
          ('d', 'home', 'Exteriores', 'Fachadas, terrazas y muros.'),
          ('d', 'layers', 'Alisado de paredes', 'Quitamos el gotelé y dejamos la pared lisa.'),
          ('l', 'shine', 'Locales', 'Tiendas, oficinas y portales.')],
    side=['cocina', 'terraza'],
    stmt_h='Pintores de <em>confianza</em> en Gijón',
    stmt_p='Te damos el precio antes de empezar y cuidamos tu casa como si fuera la nuestra. <b>Muebles y suelos protegidos, trabajo limpio y todo recogido al terminar.</b>',
    rows=[dict(eye='Interiores', h='Paredes y techos <em>como nuevos</em>',
               p='Pintamos el piso entero o solo la habitación que necesites. Tapamos grietas, alisamos y damos el color que elijas.',
               list=['Pisos y casas completos', 'Quitar gotelé y alisar paredes', 'Reparación de grietas y humedades'],
               img='pintor', alt='Pintor pintando un salón', pill_ic='check', pill='Todo protegido', pill_s='muebles y suelos tapados',
               btn='Pedir presupuesto', wa='Hola, quiero presupuesto para pintar mi piso'),
          dict(eye='Exteriores y locales', h='Fachadas y locales <em>con buena cara</em>',
               p='Fachadas, terrazas, portales y comunidades. También locales y oficinas, con horarios que no molesten a tu negocio.',
               list=['Fachadas y terrazas', 'Portales y comunidades de vecinos', 'Locales, tiendas y oficinas'],
               img='terraza', alt='Terraza pintada', pill_ic='sun', pill='Pintura para exterior', pill_s='que aguanta el clima de Gijón',
               btn='Pedir presupuesto', wa='Hola, quiero presupuesto para pintar una fachada o un local')],
    svc_mode='icon', svc_h='Lo que <em>hacemos</em>',
    svc=[('roller', 'Pintura interior', 'Paredes y techos de pisos y casas.'),
         ('layers', 'Alisado', 'Quitamos el gotelé y dejamos la pared lisa.'),
         ('drops', 'Humedades', 'Tratamos manchas y grietas antes de pintar.'),
         ('home', 'Fachadas', 'Exteriores, terrazas y muros.'),
         ('shine', 'Locales y comunidades', 'Tiendas, oficinas y portales.'),
         ('bill', 'Presupuesto cerrado', 'Sabes el precio antes de empezar.')],
    also='Trabajamos en <b>Gijón y alrededores</b>, en pisos, casas, comunidades y locales.',
    why_h='¿Por qué <em>Pintores Cano</em>?',
    why=[('bill', 'Precio claro', 'Te decimos cuánto cuesta antes de empezar.'),
         ('shield', 'Todo protegido', 'Tapamos muebles y suelos antes de pintar.'),
         ('broom', 'Trabajo limpio', 'Lo dejamos todo recogido al terminar.')],
    band_img='salon', band_h='Así nos valoran <em>nuestros clientes</em>',
    band_p='Tenemos un <b>5,0 en Google</b>. Pregunta a quien ya nos ha llamado.',
    stats=[('5,0' + ic('star'), 'valoración<br>en Google'), ('Gijón', 'y alrededores')],
    steps_h='Así de <em>fácil</em>',
    steps=[('chat', 'Nos escribes', 'Por WhatsApp o por teléfono. Si mandas fotos, mejor.'),
           ('bill', 'Te damos precio', 'Lo vemos y te damos presupuesto cerrado.'),
           ('roller', 'Pintamos', 'En la fecha acordada y dejándolo todo limpio.')],
    gal=[('w2 t2', 'salon', 'Salón pintado'), ('', 'cocina', 'Cocina pintada'), ('t2', 'pintor', 'Pintando un salón'),
         ('', 'rustico', 'Casa pintada'), ('w2', 'terraza', 'Terraza exterior')],
    faq=[('¿En qué zonas trabajáis?', 'En Gijón y alrededores. Pregúntanos por tu zona.'),
         ('¿El presupuesto tiene compromiso?', 'No. Nos cuentas qué necesitas y te damos precio. Tú decides después.'),
         ('¿Quitáis el gotelé?', 'Sí. Alisamos las paredes y las dejamos listas para pintar.'),
         ('¿Pintáis fachadas y comunidades?', 'Sí. Fachadas, terrazas, portales y escaleras de comunidades.'),
         ('¿Cómo pido presupuesto?', f'Escríbenos por WhatsApp al {TEL} con fotos de lo que quieres pintar.')],
    cta_h='¿Toca <em>pintar</em>?', cta_p='Mándanos unas fotos por WhatsApp y te decimos precio.',
    fsub='Pintores en Gijón y alrededores.',
    addr='C. Juan Alvargonzález, 25<br>33208 Gijón', mapq='Calle Juan Alvargonzález 25, 33208 Gijón',
    legal='Pintores Cano',
)
if __name__ == '__main__':
    out = os.path.join(gen.BASE, 'site')
    gen.build(C, out)
    p = os.path.join(out, 'index.html'); h = open(p).read()
    h = h.replace('src="img/', f'src="/{SLUG}/img/').replace('url(img/', f'url(/{SLUG}/img/')
    open(p, 'w').write(h)
