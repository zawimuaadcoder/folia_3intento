import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reforms'))
import gen
from gen import ic
gen.BASE = os.path.dirname(os.path.abspath(__file__))
TEL = '611 63 11 93'
SLUG = 'electricidad-fiore'
C = dict(
    title='Electricidad Fiore 24H · Electricista en Vitoria-Gasteiz',
    desc='Electricista en Vitoria-Gasteiz abierto 24 horas. Averías, diferenciales, cuadros eléctricos e instalaciones. Llama o escribe por WhatsApp.',
    fonts='https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap',
    pal=dict(ink='#14171f', dark='#161b26', text='#545b68', soft='#8b919c', acc='#ED1E2B', acc2='#ED1E2B',
             tint='#fde8e8', cream='#faf5f4', line='#eddedd', ov1='rgba(20,23,31,.88)', ov2='rgba(20,23,31,.55)',
             dtext='#c9ccd3', headf='Outfit,system-ui,sans-serif', bodyf='Manrope,system-ui,sans-serif',
             herobg='noche', ctabg='electricista'),
    wa='34611631193', phone=TEL,
    logo='FIORE', logo_sub='ELECTRICIDAD 24H', logo_ic='bulb',
    links=[('servicios', 'Servicios'), ('trabajos', 'Trabajos'), ('faq', 'Preguntas'), ('contacto', 'Contacto')],
    tag='Electricista en Vitoria · Abierto 24 horas',
    h1='¿Te has quedado sin luz?<br><em>Llámanos, a cualquier hora</em>',
    lead='Averías eléctricas, diferenciales, cuadros e instalaciones en Vitoria-Gasteiz. Abiertos las 24 horas, también festivos.',
    inset='cuadro', inset_alt='Cuadro eléctrico revisado por Electricidad Fiore',
    chip_l='<span class="n">5,0</span>14 reseñas<br>en Google',
    chip_r=('clock', 'Abierto<br>24 horas'),
    quad=[('l', 'bulb', 'Urgencias 24 h', 'Si se va la luz, de día o de noche, nos llamas.'),
          ('d', 'shield', 'Diferenciales', 'Cambio de diferenciales y magnetotérmicos quemados.'),
          ('d', 'layers', 'Cuadros eléctricos', 'Revisión y puesta al día del cuadro.'),
          ('l', 'bill', 'Ayuda con el seguro', 'Te ayudamos con los papeles para el seguro del hogar.')],
    side=['diferencial', 'contador'],
    stmt_h='Cuando falla la luz, <em>contestamos</em>',
    stmt_p='Una avería eléctrica no espera al lunes. Cogemos el teléfono y vamos a verlo. <b>Así nos lo cuentan nuestros clientes en Google, rapidez, buen trato y el trabajo bien terminado.</b>',
    rows=[dict(eye='Urgencias', h='Averías a cualquier hora, <em>también festivos</em>',
               p='Saltan los plomos, se quema el diferencial o se queda la casa sin luz. Te atendemos por teléfono y, si hace falta, vamos a tu casa con los repuestos.',
               list=['Averías eléctricas 24 horas', 'Cambio de diferenciales y automáticos', 'Revisión de la instalación de casa'],
               img='diferencial', alt='Diferencial quemado sustituido por Electricidad Fiore', pill_ic='shield', pill='Trabajo real', pill_s='foto de su ficha de Google',
               cap='Diferencial quemado que cambiamos en una avería. Foto real de la ficha de Google de Electricidad Fiore.',
               btn='Tengo una avería', wa='Hola, tengo una avería eléctrica, ¿podéis venir?'),
          dict(eye='Instalaciones', h='Cuadros, contadores <em>e instalaciones</em>',
               p='Revisamos y ponemos al día cuadros eléctricos y acometidas, y hacemos instalaciones nuevas en viviendas y locales.',
               list=['Cuadros eléctricos', 'Cajas de contador y acometidas', 'Puntos de luz, enchufes e iluminación'],
               img='contador', alt='Caja de contador eléctrico', pill_ic='bulb', pill='Trabajo real', pill_s='foto de su ficha de Google',
               cap='Caja de contador de un trabajo de Electricidad Fiore, sacada de su ficha de Google.',
               btn='Pedir presupuesto', wa='Hola, quiero presupuesto para una instalación eléctrica')],
    svc_mode='icon', svc_h='Lo que <em>hacemos</em>',
    svc=[('clock', 'Urgencias 24 h', 'Averías de día, de noche y en festivos.'),
         ('shield', 'Diferenciales', 'Cambio de diferenciales y automáticos.'),
         ('layers', 'Cuadros eléctricos', 'Revisión, cambio y puesta al día.'),
         ('bill', 'Seguros', 'Te ayudamos con los papeles para tu aseguradora.')],
    also='Trabajamos en <b>Vitoria-Gasteiz y alrededores</b>, en viviendas y locales.',
    why_h='¿Por qué <em>Fiore</em>?',
    why=[('clock', 'Siempre disponibles', 'Abiertos 24 horas, también fines de semana y festivos.'),
         ('chat', 'Te atendemos al momento', 'Hablas directamente con el electricista.'),
         ('check', 'Trabajo bien terminado', 'Lo dejamos funcionando y como quedamos.')],
    band_img='led', band_h='Así nos valoran <em>nuestros clientes</em>',
    band_p='«Contacté por una emergencia un día festivo, me atendió al teléfono sin esperas y apareció el técnico casi de inmediato. Sin duda alguna recomiendo contar con FIORE.» <b>Natali, reseña en Google</b>',
    stats=[('5,0' + ic('star'), 'valoración<br>en Google'), ('24 h', 'abierto<br>todos los días')],
    steps_h='Así de <em>fácil</em>',
    steps=[('phone', 'Nos llamas', 'O nos escribes por WhatsApp con una foto del cuadro.'),
           ('route', 'Vamos a verlo', 'Te orientamos por teléfono y, si hace falta, vamos a tu casa.'),
           ('check', 'Vuelve la luz', 'Arreglamos la avería y te explicamos qué ha pasado.')],
    gal=[('w2 t2', 'noche', 'Avería de noche'), ('', 'cuadro', 'Cuadro eléctrico real'), ('t2', 'electricista', 'Electricista trabajando'),
         ('', 'contador', 'Caja de contador real'), ('w2', 'led', 'Iluminación LED')],
    faq=[('¿De verdad abrís las 24 horas?', 'Sí. Puedes llamarnos de día, de noche, en fin de semana y en festivos.'),
         ('¿En qué zonas trabajáis?', 'En Vitoria-Gasteiz y alrededores. Pregúntanos por tu zona.'),
         ('¿Trabajáis con seguros del hogar?', 'Te ayudamos con lo que necesites para reclamar a tu aseguradora. Pregúntanos por tu caso.'),
         ('¿Me dais presupuesto antes?', 'Sí. Nos cuentas qué pasa y te decimos el precio antes de empezar.'),
],
    cta_h='¿Sin <em>luz</em> en casa?', cta_p='Llámanos o mándanos una foto del cuadro por WhatsApp. Estamos 24 horas.',
    fsub='Electricista en Vitoria-Gasteiz, abierto 24 horas.',
    addr='Herminio Madinaveitia Kalea<br>01006 Vitoria-Gasteiz', mapq='Herminio Madinaveitia Kalea, Vitoria-Gasteiz',
    legal='Electricidad Fiore 24H',
)
if __name__ == '__main__':
    C['rows'] = C['rows'][:1]
    out = os.path.join(gen.BASE, 'site')
    gen.build(C, out)
    p = os.path.join(out, 'index.html'); h = open(p).read()
    h = h.replace('Fotos de muestra. En tu web irían las fotos de tus obras.', 'Las fotos del cuadro, el diferencial y el contador son trabajos reales de vuestra ficha de Google. El resto son de muestra.')
    for pat in [r'<section style="padding-bottom:60px"><div class="w"><div class="quad">.*?</section>\s*',
                r'<section class="stmt" id="empresa">.*?</section>\s*',
                r'<section><div class="w">\s*<h2 class="c" style="text-align:center">[^<]*<em>Fiore</em>.*?</section>\s*',
                r'<section style="padding-top:0"><div class="w">\s*<span class="eyebrow" style="text-align:center">Cómo trabajamos.*?</section>\s*']:
        h, k = re.subn(pat, '', h, count=1, flags=re.S); assert k == 1, pat
    from logo_parts import HDR, FTR, CSS
    lg = re.findall(r'<a class="logo" href="#">.*?</a>', h, flags=re.S); assert len(lg) == 2
    h = h.replace(lg[0], HDR, 1); h = h.replace(lg[1], FTR, 1)
    h = h.replace('</head>', CSS + '\n</head>', 1)
    h = h.replace('src="img/', f'src="/{SLUG}/img/').replace('url(img/', f'url(/{SLUG}/img/')
    open(p, 'w').write(h)
