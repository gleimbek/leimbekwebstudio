# Leimbek Web Studio

Sitio de [leimbekwebstudio.com](https://leimbekwebstudio.com): inglés en la raíz y español en `/es/`.

Páginas: portada, Services, Products, Projects, How we work, About us y FAQ, cada una en los dos idiomas.

## Qué hay en el repositorio

- `site/` es el sitio ya generado, el mismo que está publicado. Incluye `.htaccess` (redirección a https y a leimbekwebstudio.com sin www, direcciones sin `.html`), `robots.txt` y `sitemap.xml`.
- `generator/` tiene los scripts que producen `site/`: `gen.py` (textos y ajustes sobre el contenido base), `build_ocss.py` (CSS), `export2.py` (exporta las páginas estáticas) y `stage.py` (copia de pruebas con noindex). El contenido base original está en `generator/base/` (`content.py`, `build.py`, `src/`). Los scripts usan rutas de la máquina donde se armó el sitio y hay que ajustarlas para correrlos en otro lado.

PhotoEvent (tarjeta en la portada, sección en Products, enlace en el pie e imágenes `img/photoevent*`) se agregó directamente en `site/`. Si se vuelve a generar el sitio, hay que incluirlo en `generator/`.

## Cómo se publica

Al subir cambios a `main`, el flujo `Publicar sitio` copia `site/` a la rama `public`. La copia en producción se sube a Hostinger como archivo zip; si Hostinger también publica la rama `public`, ambas dan el mismo resultado.

Para verlo en tu computadora:

```
cd site && python -m http.server 8000
```
