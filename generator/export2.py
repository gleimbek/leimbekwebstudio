"""Genera el zip estático del demo: 8 páginas en inglés y 8 en español, con enlaces reales, formulario que usa los datos y selector de idioma."""
import sys, os, shutil, json, re
sys.path.insert(0, '/home/claude/gen')
import gen

OUTDIR = '/home/claude/export/site'
SRC = '/home/claude/src/site/src/img/'
XSRC = '/home/claude/export/extra/'
EXT = {'jesse': 'jesse.webp', 'passport-icon': 'passport-icon.webp', 'logo': 'logo-full.jpg', 'holago-icon': 'holago-icon.webp', 'leimbek-shop-icon': 'leimbek-shop-icon.webp', 'multipad-mark': 'multipad-mark.svg', 'logo-anim-final': 'logo-anim-final.webp', 'logo-anim': 'logo-anim.mp4', 'logo-anim-webm': 'logo-anim.webm'}

FILES = {
 'en': {'home': 'index.html', 'services': 'services.html', 'products': 'products.html', 'projects': 'projects.html',
        'process': 'how-we-work.html', 'about': 'about.html', 'faq': 'faq.html', 'privacy': 'privacy.html'},
 'es': {'home': 'index.html', 'services': 'servicios.html', 'products': 'productos.html', 'projects': 'proyectos.html',
        'process': 'como-trabajamos.html', 'about': 'nosotros.html', 'faq': 'preguntas.html', 'privacy': 'privacidad.html'},
}
DIR = {'en': '', 'es': 'es/'}
PREFIX = {'en': '/img/', 'es': '/img/'}
OTHER = {'en': 'es', 'es': 'en'}
FSRC = '/home/claude/src/site/src/fonts/'
FONTS = ['cormorant-garamond-latin-wght-normal.woff2','cinzel-latin-wght-normal.woff2','source-sans-3-latin-wght-normal.woff2']
def _ff(pre):
    return ('@font-face{font-family:"Cormorant";src:url("%sfonts/cormorant-garamond-latin-wght-normal.woff2") format("woff2");font-weight:300 700;font-display:swap}'
            '@font-face{font-family:"Cinzel";src:url("%sfonts/cinzel-latin-wght-normal.woff2") format("woff2");font-weight:400 700;font-display:swap}'
            '@font-face{font-family:"Source Sans";src:url("%sfonts/source-sans-3-latin-wght-normal.woff2") format("woff2");font-weight:200 900;font-display:swap}') % (pre, pre, pre)
OCSS = open('/home/claude/gen/orig.css').read()
FONTCSS = {'en': _ff('/'), 'es': _ff('/')}

MAXW = {'kon.webp': 840, 'jc-sitio.webp': 840, 'guille-m.webp': 170, 'fenix.webp': 132, 'jesse.webp': 640, 'gustavo.webp': 640, 'jesse-home.webp': 640, 'gustavo-home.webp': 640, 'gustavo-about.webp': 640, 'jesse-about.webp': 640}
for _n in ('devportal-m','guille-m','holago-m','kon-m','leimbek-shop-m','passport-m'): MAXW[_n + '.webp'] = 170
for _n in ('holago-curso','passport-cursos','leimbek-shop-inicio','devportal-cursos'): MAXW[_n + '.webp'] = 1120
for _n in ('devportal','guille-autos','holago','jc-citas','multipad-aula','multipad','leimbek-shop-store','leimbek-shop','passport'): MAXW[_n + '.webp'] = 900
cur = {'lang': 'en'}
copied = set()
def U(name):
    k = os.path.splitext(name)[0]
    f = EXT.get(k) or k + '.webp'
    if f not in copied:
        shutil.copy((XSRC if os.path.exists(XSRC + f) else SRC) + f, f'{OUTDIR}/img/{f}')
        copied.add(f)
        if f in MAXW:
            from PIL import Image
            im = Image.open(f'{OUTDIR}/img/{f}')
            if im.width > MAXW[f]:
                im = im.resize((MAXW[f], round(im.height * MAXW[f] / im.width)), Image.LANCZOS)
                im.save(f'{OUTDIR}/img/{f}', 'WEBP', quality=78)
    return PREFIX[cur['lang']] + f
gen.U = U
gen.EXPORT = True

def fix_header(h):
    h = re.sub(r'<sc-if value="\{\{ menu \}\}"[^>]*>\s*<nav class="mpanel"', '<nav class="mpanel" id="mp" hidden', h)
    h = h.replace('</nav>\n</sc-if>', '</nav>')
    return h.replace('aria-expanded="{{ menu }}" onClick="{{ toggle }}"', 'aria-expanded="false" id="bg"')

