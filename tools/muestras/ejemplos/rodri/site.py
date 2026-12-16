import sys, os, re
sys.path.insert(0, '/home/user/folia_3intento/tools/muestras/reforms')
sys.path.insert(0, '/home/user/folia_3intento/tools/muestras/ejemplos/fiore')
import gen
from gen import ic
gen.BASE = os.path.dirname(os.path.abspath(__file__))
TEL = '614 09 72 43'
SLUG = 'mantenimiento-rodri'
C = dict(
    title='Mantenimiento Rodri · Jardinero en Torrevieja',
    desc='Mantenimiento Rodri, jardinero en Torrevieja. Mantenimiento de jardines, corte de césped, poda y desbroce. 5,0 en Google. Escríbenos por WhatsApp.',
    fonts='https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap',
    pal=dict(ink='#13201a', dark='#14301f', text='#4d5a52', soft='#86928b', acc='#2e8b3e', acc2='#8fd99a',
             tint='#e5f4e7', cream='#f4f9f4', line='#d9eadb', ov1='rgba(12,34,20,.86)', ov2='rgba(12,34,20,.5)',
             dtext='#c6d6ca', headf='Outfit,system-ui,sans-serif', bodyf='Manrope,system-ui,sans-serif',
             herobg='jardineria', ctabg='piscina'),
    wa='34614097243', phone=TEL,
    logo='RODRI', logo_sub='MANTENIMIENTO', logo_ic='tree',
    links=[('servicios', 'Servicios'), ('trabajos', 'Trabajos'), ('faq', 'Preguntas'), ('contacto', 'Contacto')],
    tag='Jardinero en Torrevieja',
    h1='Tu jardín cuidado<br><em>sin que tengas que preocuparte</em>',
    lead='Mantenimiento de jardines, corte de césped, poda y desbroce en Torrevieja. Escríbenos por WhatsApp y te decimos algo.',
    inset='tcasa', inset_alt='Jardín con césped recién cortado',
    chip_l='<span class="n">5,0</span>valoración<br>en Google',
    chip_r=('map', 'Torrevieja<br>y alrededores'),
    quad=[('l', 'leaf', 'x', 'x')] * 4,
    side=['terraza', 'casa'],
    stmt_h='x', stmt_p='x',
    rows=[dict(eye='Mantenimiento', h='Poda, césped y setos <em>siempre a punto</em>',
               p='Cortamos el césped, podamos árboles y setos y desbrozamos parcelas. Nos mandas fotos por WhatsApp y te damos presupuesto.',
               list=['Mantenimiento de jardines', 'Poda de árboles y setos', 'Corte de césped y desbroce'],
               img='seto', alt='Jardinero recortando un seto', pill_ic='leaf', pill='Jardines cuidados', pill_s='en Torrevieja y alrededores',
               btn='Pedir presupuesto', wa='Hola, quiero presupuesto para el mantenimiento de mi jardín')],
    svc_mode='icon', svc_h='Lo que <em>hacemos</em>',
    svc=[('leaf', 'Mantenimiento', 'Cuidamos tu jardín para que esté siempre bien.'),
         ('grass', 'Corte de césped', 'Césped cortado y bien rematado.'),
         ('tree', 'Poda', 'Poda de árboles y setos.'),
         ('scissors', 'Desbroce', 'Limpieza de hierbas en jardines y parcelas.')],
    also='Trabajamos en <b>Torrevieja y alrededores</b>. Te atendemos por <b>WhatsApp</b>.',
    why_h='x', why=[('check', 'x', 'x')],
    band_img='casa', band_h='Un jardín bonito <em>todo el año</em>',
    band_p='Nos encargamos del trabajo duro para que tú solo tengas que disfrutar de tu casa. <b>Mándanos una foto de tu jardín por WhatsApp.</b>',
    stats=[('5,0' + ic('star'), 'valoración<br>en Google')],
    steps_h='x', steps=[('phone', 'x', 'x')],
    gal=[('w2 t2', 'tcasa', 'Jardín con césped'), ('', 'seto', 'Poda de setos'), ('t2', 'terraza', 'Terraza con plantas'),
         ('', 'casa', 'Casa con macetas'), ('w2', 'piscina', 'Jardín con piscina')],
    faq=[('¿Qué trabajos hacéis?', 'Mantenimiento de jardines, corte de césped, poda de árboles y setos y desbroce.'),
         ('¿En qué zonas trabajáis?', 'En Torrevieja y alrededores. Pregúntanos por tu zona.'),
         ('¿Me dais presupuesto antes?', 'Sí. Mándanos fotos del jardín por WhatsApp y te decimos el precio antes de empezar.'),
         ('¿Cómo os contacto?', 'Escríbenos por WhatsApp al ' + TEL + '. Es lo más rápido.')],
    cta_h='¿Tu jardín necesita <em>un repaso</em>?', cta_p='Mándanos una foto por WhatsApp y te decimos algo.',
    fsub='Jardinero en Torrevieja. Mantenimiento de jardines, poda, césped y desbroce.',
    addr='Calle del Huerto<br>03181 Torrevieja, Alicante', mapq='Mantenimiento Rodri, Calle del Huerto, Torrevieja',
    legal='Mantenimiento Rodri',
)
if __name__ == '__main__':
    out = os.path.join(gen.BASE, 'site')
    gen.build(C, out)
    p = os.path.join(out, 'index.html'); h = open(p).read()
    s = 'Fotos de muestra. En tu web irían las fotos de tus obras.'; assert h.count(s) == 1
    h = h.replace(s, 'Fotos de muestra. En tu web irían las fotos de tus trabajos.')
    for pat in [r'<section style="padding-bottom:60px"><div class="w"><div class="quad">.*?</section>\s*',
                r'<section class="stmt" id="empresa">.*?</section>\s*',
                r'<section><div class="w">\s*<h2 class="c" style="text-align:center">x</h2>.*?</section>\s*',
                r'<section style="padding-top:0"><div class="w">\s*<span class="eyebrow" style="text-align:center">Cómo trabajamos.*?</section>\s*']:
        h, k = re.subn(pat, '', h, count=1, flags=re.S); assert k == 1, pat
    from logo_parts import CSS
    h = h.replace('</head>', CSS.replace('.logo.lg svg{height:40px;width:auto;display:block}\nfooter .logo.lg svg{height:44px}\n', '') + '\n</head>', 1)
    h = h.replace('src="img/', f'src="/{SLUG}/img/').replace('url(img/', f'url(/{SLUG}/img/')
    open(p, 'w').write(h)
