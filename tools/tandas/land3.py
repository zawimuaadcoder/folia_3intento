import json,sys,re
sys.path.insert(0,'.')
import land
land.S.update({
'taller':dict(img='taller',acc='#e0782b',h='Tu coche en buenas manos',sv=[('Mecánica general','Averías, frenos, embrague y suspensión.'),('Revisión y mantenimiento','Aceite, filtros y puesta a punto.'),('Diagnosis','Testigos encendidos y fallos electrónicos.'),('Pre ITV','Lo dejamos listo para pasar la ITV.')],g=['taller']),
'aluminio':dict(img='ventanas',acc='#1f8fd0',h='Aluminio y PVC a medida',sv=[('Ventanas','Correderas y abatibles que aíslan de verdad.'),('Cerramientos','Terrazas, porches y balcones.'),('Puertas','Entrada, balconeras y correderas.'),('Mamparas y barandillas','A medida para tu casa o local.')],g=['ventanas']),
'fisio':dict(img='fisio',acc='#18a37a',h='Vuelve a moverte sin dolor',sv=[('Fisioterapia','Dolor de espalda, cuello y lesiones.'),('Osteopatía','Tratamiento manual para el dolor de origen.'),('Deportiva','Lesiones, sobrecargas y recuperación.'),('Ejercicio terapéutico','Para que el dolor no vuelva.')],g=['fisio']),
'piscinas':dict(img='piscina',acc='#1f8fd0',h='Tu piscina lista para disfrutarla',sv=[('Construcción','Piscinas nuevas a medida.'),('Reformas','Gresite, filtración y puesta al día.'),('Mantenimiento','Agua limpia toda la temporada.'),('Cubiertas','Para usarla más meses al año.')],g=['piscina']),
'dental':dict(img='dental',acc='#2f7de1',h='Tu sonrisa en buenas manos',sv=[('Odontología general','Revisiones, limpiezas y empastes.'),('Implantes','Recupera tus dientes con seguridad.'),('Ortodoncia','Brackets e invisible.'),('Estética dental','Blanqueamiento y carillas.')],g=['dental']),
'clima':dict(img='clima',acc='#2f7de1',h='Fresco en verano y calor en invierno',sv=[('Aire acondicionado','Instalación de splits y conductos.'),('Aerotermia','Calefacción y agua caliente con menos consumo.'),('Mantenimiento','Limpieza y revisión de equipos.'),('Reparaciones','Equipos que no enfrían o pierden agua.')],g=['clima']),
})
land.SEC_LABEL.update({'taller':'Taller mecánico','aluminio':'Aluminio y PVC','fisio':'Fisioterapia','piscinas':'Piscinas','dental':'Clínica dental','clima':'Climatización'})
CLIN={'fisio','dental'}
def build(n,sec,city,ph,label=None):
    out=land.build(n,sec,city,ph)
    if label: out=out.replace(land.SEC_LABEL[sec]+' en '+city,label+' en '+city,1)
    if sec in CLIN:
        out=out.replace('Pide tu presupuesto por WhatsApp y te contestamos lo antes posible.','Pide tu cita por WhatsApp y te contestamos lo antes posible.')
        out=out.replace('<p>Vamos a verlo o nos mandas unas fotos.</p>','<p>Te damos cita el día que mejor te venga.</p>').replace('<p>Te pasamos el presupuesto cerrado y fijamos el día.</p>','<p>Vienes a consulta y te decimos el tratamiento.</p>')
        out=out.replace('Cuéntanos tu caso y te damos presupuesto sin compromiso.','Cuéntanos qué te pasa y te damos cita.').replace('<h2>Así de fácil</h2>','<h2>Pedir cita es fácil</h2>')
    if sec=='taller':
        out=out.replace('<p>Vamos a verlo o nos mandas unas fotos.</p>','<p>Traes el coche y lo revisamos.</p>')
    return out
