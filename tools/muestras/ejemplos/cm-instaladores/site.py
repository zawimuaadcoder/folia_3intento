import sys, os, re
sys.path.insert(0, '/home/user/folia_3intento/tools/muestras/reforms')
sys.path.insert(0, '/home/user/folia_3intento/tools/muestras/ejemplos/fiore')
import gen
from gen import ic
gen.BASE = os.path.dirname(os.path.abspath(__file__))
TEL = '679 48 13 37'
SLUG = 'cm-instaladores'
C = dict(
    title='CM Instaladores · Electricista en el Maresme',
    desc='CM Instaladores, electricista en el Maresme. Instalaciones, averías y calefacción eléctrica. 5,0 en Google con 15 reseñas. Llama o escribe por WhatsApp.',
    fonts='https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap',
    pal=dict(ink='#16181d', dark='#1b1e25', text='#535866', soft='#8b909c', acc='#e8731a', acc2='#ffb15e',
             tint='#fdf0e4', cream='#faf7f3', line='#ece4da', ov1='rgba(18,20,26,.88)', ov2='rgba(18,20,26,.55)',
             dtext='#cdd0d7', headf='Outfit,system-ui,sans-serif', bodyf='Manrope,system-ui,sans-serif',
             herobg='electricista', ctabg='led'),
    wa='34679481337', phone=TEL,
    logo='CM INSTALADORES', logo_sub='ELECTRICISTA', logo_ic='bulb',
    links=[('servicios', 'Servicios'), ('trabajos', 'Trabajos'), ('faq', 'Preguntas'), ('contacto', 'Contacto')],
    tag='Electricista · Maresme',
    h1='Tu electricista de confianza<br><em>en el Maresme</em>',
    lead='Instalaciones eléctricas, averías y calefacción. Puntual, limpio y con presupuesto claro antes de empezar.',
    inset='salon', inset_alt='Vivienda con instalación eléctrica revisada',
    chip_l='<span class="n">5,0</span>15 reseñas<br>en Google',
    chip_r=('map', 'Maresme<br>Barcelona'),
    quad=[('l', 'drop', 'x', 'x')] * 4,
    side=['electricista', 'led'],
    stmt_h='x', stmt_p='x',
    rows=[dict(eye='Invierno', h='Revisamos tu instalación <em>antes del frío</em>',
               p='Con el frío se usan más radiadores, bombas de calor y aparatos eléctricos. Revisamos tu instalación para que funcione segura y sin sustos toda la temporada.',
               list=['Revisión de la instalación eléctrica', 'Radiadores y bombas de calor', 'Te explicamos todo con claridad'],
               img='clima', alt='Electricista revisando la climatización de una vivienda', pill_ic='check', pill='Segura y eficiente', pill_s='toda la temporada',
               cap='Foto de muestra.',
               btn='Pedir revisión', wa='Hola, quiero que revisen mi instalación eléctrica')],
    svc_mode='icon', svc_h='Lo que <em>hacemos</em>',
    svc=[('bulb', 'Instalaciones eléctricas', 'Instalaciones nuevas y reformas, bien hechas y recogidas.'),
         ('check', 'Averías', 'Encontramos el motivo de la avería y lo arreglamos rápido.'),
         ('temp', 'Calefacción eléctrica', 'Radiadores y bombas de calor.'),
         ('home', 'Electrodomésticos', 'Instalación de hornos y otros aparatos.')],
    also='Trabajamos en el <b>Maresme y alrededores</b>. Pregúntanos por tu zona.',
    why_h='x', why=[('check', 'x', 'x')],
    band_img='led', band_h='Así nos valoran <em>nuestros clientes</em>',
    band_p='«Carlos es un profesional puntual, amable y muy eficiente. Me ha realizado varios trabajos y siempre ha demostrado un gran nivel de calidad y profesionalidad. Se ha convertido en mi electricista de confianza y lo recomiendo al 100 %.» <b>Silvia Escobar, reseña en Google</b>',
    stats=[('5,0' + ic('star'), 'valoración<br>en Google'), ('15', 'reseñas<br>en Google')],
    steps_h='x', steps=[('phone', 'x', 'x')],
    gal=[('w2 t2', 'electricista', 'Instalaciones'), ('', 'led', 'Iluminación'), ('t2', 'clima', 'Bomba de calor'),
         ('', 'termo', 'Termos'), ('w2', 'caldera', 'Calefacción')],
    faq=[('¿Qué trabajos hacéis?', 'Instalaciones eléctricas, averías, radiadores, bombas de calor e instalación de electrodomésticos como hornos.'),
         ('¿En qué zonas trabajáis?', 'En el Maresme y alrededores. Pregúntanos por tu zona.'),
         ('¿Me dais presupuesto antes?', 'Sí. Te decimos el precio antes de empezar.'),
         ('¿Cómo os contacto?', 'Llámanos o escríbenos por WhatsApp al ' + TEL + '. Si es una avería, mándanos una foto.')],
    cta_h='¿Tienes una <em>avería</em> en casa?', cta_p='Llámanos o mándanos una foto por WhatsApp y te decimos algo.',
    fsub='Electricista en el Maresme. Instalaciones, averías y calefacción eléctrica.',
    addr='Maresme, Barcelona', mapq='CM Instaladores, Maresme',
    legal='CM Instaladores',
)
if __name__ == '__main__':
    out = os.path.join(gen.BASE, 'site')
    gen.build(C, out)
    p = os.path.join(out, 'index.html'); h = open(p).read()
    k0 = h.count('Fotos de muestra. En tu web irían las fotos de tus obras.'); assert k0 == 1
    h = h.replace('Fotos de muestra. En tu web irían las fotos de tus obras.', 'Fotos de muestra. En tu web irían las fotos de tus trabajos.')
    for pat in [r'<section style="padding-bottom:60px"><div class="w"><div class="quad">.*?</section>\s*',
                r'<section class="stmt" id="empresa">.*?</section>\s*',
                r'<section><div class="w">\s*<h2 class="c" style="text-align:center">x</h2>.*?</section>\s*',
                r'<section style="padding-top:0"><div class="w">\s*<span class="eyebrow" style="text-align:center">Cómo trabajamos.*?</section>\s*']:
        h, k = re.subn(pat, '', h, count=1, flags=re.S); assert k == 1, pat
    from logo_parts import CSS
    h = h.replace('</head>', CSS.replace('.logo.lg svg{height:40px;width:auto;display:block}\nfooter .logo.lg svg{height:44px}\n', '') + '\n</head>', 1)
    h = h.replace('src="img/', f'src="/{SLUG}/img/').replace('url(img/', f'url(/{SLUG}/img/')
    open(p, 'w').write(h)
