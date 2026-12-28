import sys, os, re
sys.path.insert(0, '/home/user/folia_3intento/tools/muestras/reforms')
sys.path.insert(0, '/home/user/folia_3intento/tools/muestras/ejemplos/fiore')
import gen
from gen import ic
gen.BASE = os.path.dirname(os.path.abspath(__file__))
TEL = '631 31 47 82'
SLUG = 'mudanzas-vargas'
C = dict(
    title='Mudanzas Vargas · Mudanzas en Getafe y Madrid',
    desc='Mudanzas Vargas, mudanzas en Getafe y Madrid. Pisos, casas y oficinas, con los muebles bien protegidos. 5,0 en Google. Llama o escribe por WhatsApp.',
    fonts='https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap',
    pal=dict(ink='#0e1730', dark='#111c3a', text='#4f5a6e', soft='#8a93a5', acc='#1e4fd1', acc2='#7aa7ff',
             tint='#e7eefc', cream='#f4f7fd', line='#dbe3f3', ov1='rgba(12,22,48,.88)', ov2='rgba(12,22,48,.55)',
             dtext='#c7d0e0', headf='Outfit,system-ui,sans-serif', bodyf='Manrope,system-ui,sans-serif',
             herobg='casa', ctabg='cajas2'),
    wa='34631314782', phone=TEL,
    logo='VARGAS', logo_sub='MUDANZAS', logo_ic='van',
    links=[('servicios', 'Servicios'), ('trabajos', 'Fotos'), ('faq', 'Preguntas'), ('contacto', 'Contacto')],
    tag='Mudanzas en Getafe · Abierto 24 horas',
    h1='Tu mudanza hecha,<br><em>sin estrés y sin golpes</em>',
    lead='Mudanzas de pisos, casas y oficinas en Getafe y Madrid. Protegemos tus muebles, los cargamos con cuidado y te los dejamos en tu nueva casa.',
    inset='mudanzas', inset_alt='Operarios de mudanzas cargando un sofá protegido en la furgoneta',
    chip_l='<span class="n">5,0</span>valoración<br>en Google',
    chip_r=('map', 'Getafe<br>Madrid'),
    quad=[('l', 'van', 'x', 'x')] * 4,
    side=['cajas', 'salon'],
    stmt_h='x', stmt_p='x',
    rows=[dict(eye='Mudanzas', h='Nos encargamos de todo, <em>tú solo nos dices dónde</em>',
               p='Desmontamos, embalamos, cargamos y volvemos a montar. Llegamos a la hora acordada y trabajamos rápido y con orden.',
               list=['Pisos, casas y oficinas', 'Muebles protegidos antes de cargarlos', 'Desmontaje y montaje de muebles'],
               img='cajas', alt='Cajas de mudanza preparadas en una habitación', pill_ic='shield', pill='Todo protegido', pill_s='muebles envueltos antes de cargar',
               btn='Pedir presupuesto', wa='Hola, quiero presupuesto para una mudanza')],
    svc_mode='icon', svc_h='Lo que <em>hacemos</em>',
    svc=[('home', 'Mudanzas de pisos', 'Pisos y casas, de un barrio a otro o de ciudad.'),
         ('van', 'Portes', 'Movemos muebles sueltos o pocas cosas.'),
         ('hammer', 'Montaje de muebles', 'Desmontamos y montamos en la casa nueva.'),
         ('blocks', 'Oficinas y locales', 'Movemos tu negocio con el menor parón posible.')],
    also='Trabajamos en <b>Getafe, Madrid y alrededores</b>. Pregúntanos por tu zona.',
    why_h='x', why=[('check', 'x', 'x')],
    band_img='salon', band_h='Así nos valoran <em>nuestros clientes</em>',
    band_p='«Excelente experiencia con Mudanzas Vargas. Todo salió perfecto desde el primer momento, fueron muy puntuales, profesionales y cuidadosos con todas nuestras cosas. Protegieron muy bien los muebles y trabajaron de forma rápida y organizada.» <b>María Jesús Coronel, reseña en Google</b>',
    stats=[('5,0' + ic('star'), 'valoración<br>en Google'), ('24 h', 'abierto<br>todos los días')],
    steps_h='x', steps=[('phone', 'x', 'x')],
    gal=[('w2 t2', 'cajas2', 'Cajas listas para la mudanza'), ('', 'cocina', 'Cocina embalada'), ('t2', 'camion', 'Camión cargado'),
         ('', 'mudanzas', 'Cargando un sofá'), ('w2', 'salon2', 'Salón con cajas')],
    faq=[('¿En qué zonas trabajáis?', 'En Getafe, Madrid y alrededores. Pregúntanos por tu zona.'),
         ('¿Me dais presupuesto antes?', 'Sí. Nos cuentas qué hay que mover y te decimos el precio antes de empezar.'),
         ('¿Desmontáis y montáis los muebles?', 'Sí. Los desmontamos, los protegemos y los volvemos a montar en la casa nueva.'),
         ('¿Hacéis portes pequeños?', 'Sí. También movemos un mueble suelto o pocas cosas.')],
    cta_h='¿Te <em>mudas</em>?', cta_p='Llámanos o escríbenos por WhatsApp y te damos precio.',
    fsub='Mudanzas en Getafe y Madrid. Pisos, casas, oficinas y portes.',
    addr='Av. de los Ángeles, 71<br>28903 Getafe, Madrid', mapq='Avenida de los Ángeles 71, 28903 Getafe',
    legal='Mudanzas Vargas',
)
if __name__ == '__main__':
    out = os.path.join(gen.BASE, 'site')
    gen.build(C, out)
    p = os.path.join(out, 'index.html'); h = open(p).read()
    k0 = h.count('Fotos de muestra. En tu web irían las fotos de tus obras.'); assert k0 == 1
    h = h.replace('Fotos de muestra. En tu web irían las fotos de tus obras.', 'Fotos de muestra. En tu web irían las fotos de vuestras mudanzas.')
    for pat in [r'<section style="padding-bottom:60px"><div class="w"><div class="quad">.*?</section>\s*',
                r'<section class="stmt" id="empresa">.*?</section>\s*',
                r'<section><div class="w">\s*<h2 class="c" style="text-align:center">x</h2>.*?</section>\s*',
                r'<section style="padding-top:0"><div class="w">\s*<span class="eyebrow" style="text-align:center">Cómo trabajamos.*?</section>\s*']:
        h, k = re.subn(pat, '', h, count=1, flags=re.S); assert k == 1, pat
    from logo_parts import CSS
    h = h.replace('</head>', CSS.replace('.logo.lg svg{height:40px;width:auto;display:block}\nfooter .logo.lg svg{height:44px}\n', '') + '\n</head>', 1)
    h = h.replace('src="img/', f'src="/{SLUG}/img/').replace('url(img/', f'url(/{SLUG}/img/')
    open(p, 'w').write(h)
