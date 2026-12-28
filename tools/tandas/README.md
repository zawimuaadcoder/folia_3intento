# Tandas de WhatsApp España (método de siempre)

Negocios sin web en Google Maps, con móvil, a los que se manda una muestra de web gratis. Así se hizo la tanda 7 (16 dic). Las búsquedas de ejemplo están en `ejemplo_tanda7/`.

## Pasos
1. **Exclusiones.** Crea `known.txt` (un teléfono de 9 cifras por línea) con todos los teléfonos que salen en las notas del vault de José (`Proyectos/Cash rápido/Lista WhatsApp*.md` y demás). No se sube al repo.
2. **Búsquedas.** Un JSON con frases «<sector> en <ciudad>» (ver `ejemplo_tanda7/q0.json`). Ciudades NUEVAS, que no estén en `ciudades_usadas.txt`.
3. **Listar.** `node list.js q0.json l0.json` (Google Maps con Playwright). Despacio.
4. **Filtrar.** `python3 filt.py` lee `l*.json` y `known.txt` y saca `cand.json`. Quita los que tienen web, sin móvil, cadenas y conocidos. Se queda con fichas recientes (id de Maps 11v a 12).
5. **Revisar.** Elige más de los que necesitas, variados en sector y ciudad (`pick.json`), y pásalos por `node rev.js pick.json rev.json` para confirmar en la ficha que no tienen web.
6. **Selección.** `sel.json`, lista de `{show, sector, city, phone, href, orig}`.
7. **Muestras.** `land3.build(nombre, sector, ciudad, teléfono)` devuelve el HTML de la muestra de móvil (sectores en `land.py` y `land3.py`, imágenes en `img/`). Guarda `site_01.html`, `site_02.html`…
8. **Capturas.** `node shot.js sel.json capturas`.
9. **Página de envío.** HTML con un array `R` de `{n,c,s,p,m,img}`, clave de `localStorage` propia, botón que abre WhatsApp con el mensaje, botón de copiar, casilla de enviado y la captura de la muestra. Se publica como Artifact.
10. **Registro.** Apunta la tanda en el vault y añade las ciudades a `ciudades_usadas.txt`.
