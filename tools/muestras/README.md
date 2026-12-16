# Webs de muestra (método de siempre)

Plantilla con la que se hicieron /electricidad-fiore, /serviagua-leon y /pintores-cano. No se publica, porque `scripts/build-public.sh` solo copia las carpetas que tiene en su lista.

## Pasos
1. Crea una carpeta de trabajo fuera del repo, por ejemplo `/tmp/w/<slug>`, con `opt/`.
2. Pon en `href.txt` el enlace de Google Maps. Copia `maps.js` y ejecuta `node maps.js`. Saca `info.txt`, `reviews.json` y `photos.json` (fotos reales de la ficha).
3. Imágenes en `opt/<nombre>.jpg`. Usa fotos reales de la ficha si las hay (recorta marcas de fecha). Si no, usa las de `lib/`, que son de muestra y se pueden repetir. Las fotos reales de Fiore y Rafael Molina no están en `lib/` porque son de esos clientes.
4. Copia un `ejemplos/*/site.py` a tu carpeta y cambia `TEL`, `SLUG`, colores (`pal`), textos e imágenes. Al principio del archivo cambia la ruta de `sys.path` para que apunte a `tools/muestras/reforms`. `gen.py` busca `../randy/icons.json` desde su carpeta, y ya está en el repo.
5. Con `python3 site.py` se genera `site/`. Rutas de imagen absolutas `/<slug>/img/`, para servir en `mhfcleads.com/<slug>/`.
6. Para comprobarlo, sirve la carpeta padre con `python3 -m http.server` y ejecuta `node shot.js http://localhost:PUERTO/<slug>/`. Saca capturas de móvil a 390 de ancho y de escritorio a 1440, sin scroll horizontal y sin errores.
7. Copia `site/` al repo como `<slug>/`. Añade `<slug>` a la línea `cp -r` de `scripts/build-public.sh`. Luego commit y push a `redesign-mhfc-v3`.
8. El push no despliega solo. Hay que lanzar el despliegue a producción a mano con Vercel `create_deployment`: teamId `team_oHfKjSDAIasyLUUsIf7nZLsz`, project `prj_KuMUW2fWNy8SyCoNeaJSWpk7jYhc`, name `mhfc-landing`, `target: production`, gitSource `{type: github, org: zawimuaadcoder, repo: folia_3intento, ref: redesign-mhfc-v3, sha: <commit>}`.
9. Comprueba con curl que `https://mhfcleads.com/<slug>/` y sus imágenes dan 200.

## Iconos
leaf scissors bill clip chat phone map gallery check trash sun clock star route tree grass drop broom shield drops roller bulb shine wheel hand magic2 van magic home temp layers tiles blocks hammer ruler bath calc closet

## Lo que pidió el cliente de Fiore (aplicar por defecto)
- Web más corta y directa. Fiore quitó el bloque `quad`, `stmt`, la segunda fila, «Por qué» y los pasos (mira el `__main__` de `ejemplos/fiore/site.py`).
- Imágenes más bajas (CSS en `ejemplos/fiore/logo_parts.py`).
- Si el cliente tiene logo, vectorízalo (`logo_mk.py`, rayo + texto en Poppins) y úsalo en la cabecera y el pie, con el color de su marca.