def hrefs(lang, key):
    d = {k: route(lang, k) for k in FILES[lang]}
    for it in gen.C.T[lang]['services']['items']:
        d['svc:' + it['id']] = route(lang, 'services') + '#' + it['id']
    d['lang'] = route(OTHER[lang], key)
    if key != 'privacy':
        d['url'] = gen.C.SITE + gen.C.ROUTES[key][lang]
    return d

JS = """(function(){
var b=document.getElementById("bg"),m=document.getElementById("mp");
function setMenu(open){m.hidden=!open;b.setAttribute("aria-expanded",String(open))}
b.addEventListener("click",function(){setMenu(m.hidden)});
document.addEventListener("click",function(ev){if(!m.hidden&&!m.contains(ev.target)&&!b.contains(ev.target))setMenu(false)});
m.addEventListener("click",function(ev){if(ev.target.closest("a"))setMenu(false)});
document.addEventListener("keydown",function(ev){if(ev.key==="Escape"&&!m.hidden){setMenu(false);b.focus()}});
document.addEventListener("focusin",function(ev){if(!m.hidden&&!m.contains(ev.target)&&!b.contains(ev.target))setMenu(false)});
if(window.matchMedia){var mq=matchMedia("(min-width:1141px)"),cl=function(){if(mq.matches&&!m.hidden)setMenu(false)};if(mq.addEventListener)mq.addEventListener("change",cl);else mq.addListener(cl)}
var cfe=document.getElementById("cfg"),CF=cfe?JSON.parse(cfe.textContent):null,cf=document.getElementById("cf"),er=document.getElementById("cf-err");
if(cf&&CF){;cf.addEventListener("click",function(ev){
var t=ev.target.closest("[data-send]");if(!t)return;
var bad=[];["f-name","f-msg"].forEach(function(id){var f=document.getElementById(id);if(!f.value.trim()){f.setAttribute("aria-invalid","true");bad.push(f)}else f.removeAttribute("aria-invalid")});
if(bad.length){bad.forEach(function(f){f.setAttribute("aria-describedby","cf-err")});var nm=bad.map(function(f){return f.dataset.err}).join(", ");er.textContent="";er.hidden=false;setTimeout(function(){er.textContent=(document.documentElement.lang==="es"?"Falta: ":"Missing: ")+nm},50);bad[0].focus();return}
er.hidden=true;
var L=[CF.intro,""];CF.rows.forEach(function(r){var v=document.getElementById(r[1]).value.trim();if(v)L.push(r[0]+": "+v)});
var msg=L.join("\\n");
if(t.dataset.send==="wa"){window.open("https://wa.me/"+CF.wa+"?text="+encodeURIComponent(msg),"_blank","noopener")}
else{location.href="mailto:"+CF.mail+"?subject="+encodeURIComponent(CF.subject)+"&body="+encodeURIComponent(msg)}})}
["f-name","f-msg"].forEach(function(id){var f=document.getElementById(id);if(f)f.addEventListener("input",function(){if(f.value.trim()){f.removeAttribute("aria-invalid");f.removeAttribute("aria-describedby");if(er&&!document.querySelector("#cf [aria-invalid]"))er.hidden=true}})});
var st=document.getElementById("copystat");
document.querySelectorAll("[data-copy]").forEach(function(c){c.addEventListener("click",function(){
var u=c.dataset.copy,ok=function(){if(st){st.textContent=c.dataset.done;setTimeout(function(){st.textContent=""},3000)}};
if(navigator.clipboard&&navigator.clipboard.writeText){navigator.clipboard.writeText(u).then(ok,function(){window.prompt("",u)})}else{window.prompt("",u)}})});
var v=document.querySelector("video.o-logovid"),pb=document.getElementById("vpause");
if(v){var rm=window.matchMedia&&matchMedia("(prefers-reduced-motion: reduce)").matches,sd=navigator.connection&&navigator.connection.saveData;
if(rm||sd){if(pb)pb.hidden=true;v.preload="metadata"}
else if("IntersectionObserver" in window){new IntersectionObserver(function(es,o){if(es[0].isIntersecting){o.disconnect();var go=function(){v.play().catch(function(){})};if(document.readyState==="complete")go();else window.addEventListener("load",go)}}).observe(v)}else{v.play().catch(function(){})}
if(pb)v.addEventListener("ended",function(){pb.textContent=pb.dataset.play});
if(pb)pb.addEventListener("click",function(){if(v.ended){v.currentTime=0}if(v.paused){v.play();pb.textContent=pb.dataset.pause}else{v.pause();pb.textContent=pb.dataset.play}})}
})();
/* Bot del globo de WhatsApp (site/bot/). Si cambias bot.js o bot.css, sube el número de v. */
(function(){var s=document.createElement("script");s.src="/bot/bot.js?v=1";document.body.appendChild(s)})();
"""

