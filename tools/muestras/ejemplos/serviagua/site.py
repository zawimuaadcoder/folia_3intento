import sys, os, re
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'reforms'))
import gen
from gen import ic
gen.BASE = os.path.dirname(os.path.abspath(__file__))
TEL = '607 65 70 84'
SLUG = 'serviagua-leon'
C = dict(
    title='Serviagua León · Fontaneros en León',
    desc='Fontanería en León. Reparaciones, instalaciones, baños, calderas y termos. 4,9 en Google. Pide presupuesto por WhatsApp.',
    fonts='https://fonts.googleapis.com/css2?family=Outfit:wght@500;600;700&family=Manrope:wght@400;500;600;700&display=swap',
    pal=dict(ink='#0f1c22', dark='#102830', text='#4f6168', soft='#8a9aa0', acc='#0e7490', acc2='#67e8f9',
             tint='#dff3f7', cream='#f1f7f8', line='#dbe7ea', ov1='rgba(15,28,34,.86)', ov2='rgba(15,28,34,.55)',
             dtext='#bfd0d5', headf='Outfit,system-ui,sans-serif', bodyf='Manrope,system-ui,sans-serif',
             herobg='bano2', ctabg='caldera'),
    wa='34607657084', phone=TEL,
    logo='SERVIAGUA', logo_sub='FONTANERÍA EN LEÓN', logo_ic='drop',
    links=[('servicios', 'Servicios'), ('empresa', 'Nosotros'), ('trabajos', 'Trabajos'), ('faq', 'Preguntas')],
    tag='Fontaneros en León · 4,9 en Google',
    h1='Fontanería bien hecha,<br><em>al precio que te decimos</em>',
    lead='Reparaciones, instalaciones de agua, baños, calderas y termos en León. Trabajo limpio y con el presupuesto cerrado desde el principio.',
    inset='fontanero', inset_alt='Fontanero de Serviagua León reparando una tubería',
    chip_l='<span class="n">4,9</span>17 reseñas<br>en Google',
    chip_r=('map', 'León<br>y alrededores'),
    quad=[('l', 'drop', 'Averías y fugas', 'Goteos, atascos y tuberías rotas.'),
          ('d', 'tiles', 'Instalaciones', 'Fontanería nueva para cocinas, baños y viviendas.'),
          ('d', 'temp', 'Calderas y termos', 'Instalación y cambio de equipos de agua caliente.'),
          ('l', 'bath', 'Baños', 'Platos de ducha, sanitarios y grifería.')],
    side=['termo', 'bano'],
    stmt_h='El fontanero de <em>confianza</em> en León',
    stmt_p='Te decimos el precio antes de empezar y lo cumplimos. <b>Así nos lo cuentan nuestros clientes en Google, plazos cumplidos, trabajo limpio y ni un céntimo más del presupuesto.</b>',
    rows=[dict(eye='Instalaciones', h='Instalaciones complicadas, <em>bien resueltas</em>',
               p='Hacemos instalaciones de fontanería completas en viviendas y locales, también las que tienen su dificultad. Con plazos claros y presupuesto cerrado.',
               list=['Instalaciones de agua y desagües', 'Reformas de fontanería en cocinas y baños', 'Presupuesto cerrado antes de empezar'],
               img='bano2', alt='Baño reformado', pill_ic='check', pill='Plazos cumplidos', pill_s='y sin sorpresas en el precio',
               btn='Pedir presupuesto', wa='Hola, quiero presupuesto para una instalación de fontanería'),
          dict(eye='Reparaciones', h='Averías resueltas <em>sin demoras</em>',
               p='Fugas, atascos, cisternas, grifos o termos que fallan. Vamos, te decimos qué pasa y lo dejamos arreglado y recogido.',
               list=['Fugas y tuberías rotas', 'Atascos y desagües', 'Calderas, termos y calentadores'],
               img='caldera', alt='Instalación de caldera', pill_ic='temp', pill='Agua caliente', pill_s='calderas y termos',
               btn='Tengo una avería', wa='Hola, tengo una avería de fontanería, ¿podéis venir?')],
    svc_mode='icon', svc_h='Lo que <em>hacemos</em>',
    svc=[('drop', 'Reparaciones', 'Fugas, atascos, grifos y cisternas.'),
         ('tiles', 'Instalaciones', 'Agua y desagües en pisos y locales.'),
         ('bath', 'Baños', 'Platos de ducha, sanitarios y grifería.'),
         ('temp', 'Calderas y termos', 'Instalación y sustitución.'),
         ('home', 'Viviendas y locales', 'Trabajos pequeños y obras completas.'),
         ('bill', 'Presupuesto cerrado', 'Sabes el precio antes de empezar.')],
    also='Trabajamos en <b>León y alrededores</b>, en viviendas, comunidades y locales.',
    why_h='¿Por qué <em>Serviagua</em>?',
    why=[('bill', 'Sin sorpresas', 'El precio que te damos es el que pagas.'),
         ('clock', 'Plazos cumplidos', 'Te decimos cuándo terminamos y lo cumplimos.'),
         ('broom', 'Trabajo limpio', 'Cuidadosos en tu casa y todo recogido al terminar.')],
    band_img='fontanero', band_h='Así nos valoran <em>nuestros clientes</em>',
    band_p='«Nuestra instalación era bastante complicada y la dejaron perfecta. Cumplieron los plazos al milímetro, y ni un céntimo más del presupuesto inicial.» <b>Marce, reseña en Google</b>',
    stats=[('4,9' + ic('star'), 'valoración<br>en Google'), ('17', 'reseñas<br>de clientes')],
    steps_h='Así de <em>fácil</em>',
    steps=[('chat', 'Nos escribes', 'Por WhatsApp o por teléfono. Si mandas una foto, mejor.'),
           ('bill', 'Te damos precio', 'Lo vemos y te damos presupuesto cerrado.'),
           ('hammer', 'Lo hacemos', 'En el plazo acordado y dejándolo todo limpio.')],
    gal=[('w2 t2', 'bano2', 'Baño reformado'), ('', 'termo', 'Termo eléctrico'), ('t2', 'fontanero', 'Reparación de tuberías'),
         ('', 'caldera', 'Caldera'), ('w2', 'bano', 'Plato de ducha')],
    faq=[('¿En qué zonas trabajáis?', 'En León y alrededores. Pregúntanos por tu zona.'),
         ('¿El presupuesto tiene compromiso?', 'No. Nos cuentas qué necesitas y te damos precio. Tú decides después.'),
         ('¿Hacéis instalaciones completas?', 'Sí. Desde una reparación pequeña hasta la fontanería completa de una vivienda o un local.'),
         ('¿Cambiáis calderas y termos?', 'Sí. Instalamos y sustituimos calderas, calentadores y termos.'),
         ('¿Cómo pido presupuesto?', f'Escríbenos por WhatsApp al {TEL} con una foto de lo que necesitas.')],
    cta_h='¿Tienes una <em>avería</em>?', cta_p='Mándanos una foto por WhatsApp y te decimos cómo lo solucionamos.',
    fsub='Fontanería en León y alrededores.',
    addr='León<br>y alrededores', mapq='León, España',
    legal='Serviagua León',
)
if __name__ == '__main__':
    out = os.path.join(gen.BASE, 'site')
    gen.build(C, out)
    p = os.path.join(out, 'index.html'); h = open(p).read()
    h = h.replace('src="img/', f'src="/{SLUG}/img/').replace('url(img/', f'url(/{SLUG}/img/')
    open(p, 'w').write(h)
