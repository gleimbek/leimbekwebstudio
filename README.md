# Leimbek Web Studio

Sitio de [leimbekwebstudio.com](https://leimbekwebstudio.com): inglés en la raíz y español en `/es/`.

Páginas: portada, Services, Products, Projects, How we work, About us y FAQ, cada una en los dos idiomas.

## Qué hay en el repositorio

- `site/` es el sitio ya generado, el mismo que está publicado. Incluye `.htaccess` (redirección a https y a leimbekwebstudio.com sin www, direcciones sin `.html`), `robots.txt` y `sitemap.xml`.
- `generator/` tiene los scripts que producen `site/`: `gen.py` (textos y ajustes sobre el contenido base), `build_ocss.py` (CSS), `export2.py` (exporta las páginas estáticas) y `stage.py` (copia de pruebas con noindex). El contenido base original está en `generator/base/` (`content.py`, `build.py`, `src/`). Los scripts usan rutas de la máquina donde se armó el sitio y hay que ajustarlas para correrlos en otro lado.

PhotoEvent (tarjeta en la portada, sección en Products, enlace en el pie e imágenes `img/photoevent*`) se agregó directamente en `site/`. Si se vuelve a generar el sitio, hay que incluirlo en `generator/`.

## Bot del globo de WhatsApp

`site/bot/` es el asistente que se abre con el globo. Lo carga la última línea de `site/js/site.js`. Si se vuelve a generar el sitio, hay que copiar esa carpeta.

- `kb.json` tiene las respuestas, `catalogo.json` los productos de la tienda y `conocimiento.md` lo que usaría la IA.
- Los clientes llegan por correo y se guardan en `leimbek-bot-datos/clientes.csv`, un nivel arriba de `public_html`.
- La IA está apagada. Para encenderla, la clave va en `leimbek-bot-datos/config.php` del servidor, nunca en este repositorio.
- Si cambias `bot.js` o `bot.css`, sube el número de `v` en `site.js`. El nuevo `site.js` también necesita un número nuevo en las páginas.

## Cómo se publica

Al subir cambios a `main`, el flujo `Publicar sitio` copia `site/` a la rama `public`. La copia en producción se sube a Hostinger como archivo zip; si Hostinger también publica la rama `public`, ambas dan el mismo resultado.

Para verlo en tu computadora:

```
cd site && python -m http.server 8000
```