ERR = {'en': 'Fill in your name and your message to continue.', 'es': 'Escribe tu nombre y tu mensaje para continuar.'}
SKIP = {'en': 'Skip to main content', 'es': 'Saltar al contenido principal'}
BASE = 'https://leimbekwebstudio.com'
PRIV_ROUTE = {'en': '/privacy/', 'es': '/es/privacidad/'}
def route(lang, key):
    return gen.C.ROUTES[key][lang] if key in gen.C.ROUTES else PRIV_ROUTE[lang]
PAGE_KEYS = ['home', 'services', 'products', 'projects', 'process', 'about', 'faq', 'privacy']
PRIV_DESC = {'en': 'What this website does with your information: no cookies, no analytics, and we only store the details you leave in the chat assistant.',
             'es': 'Qué hace este sitio con tu información: sin cookies ni analítica, y solo guardamos los datos que dejas en el asistente del chat.'}
OGDESC = {'en': 'Websites, booking systems and online stores for small businesses and schools.', 'es': 'Sitios web, sistemas de citas y tiendas en línea para pequeños negocios y escuelas.'}

DESC_OVR = {
 ('en', 'products'): 'Platforms we built and run: HolaGo Spanish course, Passport to English, the free Multipad code editor and the Leimbek Shop digital store.',
 ('es', 'products'): 'Plataformas que creamos y operamos: curso de español HolaGo, Passport to English, el editor de código gratis Multipad y la tienda digital Leimbek Shop.',
 ('en', 'faq'): 'Prices, timelines, domains, hosting and support: answers to what businesses ask before ordering a website. Still unsure? Message us on WhatsApp.',
 ('es', 'faq'): 'Precios, tiempos, dominio, hosting y soporte: las respuestas a lo que preguntan los negocios antes de pedir un sitio. ¿Dudas? Escríbenos por WhatsApp.',
 ('en', 'about'): 'Leimbek Web Studio is a web design and development studio in Las Vegas, Nevada. Meet the team and how we work with businesses in English and Spanish.',
 ('es', 'about'): 'Leimbek Web Studio es un estudio de diseño y desarrollo web en Las Vegas, Nevada. Conoce al equipo y cómo trabajamos con negocios en español e inglés.',
}
TITLES = {
 'en': {'home': 'Web design in Las Vegas | Leimbek Web Studio', 'services': 'Web design, booking and online stores | Leimbek Web Studio', 'products': 'Courses, code editor and digital store | Leimbek Web Studio',
        'projects': 'Website and app projects we built | Leimbek Web Studio', 'process': 'How we build your website, step by step | Leimbek Web Studio',
        'about': 'About us: web studio in Las Vegas | Leimbek Web Studio', 'faq': 'Web design FAQ: proposal, domain, support | Leimbek Web Studio'},
  'es': {'home': 'Diseño web en Las Vegas | Leimbek Web Studio', 'services': 'Diseño web, citas y tiendas en línea | Leimbek Web Studio', 'products': 'Cursos, editor de código y tienda | Leimbek Web Studio',
        'projects': 'Proyectos web y apps que hicimos | Leimbek Web Studio', 'process': 'Cómo construimos tu sitio web | Leimbek Web Studio',
        'about': 'Nosotros: estudio web en Las Vegas | Leimbek Web Studio', 'faq': 'FAQ de diseño web: propuesta, dominio y soporte | Leimbek Web Studio'},
}

import hashlib as _hl
JSV = _hl.md5(JS.encode()).hexdigest()[:8]
PRECONN = '<link rel="preconnect" href="https://shop.leimbekwebstudio.com">'
def _allcss():
    return FONTCSS['en'] + gen.CSS + OCSS + '.mpanel[hidden]{display:none}'
