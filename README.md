# Leimbek Web Studio

Sitio de [leimbekwebstudio.com](https://leimbekwebstudio.com): inglés en la raíz y español en `/es/`.

## Cómo se publica

1. Los textos de las dos versiones están en `build.py` (diccionario `C`). Los estilos, el script, las fuentes y las imágenes están en `src/`.
2. Al fusionar cambios en `main`, el flujo `Publicar sitio` corre `python build.py` y deja la página lista en la rama `public`.
3. Hostinger publica la rama `public` en `public_html`.

Para verla en tu computadora:

```
python build.py
cd dist && python -m http.server 8000
```

Las imágenes para compartir (`src/img/og-en.png` y `og-es.png`) se generan solo si faltan. Para rehacerlas, bórralas y corre `python build.py`.
