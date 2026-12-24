import os, re, shutil, zipfile, glob
SRC = '/home/claude/export/site'
ST = '/tmp/stage'
OUT = '/home/claude/export/prueba-leimbekwebstudio.zip'
shutil.rmtree(ST, ignore_errors=True)
shutil.copytree(SRC, ST)
if os.path.exists(ST + '/LEEME.txt'):
    os.remove(ST + '/LEEME.txt')
for f in glob.glob(ST + '/**/*.html', recursive=True):
    if f.endswith('/404.html'):
        continue
    h = open(f).read()
    if 'name="robots"' not in h:
        h = h.replace('<head>', '<head><meta name="robots" content="noindex,nofollow">', 1)
    open(f, 'w').write(h)
from PIL import Image
for n, px in (('/apple-touch-icon.png', None), ('/img/icon-512.png', None)):
    p = ST + n
    if os.path.exists(p):
        im = Image.open(p).convert('RGBA')
        q = im.quantize(colors=128, method=Image.FASTOCTREE, dither=Image.NONE)
        q.save(p, optimize=True)
open(ST + '/robots.txt', 'w').write('User-agent: *\nDisallow: /\n')
ht = open(ST + '/.htaccess').read()
if 'X-Robots-Tag' not in ht:
    ht = ht.replace('<IfModule mod_headers.c>', '<IfModule mod_headers.c>\nHeader always set X-Robots-Tag "noindex, nofollow"', 1)
    open(ST + '/.htaccess', 'w').write(ht)
if os.path.exists(OUT):
    os.remove(OUT)
with zipfile.ZipFile(OUT, 'w', zipfile.ZIP_DEFLATED) as z:
    for root, _, files in os.walk(ST):
        for n in files:
            p = os.path.join(root, n)
            z.write(p, os.path.relpath(p, ST))
print(os.path.getsize(OUT))