import hashlib as _h
CSSV = ''
def jsonld(lang, key, title):
    T = gen.T
    org = {"@type": "ProfessionalService", "@id": BASE + "/#org", "name": "Leimbek Web Studio", "url": BASE + "/",
           "image": BASE + "/img/og.jpg", "logo": BASE + "/img/icon-512.png", "email": gen.EMAIL, "telephone": "+17256001802",
           "areaServed": [{"@type": "Country", "name": "United States"}, {"@type": "Place", "name": "Latin America"}], "knowsLanguage": ["en", "es", "pt"],
           "address": {"@type": "PostalAddress", "addressLocality": "Las Vegas", "addressRegion": "NV", "addressCountry": "US"},
           "sameAs": ["https://instagram.com/leimbekwebstudio", "https://www.tiktok.com/@leimbek.webstudio", "https://www.youtube.com/@LeimbekWebStudio", "https://www.linkedin.com/company/leimbek-web-studio", "https://www.facebook.com/profile.php?id=61597253277260"]}
    out = []
    if key == 'home':
        out.append(dict({"@context": "https://schema.org"}, **org))
        out.append({"@context": "https://schema.org", "@type": "WebSite", "@id": BASE + route(lang, 'home') + "#website", "url": BASE + route(lang, 'home'), "name": "Leimbek Web Studio", "inLanguage": lang, "publisher": {"@id": BASE + "/#org"}})
    if key == 'about':
        out.append({"@context": "https://schema.org", "@type": "AboutPage", "url": BASE + route(lang, key), "inLanguage": lang, "about": {"@type": "ProfessionalService", "@id": BASE + "/#org", "name": "Leimbek Web Studio"}})
    if key != 'home':
        home = {'en': 'Home', 'es': 'Inicio'}[lang]
        out.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": home, "item": BASE + route(lang, 'home')},
            {"@type": "ListItem", "position": 2, "name": title.split(' | ')[0], "item": BASE + route(lang, key)}]})
    if key == 'services':
        for it in T['services']['items']:
            out.append({"@context": "https://schema.org", "@type": "Service", "name": it['h'], "description": it['d'], "url": BASE + route(lang, "services") + "#" + it["id"], "provider": {"@type": "ProfessionalService", "@id": BASE + "/#org", "name": "Leimbek Web Studio", "url": BASE + "/"}, "areaServed": [{"@type": "Country", "name": "United States"}, {"@type": "Place", "name": "Latin America"}]})
    if key == 'faq':
        qa = [q for _, qas in T['faq']['groups'] for q in qas]
        out.append({"@context": "https://schema.org", "@type": "FAQPage", "inLanguage": lang, "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qa]})
    return ''.join('<script type="application/ld+json">' + json.dumps(o, ensure_ascii=False).replace('</', '<\\/') + '</script>' for o in out)

def post(html, lang):
    """width/height, lazy loading and LCP priority for images that lack them."""
    from PIL import Image
    pre = PREFIX[lang]
    head, sep, rest = html.partition('</header>')
    def fix(m, state={'n': 0}):
        tag = m.group(0)
        src = re.search(r'src="([^"]+)"', tag)
        if not src: return tag
        path = OUTDIR + '/img/' + os.path.basename(src.group(1))
        if os.path.exists(path) and not path.endswith('.svg') and 'src="/img/' in tag:
            try:
                w, h = Image.open(path).size
                tag = re.sub(r' (width|height)="\d+"', '', tag)
                tag = tag.replace('<img ', f'<img width="{w}" height="{h}" ', 1)
            except Exception: pass
        state['n'] += 1
        if 'loading=' not in tag and 'fetchpriority' not in tag:
            tag = tag.replace('<img ', '<img fetchpriority="high" ', 1) if state['n'] == 1 else (tag.replace('<img ', '<img loading="lazy" ', 1) if state['n'] > (2 if 'o-clogo' in html else 3) else tag)
        return tag
    _m, _sep, _f = rest.partition('<footer')
    if 'o-pjs' in _m: fix.__defaults__[0]['n'] = 10
    _m = re.sub(r'<img [^>]*>', fix, _m)
    fix.__defaults__[0]['n'] = 10
    _f = re.sub(r'<img [^>]*>', fix, _f)
    rest = _m + _sep + _f
    fix.__defaults__[0]['n'] = 0
    head = re.sub(r'<img [^>]*>', lambda m: m.group(0) if 'width=' in m.group(0) else m.group(0).replace('<img ', '<img width="66" height="64" ', 1), head)
    def srcset(m):
        t = m.group(0)
        s = re.search(r'src="/img/([^"]+)\.webp"', t)
        if not s or 'srcset' in t: return t
        p = OUTDIR + '/img/' + s.group(1) + '.webp'
        if not os.path.exists(p): return t
        im = Image.open(p)
        if im.size[0] < 700: return t
        p2 = OUTDIR + '/img/' + s.group(1) + '-480.webp'
        if not os.path.exists(p2):
            im.resize((480, round(im.size[1] * 480 / im.size[0])), Image.LANCZOS).save(p2, 'WEBP', quality=75, method=6)
        p3 = OUTDIR + '/img/' + s.group(1) + '-720.webp'
        if im.size[0] > 800 and not os.path.exists(p3):
            im.resize((720, round(im.size[1] * 720 / im.size[0])), Image.LANCZOS).save(p3, 'WEBP', quality=75, method=6)
        mid = ('/img/%s-720.webp 720w, ' % s.group(1)) if im.size[0] > 800 else ''
        return t.replace('<img ', '<img srcset="/img/%s-480.webp 480w, %s/img/%s.webp %dw" sizes="%s" ' % (s.group(1), mid, s.group(1), im.size[0], (('(min-width:901px) 566px, 92vw' if s.group(1) in ('holago', 'devportal') else '(min-width:901px) 380px, 92vw') if 'o-svc' in t else '(min-width:1100px) 566px, (min-width:641px) 566px, 92vw' if s.group(1) in ('holago-curso','devportal-cursos') else '(min-width:1100px) 300px, (min-width:641px) 94vw, 92vw')), 1)
    rest = re.sub(r'<article class="o-(?:pj|svc)"><img [^>]*>', srcset, rest)
    def gen_srcset(m):
        t = m.group(0)
        if 'srcset' in t: return t
        s = re.search(r'src="/img/([^"]+)\.webp"', t)
        if not s or (s.group(1).endswith('-480') or s.group(1).endswith('-720')): return t
        p = OUTDIR + '/img/' + s.group(1) + '.webp'
        if not os.path.exists(p): return t
        im = Image.open(p)
        if im.size[0] < 700: return t
        p2 = OUTDIR + '/img/' + s.group(1) + '-480.webp'
        if not os.path.exists(p2):
            im.resize((480, round(im.size[1] * 480 / im.size[0])), Image.LANCZOS).save(p2, 'WEBP', quality=75, method=6)
        p3 = OUTDIR + '/img/' + s.group(1) + '-720.webp'
        if im.size[0] > 800 and not os.path.exists(p3):
            im.resize((720, round(im.size[1] * 720 / im.size[0])), Image.LANCZOS).save(p3, 'WEBP', quality=75, method=6)
        mid = ('/img/%s-720.webp 720w, ' % s.group(1)) if im.size[0] > 800 else ''
        return t.replace('<img ', '<img srcset="/img/%s-480.webp 480w, %s/img/%s.webp %dw" sizes="(min-width:1100px) 560px, 92vw" ' % (s.group(1), mid, s.group(1), im.size[0]), 1)
    rest = re.sub(r'<img [^>]*>', gen_srcset, rest)
    rest = re.sub(r'<figure class="o-showcase".*?</figure>', lambda m: m.group(0).replace(' loading="lazy"', ''), rest, flags=re.S)
    rest = re.sub(r'<img (?![^>]*loading=)([^>]*src="/img/[^"]*-m\.webp"[^>]*)>', r'<img loading="lazy" \1>', rest)
    rest = re.sub(r'<(ul|ol)( [^>]*)?>', lambda m: m.group(0) if 'role=' in m.group(0) else '<%s%s role="list">' % (m.group(1), m.group(2) or ''), rest)
    nt = gen.X[lang]['newtab']
    def newtab(m):
        a = m.group(0)
        if 'opens in a new tab' in a or 'se abre en una' in a: return a
        return a[:-4] + f'<span class="sr-only"> {nt}</span></a>'
    head = re.sub(r'<a [^>]*target="_blank"[^>]*>.*?</a>', newtab, head, flags=re.S)
    rest = re.sub(r'<a [^>]*target="_blank"[^>]*>.*?</a>', newtab, rest, flags=re.S)
    rest = rest.replace('<img class="mk" src="/img/multipad-mark.svg"', '<img class="mk" width="52" height="52" src="/img/multipad-mark.svg"')
    return head + sep + rest

def build(lang, key):
    cur['lang'] = lang
    gen.set_lang(lang)
    gen.HREF.clear()
    gen.HREF.update(hrefs(lang, key))
    T = gen.T
    body = gen.BODIES[key]()
    closing = '' if key == 'privacy' else gen.closing()
    page = (f'<a class="skip" href="#main">{SKIP[lang]}</a><div class="page">{fix_header(gen.header(key))}'
            f'<main id="main" tabindex="-1">{body}{closing}</main>{gen.footer()}</div>')
    title = TITLES[lang].get(key) or (T[key]['title'] if key != 'privacy' else gen.PRIV[lang]['h1'] + ' | Leimbek Web Studio')
    desc = T[key]['desc'] if key != 'privacy' else PRIV_DESC[lang]
    desc = DESC_OVR.get((lang, key), desc)
    f = T['form']
    cf = dict(intro=f['intro'], rows=[[f['l_name'], 'f-name'], [f['l_business'], 'f-biz'], [f['l_type'], 'f-type'], [f['l_budget'], 'f-bud'], [f['l_msg'], 'f-msg']],
              wa=gen.C.WA, mail=gen.EMAIL, subject=T['mail_subject'], err=ERR[lang])
    other = hrefs(lang, key)['lang']
    en_u, es_u = BASE + route('en', key), BASE + route('es', key)
    me_u = BASE + route(lang, key)
    pre = PREFIX[lang]
    fp = '/'
    head = (f'<meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">'
            f'<title>{gen.e(title)}</title><meta name="description" content="{gen.e(desc)}">'
            f'<link rel="canonical" href="{me_u}">'
            f'<link rel="alternate" hreflang="en" href="{en_u}"><link rel="alternate" hreflang="es" href="{es_u}"><link rel="alternate" hreflang="x-default" href="{en_u}">'
            f'<meta name="theme-color" content="#0A1630">'
            f'<link rel="icon" href="{fp}favicon.ico" sizes="any"><link rel="icon" type="image/png" sizes="32x32" href="{fp}favicon-32.png"><link rel="apple-touch-icon" href="{fp}apple-touch-icon.png">'
            f'<meta property="og:type" content="website"><meta property="og:site_name" content="Leimbek Web Studio"><meta property="og:locale" content="{"en_US" if lang == "en" else "es_US"}"><meta property="og:locale:alternate" content="{"es_US" if lang == "en" else "en_US"}">'
            f'<meta property="og:title" content="{gen.e(title)}"><meta property="og:description" content="{gen.e(desc)}"><meta property="og:url" content="{me_u}">'
            f'<meta property="og:image" content="{BASE}/img/og.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">'
            f'<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{gen.e(title)}"><meta name="twitter:description" content="{gen.e(desc)}"><meta name="twitter:image" content="{BASE}/img/og.jpg">'
            f'<link rel="preload" href="{fp}fonts/source-sans-3-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>'
            f'<link rel="preload" href="{fp}fonts/cormorant-garamond-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>'
            f'<link rel="stylesheet" href="/css/site.css?v={CSSV}">{jsonld(lang, key, title)}')
    html = f'<!doctype html>\n<html lang="{lang}"><head>{head}</head><body>{page}\n<script type="application/json" id="cfg">{json.dumps(cf, ensure_ascii=False).replace("</", "<\\/")}</script><script src="/js/site.js?v={JSV}" defer></script>\n</body></html>'
    return post(html, lang)

if __name__ == '__main__':
    if os.path.isdir(OUTDIR):
        shutil.rmtree(OUTDIR)
    os.makedirs(OUTDIR + '/img')
    os.makedirs(OUTDIR + '/fonts')
    for f in FONTS: shutil.copy(FSRC + f, OUTDIR + '/fonts/' + f)
    import subprocess as _sp
    from fontTools.ttLib import TTFont as _TT
    from fontTools.varLib import instancer as _inst
    _lim = {'cormorant-garamond-latin-wght-normal.woff2': (300, 700), 'cinzel-latin-wght-normal.woff2': (400, 700), 'source-sans-3-latin-wght-normal.woff2': (400, 700)}
    for f in FONTS:
        fp_ = OUTDIR + '/fonts/' + f
        ft = _TT(fp_)
        ft = _inst.instantiateVariableFont(ft, {'wght': _lim[f]})
        ft.flavor = None; ft.save('/tmp/_f.ttf')
        _sp.run(['pyftsubset', '/tmp/_f.ttf', ('--unicodes=U+0020,U+0030-0039,U+0041-005A,U+0061-007A,U+00C0-00FF' if f.startswith('cinzel') else '--unicodes=U+0020-007E,U+00A0-00FF,U+2013,U+2014,U+2018,U+2019,U+201C,U+201D,U+2022,U+2026,U+20AC,U+2192,U+00D7,U+2039,U+203A'), '--flavor=woff2', '--layout-features=kern,liga,ccmp,locl,mark,mkmk', '--output-file=' + fp_], check=True)
    os.makedirs(OUTDIR + '/es')
    os.makedirs(OUTDIR + '/css')
    _css = _allcss()
    CSSV = _h.sha256(_css.encode()).hexdigest()[:8]
    open(OUTDIR + '/css/site.css', 'w').write(_css)
    for lang in ('en', 'es'):
        for key, fn in FILES[lang].items():
            open(f'{OUTDIR}/{DIR[lang]}{fn}', 'w').write(build(lang, key))
    for f in ('favicon.ico', 'favicon-32.png', 'apple-touch-icon.png'):
        shutil.copy(SRC + f, OUTDIR + '/' + f)
    shutil.copy(SRC + 'icon-512.png', OUTDIR + '/img/icon-512.png')
    # imagen para compartir 1200x630
    from PIL import Image
    bg = Image.new('RGB', (1200, 630), (10, 22, 48))
    lg = Image.open(XSRC + 'logo-anim-final.jpg').convert('RGB')
    lg = lg.resize((900, round(lg.height * 900 / lg.width)), Image.LANCZOS)
    bg.paste(lg, ((1200 - lg.width) // 2, (630 - lg.height) // 2))
    bg.save(OUTDIR + '/img/og.jpg', 'JPEG', quality=80, optimize=True)
    # mapa del sitio (versión de producción) con alternates
    urls = []
    for key in PAGE_KEYS:
        en_u, es_u = BASE + route('en', key), BASE + route('es', key)
        alt = (f'<xhtml:link rel="alternate" hreflang="en" href="{en_u}"/><xhtml:link rel="alternate" hreflang="es" href="{es_u}"/>'
               f'<xhtml:link rel="alternate" hreflang="x-default" href="{en_u}"/>')
        for u in (en_u, es_u):
            urls.append(f'<url><loc>{u}</loc><lastmod>2026-12-18</lastmod>{alt}</url>')
    open(OUTDIR + '/sitemap.xml', 'w').write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">' + ''.join(urls) + '</urlset>\n')
    open(OUTDIR + '/robots.txt', 'w').write(f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n')
    # 404
    cur['lang'] = 'en'; gen.set_lang('en'); gen.HREF.clear(); gen.HREF.update(hrefs('en', 'home'))
    nf = ('<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="robots" content="noindex">'
          '<title>Page not found | Leimbek Web Studio</title><link rel="icon" href="/favicon.ico" sizes="any">'
          '<style>body{margin:0;min-height:100vh;display:grid;place-items:center;background:#0A1630;color:#fff;font:18px/1.6 system-ui,sans-serif;text-align:center;padding:24px}'
          'a{display:inline-block;margin-top:18px;background:#E8B54A;color:#0f1f3d;padding:10px 18px;font-size:15px;border-radius:8px;font-weight:600;text-decoration:none}a:focus-visible{outline:3px solid #2F6FEB;outline-offset:3px}</style></head>'
          '<body><main><h1>This page does not exist</h1><p>The link may be old or mistyped. <span lang="es">El enlace puede ser antiguo o tener un error.</span></p><a href="/">Go to the home page</a><br><a href="/es/" lang="es">Ir al inicio en español</a></main></body></html>')
    open(OUTDIR + '/404.html', 'w').write(nf)
    # .htaccess: direcciones limpias, cabeceras y caché
    rules = ['RewriteCond %{THE_REQUEST} \\s/index\\.html[\\s?]', 'RewriteRule ^index\\.html$ / [R=301,L]',
             'RewriteCond %{THE_REQUEST} \\s/es/index\\.html[\\s?]', 'RewriteRule ^es/index\\.html$ /es/ [R=301,L]']
    for lang in ('en', 'es'):
        for key, fn in FILES[lang].items():
            r = route(lang, key).strip('/')
            if r and r != 'es':
                rules.append(f'RewriteCond %{{THE_REQUEST}} \\s/{DIR[lang]}{fn.replace(".", "\\.")}[\\s?]')
                rules.append(f'RewriteRule ^{DIR[lang]}{fn.replace(".", "\\.")}$ /{r}/ [R=301,L]')
                rules.append(f'RewriteRule ^{r}$ /{r}/ [R=301,L]')
                rules.append(f'RewriteRule ^{r}/$ /{DIR[lang]}{fn} [L]')
    import base64
    _st = re.search(r'<style>(.*?)</style>', nf, re.S).group(1)
    _hash = "'sha256-" + base64.b64encode(_h.sha256(_st.encode()).digest()).decode() + "'"
    CSP = ("default-src 'none'; script-src 'self'; style-src 'self' " + _hash + "; style-src-attr 'unsafe-inline'; img-src 'self' data: https://shop.leimbekwebstudio.com; "
           "font-src 'self'; media-src 'self'; connect-src 'self'; frame-src 'none'; object-src 'none'; base-uri 'self'; form-action 'none'; frame-ancestors 'none'; upgrade-insecure-requests")
    ht = ('ErrorDocument 404 /404.html\nDirectoryIndex index.html\nOptions -Indexes\n\n<IfModule mod_rewrite.c>\nRewriteEngine On\n' + '\n'.join(rules) + '\n</IfModule>\n\n'
          '<IfModule mod_headers.c>\nHeader always set X-Content-Type-Options "nosniff"\nHeader always set Referrer-Policy "strict-origin-when-cross-origin"\n'
          'Header always set Permissions-Policy "camera=(), microphone=(), geolocation=(), payment=(), usb=(), accelerometer=(), gyroscope=(), magnetometer=(), browsing-topics=()"\nHeader always set X-Frame-Options "DENY"\n'
          'Header always set Cross-Origin-Opener-Policy "same-origin"\nHeader always set Strict-Transport-Security "max-age=86400"\n'
          f'Header always set Content-Security-Policy "{CSP}"\n'
          '<FilesMatch "\\.(webp|png|jpg|ico|woff2|mp4|webm|svg|css|js)$">\nHeader set Cache-Control "public, max-age=2592000"\n</FilesMatch>\n'
          '<FilesMatch "\\.(css|js)$">\nHeader set Cache-Control "public, max-age=31536000, immutable"\n</FilesMatch>\n'
          '<FilesMatch "\\.(html|xml|txt)$">\nHeader set Cache-Control "public, max-age=300, must-revalidate"\n</FilesMatch>\n</IfModule>\n\n'
          '<IfModule mod_deflate.c>\nAddOutputFilterByType DEFLATE text/html text/css application/javascript text/javascript application/json application/xml image/svg+xml\n</IfModule>\n\n'
          '<FilesMatch "(?i)(\\.(bak|old|orig|save|swp|py|zip|tar|gz|tgz|7z|rar|md|log|sql|env|sh|ini|yml|yaml|lock)|~)$">\nRequire all denied\n</FilesMatch>\n'
          '<FilesMatch "^\\.(?!well-known|htaccess)">\nRequire all denied\n</FilesMatch>\n')
    open(OUTDIR + '/.htaccess', 'w').write(ht)
    os.makedirs(OUTDIR + '/js', exist_ok=True)
    open(OUTDIR + '/js/site.js', 'w').write(JS)
    os.makedirs(OUTDIR + '/.well-known', exist_ok=True)
    open(OUTDIR + '/.well-known/security.txt', 'w').write('Contact: mailto:contact@leimbekwebstudio.com\nExpires: 2027-12-18T00:00:00.000Z\nPreferred-Languages: en, es\nCanonical: https://leimbekwebstudio.com/.well-known/security.txt\n')
    # quitar imágenes que ninguna página usa
    import glob
    used = ''.join(open(f).read() for f in glob.glob(OUTDIR + '/**/*.html', recursive=True)) + open(OUTDIR + '/404.html').read()
    for f in os.listdir(OUTDIR + '/img'):
        if f not in used and f not in ('og.jpg', 'icon-512.png'):
            os.remove(OUTDIR + '/img/' + f)
    open(OUTDIR + '/LEEME.txt', 'w').write(
        'Demo de rediseño de Leimbek Web Studio. Súbelo a un servidor, o ejecuta python3 -m http.server dentro de esta carpeta y abre http://localhost:8000. No funciona abriendo index.html con doble clic (las rutas son absolutas).\n\n'
        'Contiene 8 páginas en inglés (esta carpeta) y 8 en español (carpeta es/). El botón del idioma lleva a la misma página en el otro idioma.\n'
        'El formulario de contacto arma el mensaje con lo que escribe el visitante y abre WhatsApp o el correo; no guarda nada.\n'
        'Los precios y plazos son marcadores: [YOUR PRICE] y [WEEKS] en inglés, [TU PRECIO] y [SEMANAS] en español.\n'
        'La política de privacidad es un borrador por revisar. No es el sitio real.\n')
    print('ok', len(os.listdir(OUTDIR + '/img')), 'imágenes')
