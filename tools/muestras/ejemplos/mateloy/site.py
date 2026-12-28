import sys, os, re
sys.path.insert(0, '/home/user/folia_3intento/tools/muestras/reforms')
sys.path.insert(0, '/home/user/folia_3intento/tools/muestras/ejemplos/fiore')
import gen
from gen import ic
gen.BASE = os.path.dirname(os.path.abspath(__file__))
TEL = '691 64 78 68'
SLUG = 'mateloy'
C = dict(
    title='Mateloy · Servicios integrales en O Milladoiro y Santiago',
    desc='Mateloy, servicios integrales en O Milladoiro, Ames. Fontanería, calefacción y electricidad. 5,0 en Google. Llama o escribe por WhatsApp.',
    fonts='https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap',
    pal=dict(ink='#0f1a2e', dark='#10213f', text='#4f5a6c', soft='#8a93a3', acc='#1d5fc4', acc2='#6fa8ff',
             tint='#e6eefb', cream='#f4f7fc', line='#dbe4f2', ov1='rgba(12,26,52,.88)', ov2='rgba(12,26,52,.55)',
             dtext='#c7d0de', headf='Outfit,system-ui,sans-serif', bodyf='Manrope,system-ui,sans-serif',
             herobg='bano', ctabg='fontanero'),
    wa='34691647868', phone=TEL,
    logo='MATELOY', logo_sub='SERVICIOS INTEGRALES', logo_ic='home',
    links=[('servicios', 'Servicios'), ('trabajos', 'Trabajos'), ('faq', 'Preguntas'), ('contacto', 'Contacto')],
    tag='O Milladoiro · Ames · Santiago',
    h1='Fontanería, calefacción y electricidad<br><em>con un solo profesional</em>',
    lead='Averías, cambio de bañera por plato de ducha, calefacción e instalaciones eléctricas en O Milladoiro y alrededores de Santiago.',
    inset='bano2', inset_alt='Baño con plato de ducha',
    chip_l='<span class="n">5,0</span>13 reseñas<br>en Google',
    chip_r=('map', 'O Milladoiro<br>Ames'),
    quad=[('l', 'drop', 'x', 'x')] * 4,
    side=['fontanero', 'electricista'],
    stmt_h='x', stmt_p='x',
    rows=[dict(eye='Baños', h='Cambiamos tu bañera <em>por plato de ducha</em>',
               p='Quitamos la bañera, dejamos la fontanería lista y montamos el plato y la grifería. Vamos a verlo y te damos presupuesto.',
               list=['Cambio de bañera por plato de ducha', 'Grifería y fontanería del baño', 'Trabajo limpio y bien rematado'],
               img='ducha', alt='Plato de ducha con grifería nueva instalado por Mateloy', pill_ic='check', pill='Trabajo real', pill_s='foto de su ficha de Google',
               cap='Ducha terminada en un trabajo de Mateloy. Foto real de su ficha de Google.',
               btn='Pedir presupuesto', wa='Hola, quiero presupuesto para cambiar la bañera por plato de ducha')],
    svc_mode='icon', svc_h='Lo que <em>hacemos</em>',
    svc=[('drop', 'Fontanería', 'Averías, fugas, grifería y tuberías.'),
         ('temp', 'Calefacción', 'Revisión y arreglo de la instalación.'),
         ('bulb', 'Electricidad', 'Averías, enchufes, puntos de luz e instalaciones.'),
         ('bath', 'Plato de ducha', 'Cambio de bañera por plato de ducha.')],
    also='También echamos una mano con <b>piscinas</b>. Trabajamos en <b>O Milladoiro, Ames y alrededores de Santiago</b>.',
    why_h='x', why=[('check', 'x', 'x')],
    band_img='termo', band_h='Así nos valoran <em>nuestros clientes</em>',
    band_p='«Muy profesionales y serios. Se nota que saben lo que hacen, trabajan rápido, cuidan los detalles y buscan soluciones a cualquier problema. Además, cumplen con lo acordado y dejan todo bien rematado. 100% recomendables.» <b>Juan Crespo, reseña en Google</b>',
    stats=[('5,0' + ic('star'), 'valoración<br>en Google'), ('13', 'reseñas<br>en Google')],
    steps_h='x', steps=[('phone', 'x', 'x')],
    gal=[('w2 t2', 'ducha', 'Plato de ducha, trabajo real'), ('', 'fontanero', 'Fontanería'), ('t2', 'electricista', 'Electricidad'),
         ('', 'caldera', 'Calefacción'), ('w2', 'led', 'Iluminación')],
    faq=[('¿Hacéis fontanería y electricidad?', 'Sí. Fontanería, calefacción y electricidad. Así no tienes que llamar a varios profesionales.'),
         ('¿En qué zonas trabajáis?', 'En O Milladoiro, Ames y alrededores de Santiago de Compostela. Pregúntanos por tu zona.'),
         ('¿Me dais presupuesto antes?', 'Sí. Vamos a verlo y te decimos el precio antes de empezar.'),
         ('¿Cómo os contacto?', 'Llámanos o escríbenos por WhatsApp al ' + TEL + '. Si puedes, mándanos una foto.')],
    cta_h='¿Tienes una <em>avería</em> en casa?', cta_p='Llámanos o mándanos una foto por WhatsApp y te decimos algo.',
    fsub='Servicios integrales en O Milladoiro, Ames. Fontanería, calefacción y electricidad.',
    addr='Avenida Rosalía de Castro<br>15895 O Milladoiro, A Coruña', mapq='Mateloy, Avenida Rosalía de Castro, O Milladoiro',
    legal='Mateloy',
)
if __name__ == '__main__':
    out = os.path.join(gen.BASE, 'site')
    gen.build(C, out)
    p = os.path.join(out, 'index.html'); h = open(p).read()
    k0 = h.count('Fotos de muestra. En tu web irían las fotos de tus obras.'); assert k0 == 1
    h = h.replace('Fotos de muestra. En tu web irían las fotos de tus obras.', 'La foto de la ducha es un trabajo real de vuestra ficha de Google. El resto son fotos de muestra.')
    for pat in [r'<section style="padding-bottom:60px"><div class="w"><div class="quad">.*?</section>\s*',
                r'<section class="stmt" id="empresa">.*?</section>\s*',
                r'<section><div class="w">\s*<h2 class="c" style="text-align:center">x</h2>.*?</section>\s*',
                r'<section style="padding-top:0"><div class="w">\s*<span class="eyebrow" style="text-align:center">Cómo trabajamos.*?</section>\s*']:
        h, k = re.subn(pat, '', h, count=1, flags=re.S); assert k == 1, pat
    from logo_parts import CSS
    h = h.replace('</head>', CSS.replace('.logo.lg svg{height:40px;width:auto;display:block}\nfooter .logo.lg svg{height:44px}\n', '') + '\n</head>', 1)
    h = h.replace('src="img/', f'src="/{SLUG}/img/').replace('url(img/', f'url(/{SLUG}/img/')
    open(p, 'w').write(h)
