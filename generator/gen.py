#!/usr/bin/env python3
"""Genera las páginas del demo (un .dc.html por página) a partir de content.py del sitio original."""
import html, json, os, re, sys, urllib.parse
sys.path.insert(0, '/home/claude/src/site')
import content as C

OUT = '/home/claude/demo/project'
LANG = 'en'
T = C.T[LANG]
HREF = {}
EXPORT = False
def H(k): return html.escape(HREF.get(k, '#'), quote=True)

X = {
 'en': dict(frm='From', price='[YOUR PRICE]', ready='Ready in', weeks='[WEEKS]', follow='Follow', privacy='Privacy policy',
            copied='Link copied', homelabel='Leimbek Web Studio, home', main='Main', mainmenu='Main menu', ol='es', shareon='Share on', newtab='(opens in a new tab)', req='required', closemenu='Close menu', seeprojects='See our projects', footnav='Footer', pause='Pause animation', play='Play animation', phone='+1 (725) 600-1802'),
 'es': dict(frm='Desde', price='[TU PRECIO]', ready='Listo en', weeks='[SEMANAS]', follow='Síguenos', privacy='Política de privacidad',
            copied='Enlace copiado', homelabel='Leimbek Web Studio, inicio', main='Principal', mainmenu='Menú principal', ol='en', shareon='Compartir en', newtab='(se abre en una pestaña nueva)', req='obligatorio', closemenu='Cerrar menú', seeprojects='Ver nuestros proyectos', footnav='Pie de página', pause='Pausar animación', play='Reproducir animación', phone='+1 (725) 600-1802'),
}
OVR = {
 'en': {('home', 'show_cap'): 'Websites we built for JC Events and Guille Autos.',
        ('home', 'work_p'): 'Live projects, our own courses and store, and websites we built for businesses. Tap any to see it running.'},
 'es': {('home', 'show_cap'): 'Sitios que hicimos para JC Events y Guille Autos.',
        ('home', 'work_p'): 'Proyectos en funcionamiento, nuestros cursos y tienda, y sitios que hicimos para negocios. Toca cualquiera para verlo funcionando.'},
}
SVC_FIX = {'en': {}, 'es': {}}
def set_lang(l):
    global LANG, T
    LANG = l
    T = C.T[l]
    for (sec, key), val in OVR[l].items():
        T[sec][key] = val
    for it in T['services']['items']:
        for k, v in SVC_FIX[l].items():
            if it.get('d') == k:
                it['d'] = v
            it['incl'] = [v if x == k else x for x in it['incl']]
    T['close_p'] = ('One message is enough to start. We reply within 24 hours. The proposal and the quote cost nothing.' if l == 'en'
                    else 'Un mensaje basta para empezar. Respondemos en un máximo de 24 horas. La propuesta y el presupuesto no cuestan nada.')
    T['faq']['lede'] = ('If your question is not here, send it on WhatsApp and we will answer it within 24 hours.' if l == 'en'
                        else 'Si tu pregunta no está aquí, mándala por WhatsApp y te respondemos en un máximo de 24 horas.')
    for c in T['projects']['items']:
        if c['kind'] in ('Website proposal', 'Propuesta de sitio'):
            c['kind'] = 'Client website' if l == 'en' else 'Sitio de cliente'
    items = T['projects']['items']
    for n, c in enumerate(items):
        if c['href'].startswith('https://jc-events-appointment.onrender.com'):
            mp = [p for p in T['products']['items'] if p['name'] == 'Multipad'][0]
            items[n] = dict(img='multipad.webp', mimg='', kind=('Our app' if l == 'en' else 'Nuestra app'), h='Multipad',
                            place=('Las Vegas, Nevada'), d=mp['d'], built=mp['feats'][:4], href=mp['href'])
set_lang(LANG)

def ptxt():
    x = X[LANG]
    return f'{x["frm"]} {x["price"]}<small>{x["ready"]} {x["weeks"]}</small>'

BLOB = {
 'fenix': 'f7b869e78114ab6f5031527c42720f6e', 'jc-citas': '904cd76105b7332314b1c52df9a339c6',
 'jc-sitio': 'bf93cea1460644ca58c67b60a976dc01', 'guille-autos': 'b98de0b04a83c497e59404a082d9cc29',
 'kon': '0cda2624f53c06a6b5239acdaf6ea2ed', 'holago': '61674615a2419d913c0e8935dce3b9ad',
 'passport': '6a7b4b1c1b6b2f01438d9d87ec62d76b', 'leimbek-shop': '142d86997fc3fb462599247152141eb8',
 'multipad': 'ebb6a71caf18940d869a5d93c2a4031b', 'gustavo': '0e23658375f0c9adb59ad4fc38c62358',
 'devportal': '6928a851228963209c794f25b8b286b3', 'leimbek-shop-store': 'c9f9c7a80e34c4f294599d41da242c52',
 'multipad-aula': 'fd24176cde9e3094d6c11a504920e356', 'holago-icon': '79106b0ca39b7bea6fcf97b67c2ff2c8',
 'leimbek-shop-icon': '792c6e26b0b076349686347036204068', 'multipad-mark': '2b6f29749a12d09fe157fd46d8c5b6ca',
 'kon-m': '46bb84a0e9c51aa4a053ec61a0a664a9', 'guille-m': '8009fd79c5c01d6297aa5456b4cf1a60',
 'leimbek-shop-m': '3f89cb6db2ba1ae7256a5a63ebc85760', 'devportal-m': 'f0e183544fb3a3d09cbe15864b4a490c',
 'holago-m': 'b5771f4375f39c9aeb0d092706d1b8c9', 'passport-m': '7ea5b61495954f7c898589e0393164af',
 'logo': '3128e096f665ddaa5ac47b57803ab2ee',
}
def U(name):
    return '/_blob/' + BLOB[os.path.splitext(name)[0]]

EMAIL = 'contact@leimbekwebstudio.com'
e = lambda s: html.escape(s, quote=True)
def wa(msg): return C.wa(msg)
def plain(s): return re.sub(r'<[^>]+>', '', s)

ICON = {
 'search': '<circle cx="11" cy="11" r="7"/><path d="M20 20l-4-4"/>',
 'chat': '<path d="M4 5h16v11H9l-5 4z"/>',
 'phone': '<rect x="7" y="2.5" width="10" height="19" rx="2.5"/><path d="M11 18h2"/>',
 'globe': '<circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c3.5 3.5 3.5 14.5 0 18M12 3c-3.5 3.5-3.5 14.5 0 18"/>',
 'doc': '<path d="M6 3h8l4 4v14H6z"/><path d="M14 3v4h4M9 12h6M9 16h6"/>',
 'tool': '<path d="M14.5 6.5a4 4 0 0 0 5 5L10 21a2.1 2.1 0 0 1-3-3z"/><path d="M14.5 6.5l3-3 3 3-3 3"/>',
 'rocket': '<path d="M5 19c0-3 1-5 3-7l5-5c3-3 6-3 6-3s0 3-3 6l-5 5c-2 2-4 3-6 3z"/><path d="M9 15l-1 4M15 9h.01"/>',
 'check': '<path d="M5 12l4 4 10-10"/>',
 'monitor': '<rect x="3" y="4" width="18" height="12" rx="2"/><path d="M8 20h8M12 16v4"/>',
 'calendar': '<rect x="4" y="5" width="16" height="15" rx="2"/><path d="M4 10h16M8 3v4M16 3v4"/>',
 'bag': '<path d="M6 8h12l1 12H5z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/>',
 'book': '<path d="M4 5h6a2 2 0 0 1 2 2v13a2 2 0 0 0-2-2H4z"/><path d="M20 5h-6a2 2 0 0 0-2 2v13a2 2 0 0 1 2-2h6z"/>',
}
def ic(name, size=26, color='currentColor', w=1.8):
    return (f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="none" stroke="{color}" stroke-width="{w}" '
            f'stroke-linecap="round" stroke-linejoin="round" aria-hidden="true">{ICON[name]}</svg>')

# ───────────────────────── CSS compartido ─────────────────────────
CSS = '''
body{margin:0}
a{color:inherit}
h1,h2,h3,h4{font-family:"Source Sans",system-ui,-apple-system,"Segoe UI",sans-serif;margin:0;text-wrap:balance}
h1,h2,.t1,.t2,.t3{font-family:"Cormorant",Garamond,"Times New Roman",serif;font-weight:600;letter-spacing:-.005em;line-height:1.1}
.t4{font-family:"Source Sans",system-ui,-apple-system,"Segoe UI",sans-serif;font-weight:700}
p,ul,ol,figure{margin:0}
p{text-wrap:pretty}
button,input,select,textarea{font:inherit}
button{cursor:pointer}
:focus-visible{outline:3px solid #2F6FEB;outline-offset:3px}
.page{font-family:"Source Sans",system-ui,-apple-system,"Segoe UI",sans-serif;font-size:19px;line-height:1.5;color:#0E1B33;background:#fff;overflow-x:clip;-webkit-font-smoothing:antialiased}
.w{max-width:1200px;margin:0 auto;padding:0 5vw}
.sec{padding:clamp(60px,8vw,116px) 0}
.mist{background:#F4F5F8}
.night{background:#0A1630;color:#fff}
.hd{text-align:center;display:flex;flex-direction:column;align-items:center;gap:14px;margin-bottom:clamp(32px,4vw,56px)}
.t1{font-size:clamp(42px,6.4vw,92px);line-height:1;font-weight:600;letter-spacing:-.04em}
.t2{font-size:clamp(34px,4.6vw,62px);line-height:1.05;font-weight:600;letter-spacing:-.035em}
.t3{font-size:clamp(26px,2.8vw,38px);line-height:1.08;font-weight:600;letter-spacing:-.03em}
.t4{font-size:22px;line-height:1.2;font-weight:600;letter-spacing:-.015em}
.lede{font-size:clamp(19px,1.8vw,24px);line-height:1.4;color:#4A5468;max-width:32em}
.night .lede,.night .muted{color:#B6C0D8}
.muted{color:#4A5468}
.sm{font-size:16px}
.pill{display:inline-flex;align-items:center;justify-content:center;gap:8px;border-radius:980px;font-weight:500;text-decoration:none;border:0;min-height:50px;padding:0 28px;font-size:18px;transition:background-color .15s;box-sizing:border-box;text-align:center}
.pill.s{min-height:38px;padding:0 18px;font-size:14px}
.p-navy{background:#0F1F3D;color:#fff}.p-navy:hover{background:#1D3A6E}
.p-gold{background:#E8B54A;color:#0A1630}.p-gold:hover{background:#F3C767}
.p-line{background:transparent;color:#0F1F3D;box-shadow:inset 0 0 0 1.5px #0F1F3D}.p-line:hover{background:rgba(15,31,61,.06)}
.night .p-line{color:#fff;box-shadow:inset 0 0 0 1.5px rgba(255,255,255,.5)}.night .p-line:hover{box-shadow:inset 0 0 0 1.5px #fff;background:transparent}
.tl{text-decoration:none;font-weight:500;color:#0F1F3D}.tl:hover{text-decoration:underline;text-underline-offset:4px}
.night .tl{color:#E8B54A}
.row{display:flex;flex-wrap:wrap;align-items:center;gap:12px 24px}
.hdr{position:sticky;top:0;z-index:20;background:rgba(255,255,255,.86);backdrop-filter:saturate(180%) blur(20px);-webkit-backdrop-filter:saturate(180%) blur(20px);border-bottom:1px solid rgba(14,27,51,.09)}
.hdr .in{max-width:1200px;margin:0 auto;padding:0 5vw;height:60px;display:flex;align-items:center;justify-content:space-between;gap:16px}
.brand{display:flex;align-items:center;gap:10px;text-decoration:none;color:#0E1B33;font-size:17px;font-weight:600;letter-spacing:-.01em;white-space:nowrap}
.brand span{font-family:"Cinzel",Georgia,serif;letter-spacing:.04em}
.brand span span{font-weight:400;color:#5A6579}
.nav{display:flex;gap:4px;font-size:14px;align-items:center}
.nav a{color:rgba(14,27,51,.78);text-decoration:none;padding:8px 11px;border-radius:980px;transition:color .15s,background-color .15s}
.nav a:hover{color:#0E1B33;background:rgba(14,27,51,.06)}
.nav a[aria-current]{color:#0E1B33;background:rgba(14,27,51,.08);font-weight:600}
.hr{display:flex;align-items:center;gap:10px}
.lang{font-size:14px;text-decoration:none;color:#0E1B33;padding:8px 12px;border-radius:980px;box-shadow:inset 0 0 0 1px rgba(14,27,51,.2)}
.burger{display:none;width:44px;height:44px;border-radius:50%;border:0;background:rgba(14,27,51,.07);color:#0E1B33;align-items:center;justify-content:center}
.mpanel{border-top:1px solid rgba(14,27,51,.09);background:#fff;padding:10px 5vw 22px;display:flex;flex-direction:column}
.mpanel a{color:#0E1B33;text-decoration:none;font-size:20px;font-weight:500;padding:13px 0;border-bottom:1px solid #E6E9F0;display:flex;justify-content:space-between}
.mpanel a[aria-current]{color:#8A5F0B}
.mpanel a.pill{margin-top:16px;border:0;color:#fff;justify-content:center}
@media(max-width:1060px){.nav,.hr .lang,.hr .q{display:none}.burger{display:inline-flex}}
.br{background:#fff;border-radius:16px;overflow:hidden;box-shadow:0 24px 60px rgba(10,22,48,.22);border:1px solid rgba(14,27,51,.1)}
.br .bar{height:30px;background:#E9ECF3;display:flex;align-items:center;gap:6px;padding:0 12px}
.br .bar i{width:9px;height:9px;border-radius:50%;background:#C4CAD8;display:block}
.br img{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:left top}
.dev{position:relative;padding:0 6% 7% 0}
.dev .ph{position:absolute;right:0;bottom:0;width:23%;border-radius:20px;border:5px solid #0A1630;background:#0A1630;overflow:hidden;box-shadow:0 18px 40px rgba(10,22,48,.35)}
.dev .ph img{display:block;width:100%}
.stage{background:#0A1630;border-radius:36px;padding:clamp(18px,3.4vw,52px);overflow:hidden}
.cards{display:grid;gap:20px}
.card{background:#fff;border-radius:28px;overflow:hidden;display:flex;flex-direction:column;color:#0E1B33}
.card .im{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:left top}
.card .bd{padding:26px 28px 30px;display:flex;flex-direction:column;gap:10px;flex:1}
.card2{background:#12244A;color:#fff;border-radius:28px;overflow:hidden;display:flex;flex-direction:column;text-decoration:none}
.card2 .im{display:block;width:100%;aspect-ratio:16/10;object-fit:cover;object-position:left top}
.card2 .bd{padding:22px 26px 28px;display:flex;flex-direction:column;gap:8px;flex:1}
.lift{transition:transform .2s,box-shadow .2s}.lift:hover{transform:translateY(-3px);box-shadow:0 14px 34px rgba(10,22,48,.14)}
.ul{list-style:none;padding:0;display:flex;flex-direction:column;gap:9px}
.ul li{padding-left:30px;position:relative;font-size:18px;line-height:1.4}
.ul li:before{content:"";position:absolute;left:3px;top:.45em;width:11px;height:6px;border-left:2.2px solid #8A5F0B;border-bottom:2.2px solid #8A5F0B;transform:rotate(-45deg)}
.ul.dots li:before{width:6px;height:6px;border:0;border-radius:50%;background:#7A8499;transform:none;left:7px;top:.65em}
.night .ul li:before{border-color:#E8B54A}
.night .ul.dots li:before{background:#8794B3;border:0}
.ul.cols{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(300px,100%),1fr));gap:12px 40px}
.chips{list-style:none;padding:0;display:flex;flex-wrap:wrap;gap:8px}
.chips li{background:rgba(255,255,255,.09);padding:6px 14px;border-radius:980px;font-size:15px;line-height:1.35}
.chips.l li{background:#E4E8F1;color:#0E1B33}
.feat{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));gap:clamp(32px,5vw,80px);align-items:center}
.feat.flip>:first-child{order:2}
.tx{display:flex;flex-direction:column;gap:16px;align-items:flex-start}
.tx h3.k{font-size:15px;font-weight:600;color:#5A6579;margin-top:6px}
.night .tx h3.k{color:#B6C0D8}
.st{display:inline-block;font-size:13px;font-weight:600;padding:3px 11px;border-radius:980px;background:#DDF5E8;color:#0B5F41;line-height:1.5}
.mk{width:52px;height:52px;border-radius:14px;flex:none;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:700;font-size:18px;object-fit:cover}
.price{font-size:26px;font-weight:600;letter-spacing:-.02em;display:flex;flex-wrap:wrap;align-items:baseline;gap:2px 14px}
.price small{font-size:16px;font-weight:400;color:#5A6579}
.night .price small{color:#B6C0D8}
.jump{background:#fff;border-bottom:1px solid #E6E9F0}
.jump .in{max-width:1200px;margin:0 auto;padding:14px 5vw;display:flex;flex-wrap:wrap;gap:8px}
.jump a{text-decoration:none;font-size:15px;padding:8px 16px;border-radius:980px;background:#F4F5F8;color:#0E1B33}
.jump a:hover{background:#E4E8F1}
.stats{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(200px,100%),1fr));gap:28px}
.stats div{display:flex;flex-direction:column;gap:2px}
.stats b{font-size:clamp(44px,5vw,68px);line-height:1;font-weight:600;letter-spacing:-.04em}
.stats span{font-size:17px;line-height:1.35}
.night .stats b{color:#E8B54A}
.night .stats span{color:#B6C0D8}
.gain{display:flex;gap:18px;align-items:flex-start}
.gain .i{flex:none;width:52px;height:52px;border-radius:16px;background:#0A1630;color:#E8B54A;display:flex;align-items:center;justify-content:center}
.step{border-top:1.5px solid #0E1B33;padding-top:22px;display:flex;flex-direction:column;gap:10px}
.step .n{font-size:56px;line-height:1;font-weight:600;letter-spacing:-.04em;color:#8A5F0B}
.tlc{background:#fff;border-radius:28px;padding:clamp(24px,3vw,40px);display:flex;flex-direction:column;gap:12px}
.tlc .n{font-size:15px;font-weight:600;color:#8A5F0B}
.get{display:flex;gap:10px;align-items:flex-start;padding-top:12px;border-top:1px solid #E6E9F0;color:#0E1B33;font-size:17px}
.get svg{flex:none;margin-top:3px;color:#8A5F0B}
details{border-top:1px solid #DDE1EA;padding:18px 0}
details:last-child{border-bottom:1px solid #DDE1EA}
summary{cursor:pointer;list-style:none;min-height:32px;display:flex;justify-content:space-between;align-items:center;gap:16px;font-weight:500;font-size:20px}
summary::-webkit-details-marker{display:none}
details .pl{width:28px;height:28px;text-align:center;flex:none;font-size:28px;line-height:1;color:#0F1F3D;transition:transform .2s}
details[open] .pl{transform:rotate(45deg)}
details p{padding-top:10px;color:#4A5468}
.bub{padding:12px 16px;border-radius:18px;font-size:17px;line-height:1.4;max-width:90%}
.bub.me{background:#DCF5D6;align-self:flex-end;border-bottom-right-radius:6px}
.bub.them{background:#fff;align-self:flex-start;border-bottom-left-radius:6px}
.fld{display:flex;flex-direction:column;gap:6px}
.fld label{font-weight:500;font-size:17px}
.fld input,.fld select,.fld textarea{min-height:50px;box-sizing:border-box;width:100%;border:1px solid #6B7390;border-radius:14px;padding:0 16px;background:#fff;color:#0E1B33}
.fld textarea{padding:12px 16px;resize:vertical}
.foot{background:#F4F5F8;color:#4A5468;font-size:14px;line-height:1.5;padding:clamp(36px,4vw,56px) 5vw 30px}
.foot a{color:#4A5468;text-decoration:none}.foot a:hover{color:#0E1B33;text-decoration:underline}
.foot strong{color:#0E1B33;font-weight:600}
.foot .col{display:flex;flex-direction:column;gap:8px}
.shr{display:flex;flex-wrap:wrap;gap:8px}
.shr a,.shr button{text-decoration:none;font-size:15px;padding:8px 16px;border-radius:980px;color:#fff;background:#0F1F3D;border:0}
#wg{grid-template-columns:repeat(4,minmax(0,1fr))}
@media(max-width:900px){#wg{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:600px){#wg{grid-template-columns:1fr}#wg>a{grid-column:auto!important}}
@media(prefers-reduced-motion:reduce){.lift,.pill,details .pl{transition:none}.lift:hover{transform:none}}
'''

SCRIPT = '''class Component extends DCLogic {
  constructor(props) { super(props); this.state = { menu: false }; }
  renderVals() {
    const S = this.state;
    return { menu: S.menu, toggle: () => this.setState({ menu: !S.menu }) };
  }
}'''

# ───────────────────────── piezas ─────────────────────────
def pill(href, text, cls='p-navy'):
    return f'<a class="pill {cls}" href="{e(href)}" target="_blank" rel="noopener">{e(text)}</a>'

def gold_or(href, text, cls='p-navy', sr=''):
    if EXPORT:
        return f'<a class="o-btn o-btn-gold" href="{e(href)}" target="_blank" rel="noopener">{e(text)}{sr}</a>'
    return pill(href, text, cls)

def wabtn(msg, text, cls='p-navy'):
    return pill(wa(msg), text, cls)

def gold_wa(msg, text):
    if EXPORT:
        return f'<a class="o-btn o-btn-gold" href="{e(wa(msg))}" target="_blank" rel="noopener">{WA_SVG}{e(text)}</a>'
    return wabtn(msg, text, "p-gold")

def ul(items, cls=''):
    return f'<ul class="ul {cls}">' + ''.join(f'<li>{e(i)}</li>' for i in items) + '</ul>'

def browser(img, alt):
    return f'<div class="br"><div class="bar"><i></i><i></i><i></i></div><img src="{U(img)}" alt="{e(alt)}"></div>'

def device(img, mimg, alt):
    ph = f'<div class="ph"><img src="{U(mimg)}" alt=""></div>' if mimg else ''
    return f'<div class="dev"{"" if mimg else " style=\"padding:0\""}>{browser(img, alt)}{ph}</div>'

WA_SVG = '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.2-.2-.5-.3Z"/></svg>'

def header_orig(active):
    shop = f'<a href="https://shop.leimbekwebstudio.com/{"es/" if LANG == "es" else ""}" target="_blank" rel="noopener">{"Leimbek Shop" if LANG == "es" else "Leimbek Shop"}</a>'
    items = [f'<a href="{H(k)}"{" aria-current=\"page\"" if k == active else ""}>{e(T["nav"][k])}</a>' for k in C.ROUTES]
    items.insert(1, shop)
    nav = mnav = ''.join(items)
    return (f'<header class="o-top"><div class="o-wrap">'
      f'<a class="o-brand" href="{H("home")}" aria-label="{e(X[LANG]["homelabel"])}"><img src="{U("fenix")}" alt="" width="206" height="200"><span><b>LEIMBEK</b><small>WEB STUDIO</small></span></a>'
      f'<nav class="o-nav" aria-label="{e(X[LANG]["main"])}">{nav}</nav>'
      f'<a class="o-lang" href="{H("lang")}" lang="{X[LANG]["ol"]}" hreflang="{X[LANG]["ol"]}" aria-label="{X[LANG]["ol"].upper()} {e(T["other_name"])}" title="{e(T["other_name"])}">{X[LANG]["ol"].upper()}</a>'
      f'<button type="button" class="o-menu-btn" id="bg" aria-label="{"Menú" if LANG=="es" else "Menu"}" aria-controls="mp" aria-expanded="false"><svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>'
      f'<nav class="o-mp" id="mp" hidden aria-label="{e(X[LANG]["mainmenu"])}">{mnav}</nav>'
      f'</div></header>')

def header(active):
    if EXPORT:
        return header_orig(active)
    nav = ''.join(f'<a href="{H(k)}"{" aria-current=\"page\"" if k == active else ""}>{e(T["nav"][k])}</a>' for k in C.ROUTES)
    mnav = ''.join(f'<a href="{H(k)}"{" aria-current=\"page\"" if k == active else ""}><span>{e(T["nav"][k])}</span><span aria-hidden="true">›</span></a>' for k in C.ROUTES)
    return '''<header class="hdr">
<div class="in">
<a class="brand" href="%%HOME%%" aria-label="%%HOMELABEL%%"><img src="%%FENIX%%" alt="" style="height:36px;width:auto;display:block"><span>Leimbek <span>Web Studio</span></span></a>
<nav class="nav" aria-label="%%MAIN%%">%%NAV%%</nav>
<div class="hr">
<a class="lang" href="%%LANGHREF%%" lang="%%OL%%" hreflang="%%OL%%">%%ON%%</a>
<a class="pill p-navy s q" href="%%QUOTE%%" target="_blank" rel="noopener">%%TOPCTA%%</a>
<button type="button" class="burger" aria-label="%%MENULABEL%%" aria-expanded="{{ menu }}" onClick="{{ toggle }}"><svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg></button>
</div>
</div>
<sc-if value="{{ menu }}" hint-placeholder-val="{{ false }}">
<nav class="mpanel" aria-label="%%MAINMENU%%">%%MNAV%%<a href="%%LANGHREF%%" lang="%%OL%%"><span>%%ON%%</span><span aria-hidden="true">›</span></a><a class="pill p-navy" href="%%QUOTE%%">%%TOPCTA%%</a></nav>
</sc-if>
</header>'''.replace('%%HOME%%', H('home')).replace('%%HOMELABEL%%', e(X[LANG]['homelabel'])).replace('%%MAIN%%', e(X[LANG]['main'])).replace('%%MAINMENU%%', e(X[LANG]['mainmenu'])).replace('%%LANGHREF%%', H('lang')).replace('%%OL%%', X[LANG]['ol']).replace('%%ON%%', e(T['other_name'])).replace('%%FENIX%%', U('fenix')).replace('%%NAV%%', nav).replace('%%MNAV%%', mnav) \
      .replace('%%QUOTE%%', e(wa(T['wa_quote']))).replace('%%TOPCTA%%', e(T['top_cta'])).replace('%%MENULABEL%%', e(T['menu']))

def page_head(pg, visual='', mvis=''):
    v = f'<div>{visual}</div>' if visual else (f'<div class="o-mvis">{mvis}</div>' if mvis else '')
    return f'''<section class="sec" style="padding-bottom:clamp(40px,5vw,72px)"><div class="w"><div class="feat">
<div class="tx"><h1 class="t1">{e(pg["h1"])}</h1><p class="lede">{e(pg["lede"])}</p></div>{v}
</div></div></section>'''

def contact_form_x():
    f = T['form']
    opts = lambda xs: ''.join(f'<option>{e(x)}</option>' for x in xs)
    return f'''<form id="cf" aria-labelledby="cf-h" novalidate style="background:#fff;color:#0E1B33;border-radius:28px;padding:clamp(22px,3vw,40px);box-sizing:border-box;display:flex;flex-direction:column;gap:16px">
<h3 class="t4" id="cf-h" style="font-size:26px">{e(f["h"])}</h3>
<p class="muted sm" style="margin:0"><span aria-hidden="true">*</span> {"Campos obligatorios" if LANG=="es" else "Required fields"}</p>
<div class="fld"><label for="f-name">{e(f["name"])} <span class="req" aria-hidden="true">*</span></label><input id="f-name" data-err="{"tu nombre" if LANG=="es" else "your name"}" autocomplete="name" required aria-required="true" maxlength="120"></div>
<div class="fld"><label for="f-biz">{e(f["business"])}</label><input id="f-biz" autocomplete="organization" maxlength="120"></div>
<div class="fld"><label for="f-type">{e(f["type"])}</label><select id="f-type">{opts(f["types"])}</select></div>
<div class="fld"><label for="f-bud">{e(f["budget"])}</label><select id="f-bud">{opts(f["budgets"])}</select></div>
<div class="fld"><label for="f-msg">{e(f["msg"])} <span class="req" aria-hidden="true">*</span></label><textarea id="f-msg" data-err="{"tu mensaje" if LANG=="es" else "your message"}" rows="3" required aria-required="true" maxlength="1500" placeholder="{e(f["msg_ph"])}"></textarea></div>
<p id="cf-err" class="cf-err" role="alert" hidden></p>
<div class="row" style="gap:10px"><button type="button" class="o-btn o-btn-gold" data-send="wa" style="color:#0f1f3d">{e(f["send_wa"])}<span class="sr-only"> {e(X[LANG]["newtab"])}</span></button><button type="button" class="o-btn o-btn-ghost" data-send="mail" style="color:#0f1f3d">{e(f["send_mail"])}</button></div>
<p class="muted sm">{e(f["note"])}</p>
</form>'''

def contact_form():
    if EXPORT:
        return contact_form_x()
    f = T['form']
    opts = lambda xs: ''.join(f'<option>{e(x)}</option>' for x in xs)
    return f'''<div style="background:#fff;color:#0E1B33;border-radius:28px;padding:clamp(22px,3vw,40px);box-sizing:border-box;display:flex;flex-direction:column;gap:16px">
<h3 class="t4" style="font-size:26px">{e(f["h"])}</h3>
<div class="fld"><label for="f-name">{e(f["name"])}</label><input id="f-name" autocomplete="name"></div>
<div class="fld"><label for="f-biz">{e(f["business"])}</label><input id="f-biz" autocomplete="organization"></div>
<div class="fld"><label for="f-type">{e(f["type"])}</label><select id="f-type">{opts(f["types"])}</select></div>
<div class="fld"><label for="f-bud">{e(f["budget"])}</label><select id="f-bud">{opts(f["budgets"])}</select></div>
<div class="fld"><label for="f-msg">{e(f["msg"])}</label><textarea id="f-msg" rows="3" placeholder="{e(f["msg_ph"])}"></textarea></div>
<div class="row" style="gap:10px">{pill(wa(T["wa_quote"]), f["send_wa"], "p-navy")}<a class="pill p-line" href="mailto:{EMAIL}?subject={urllib.parse.quote(T["mail_subject"])}">{e(f["send_mail"])}</a></div>
<p class="muted sm">{e(f["note"])}</p>
</div>'''

def share_links():
    labels = T['share_labels']
    u = HREF.get('url')
    if not u:
        return ''.join(f'<a href="#">{e(v)}</a>' for k, v in labels.items() if k != 'native')
    q = lambda t: urllib.parse.quote(t, safe='')
    links = {'whatsapp': f'https://wa.me/?text={q("Leimbek Web Studio " + u)}',
             'facebook': f'https://www.facebook.com/sharer/sharer.php?u={q(u)}',
             'linkedin': f'https://www.linkedin.com/sharing/share-offsite/?url={q(u)}',
             'x': f'https://x.com/intent/tweet?url={q(u)}&text={q("Leimbek Web Studio")}'}
    if EXPORT:
        P = {'whatsapp': '<path d="M20.5 3.5A11 11 0 0 0 3.2 17.3L2 22l4.8-1.2A11 11 0 1 0 20.5 3.5Zm-8.5 17a9 9 0 0 1-4.6-1.3l-.3-.2-2.8.7.8-2.7-.2-.3A9 9 0 1 1 12 20.5Zm5-6.7c-.3-.1-1.6-.8-1.8-.9s-.4-.1-.6.1-.7.9-.8 1-.3.2-.6.1a7.4 7.4 0 0 1-3.7-3.2c-.3-.5.3-.5.8-1.5a.5.5 0 0 0 0-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.3.7a2.8 2.8 0 0 0 1.8-1.3 2.2 2.2 0 0 0 .2-1.3c-.1-.1-.3-.2-.6-.3Z"/>',
             'facebook': '<path d="M13.5 22v-8.2h2.8l.5-3.4h-3.3V8.3c0-1 .3-1.7 1.7-1.7H17V3.6c-.3 0-1.3-.1-2.5-.1-2.5 0-4.2 1.5-4.2 4.3v2.6H7.5v3.4h2.8V22h3.2Z"/>',
             'linkedin': '<path d="M5.4 8.9H2.2V21h3.2V8.9ZM3.8 3.5a1.9 1.9 0 1 0 0 3.8 1.9 1.9 0 0 0 0-3.8ZM21.8 14.2c0-3.3-1.8-5.5-4.6-5.5-1.4 0-2.4.7-3 1.5V8.9h-3.1V21h3.2v-6.4c0-1.6.6-2.8 2.1-2.8s1.9 1.2 1.9 2.8V21h3.2l.3-6.8Z"/>',
             'x': '<path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.2-8.3L2 3h6.4l4.4 5.8L17.8 3Zm-1.1 16.2h1.7L7.4 4.7H5.6l11.1 14.5Z"/>'}
        ico = lambda path: f'<svg viewBox="0 0 24 24" width="22" height="22" fill="currentColor" aria-hidden="true">{path}</svg>'
        out = ''.join(f'<a class="o-sh" href="{e(links[k])}" target="_blank" rel="noopener" aria-label="{e(X[LANG]["shareon"])} {e(labels[k])} {e(X[LANG]["newtab"])}" title="{e(X[LANG]["shareon"])} {e(labels[k])}">{ico(P[k])}</a>' for k in links if k in labels)
        link_svg = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M10 14a4 4 0 0 0 5.7 0l3-3a4 4 0 0 0-5.7-5.7l-1 1"/><path d="M14 10a4 4 0 0 0-5.7 0l-3 3A4 4 0 0 0 11 18.7l1-1"/></svg>'
        return out + f'<button type="button" class="o-sh" aria-label="{e(labels["copy"])}" title="{e(labels["copy"])}" data-copy="{e(u)}" data-done="{e(X[LANG]["copied"])}">{link_svg}</button><span class="sr-only" role="status" aria-live="polite" id="copystat"></span>'
    out = ''.join(f'<a href="{e(links[k])}" target="_blank" rel="noopener">{e(v)}</a>' for k, v in labels.items() if k in links)
    return out + f'<button type="button" data-copy="{e(u)}" data-done="{e(X[LANG]["copied"])}">{e(labels["copy"])}</button>'

def close_btns():
    if EXPORT:
        return (f'<a class="o-btn o-btn-gold" href="{e(wa(T["wa_quote"]))}" target="_blank" rel="noopener">{WA_SVG}{e(T["close_cta"])}<span class="sr-only"> {e(X[LANG]["newtab"])}</span></a>'
                f'<a class="o-btn o-btn-ghost" href="{H("projects")}" style="color:#fff">{e(X[LANG]["seeprojects"])}</a>')
    return wabtn(T["wa_quote"], T["close_cta"], "p-gold") + f'<a class="pill p-line" href="{H("about")}">{e(T["close_cta2"])}</a>'

def closing():
    share = share_links()
    return f'''<section class="sec" style="padding-top:clamp(20px,3vw,40px)"><div class="w"><div style="background:#0A1630;color:#fff;border-radius:40px;padding:clamp(28px,5vw,72px);display:flex;flex-wrap:wrap;gap:40px 72px">
<div style="flex:1 1 340px;min-width:0;display:flex;flex-direction:column;gap:22px;align-items:flex-start;justify-content:center" class="night">
<h2 class="t2">{e(T["close_h"])}</h2>
<p class="lede">{e(T["close_p"])}</p>
<div class="row">{close_btns()}</div>
<p class="muted">{e(T["mail_or"])} <a href="mailto:{EMAIL}" style="color:#fff;font-weight:500;overflow-wrap:anywhere">{EMAIL}</a></p>
</div>
<div style="flex:1 1 400px;min-width:0">{contact_form()}</div>
</div></div></section>
<section class="sec mist" style="padding:clamp(36px,5vw,64px) 0"><div class="w" style="display:flex;flex-wrap:wrap;align-items:center;justify-content:space-between;gap:20px 40px">
<div><h2 class="{"t2" if EXPORT else "t4"}" style="font-size:{"36px" if EXPORT else "26px"}">{e(T["share_h"])}</h2><p class="muted">{e(T["share_p"])}</p></div>
<div class="shr">{share}</div>
</div></section>'''

def footer():
    nav = ''.join(f'<a href="{H(k)}">{e(T["nav"][k])}</a>' for k in C.ROUTES)
    soc = ('<a href="https://instagram.com/leimbekwebstudio" target="_blank" rel="noopener">Instagram</a><a href="https://www.facebook.com/profile.php?id=61597253277260" target="_blank" rel="noopener">Facebook</a>'
           '<a href="https://www.tiktok.com/@leimbek.webstudio" target="_blank" rel="noopener">TikTok</a><a href="https://www.youtube.com/@LeimbekWebStudio" target="_blank" rel="noopener">YouTube</a>'
           '<a href="https://www.linkedin.com/company/leimbek-web-studio" target="_blank" rel="noopener">LinkedIn</a>')
    brand = (f'<a class="o-brand" href="{H("home")}" aria-label="{e(X[LANG]["homelabel"])}"><img src="{U("fenix")}" alt="" width="206" height="200"><span><b>LEIMBEK</b><small>WEB STUDIO</small></span></a>'
             if EXPORT else f'<img src="{U("logo")}" alt="Leimbek Web Studio" style="width:120px;height:auto;display:block">')
    return f'''<footer class="foot{" o-foot" if EXPORT else ""}"><div style="max-width:1200px;margin:0 auto;display:flex;flex-direction:column;gap:30px">
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(170px,100%),1fr));gap:28px 32px">
<div class="col o-fbrand" style="gap:14px">{brand}<p class="o-ftag">{e(T["foot_tag"])}</p></div>
<nav class="col" aria-label="{e(X[LANG]["footnav"])}"><strong>{e(T["foot_h0"])}</strong>{nav}</nav>
<div class="col"><strong>{e(T["foot_h1"])}</strong><a href="https://holago.leimbekwebstudio.com/">HolaGo</a><a href="https://english.leimbekwebstudio.com/">Passport to English</a><a href="{C.MULTIPAD}">Multipad</a><a href="https://shop.leimbekwebstudio.com/{"es/" if LANG == "es" else ""}">Leimbek Shop</a></div>
<div class="col"><strong>{e(T["foot_h2"])}</strong><a href="{e(wa(T["wa_quote"]))}" target="_blank" rel="noopener">WhatsApp</a><a href="tel:+17256001802">{X[LANG]["phone"]}</a><a href="mailto:{EMAIL}">{EMAIL}</a><a href="{C.GITHUB}">GitHub</a><span>{e(T["foot_city"])}</span></div>
<div class="col"><strong>{e(X[LANG]["follow"])}</strong>{soc}</div>
</div>
<div style="border-top:1px solid #DDE1EA;padding-top:20px;display:flex;flex-wrap:wrap;justify-content:space-between;gap:10px 32px"><p>© 2027 Leimbek Web Studio. {e(T["rights"])}</p><a href="{H("privacy")}">{e(X[LANG]["privacy"])}</a></div>
</div></footer>''' + (f'<aside aria-label="WhatsApp"><a class="o-waf" href="{e(wa(T["wa_quote"]))}" target="_blank" rel="noopener" aria-label="{e(T["wa_float"])} {e(X[LANG]["newtab"])}">{WA_SVG}</a></aside>' if EXPORT else '')

def more(text, key=''):
    return f'<p style="margin-top:36px;text-align:center"><a class="tl" href="{H(key)}">{e(text)}<span aria-hidden="true"> ›</span></a></p>'

PL = '[YOUR PRICE]'

# ───────────────────────── páginas ─────────────────────────
PEEK_URL = 'https://peekwire.com/article/bilingual-web-design-a-studio-owner-on-what-gets-missed'
def press_strip():
    lead, title = (('Featured on Peekwire', 'Bilingual web design: a studio owner on what gets missed') if LANG == 'en'
                   else ('Presentado en Peekwire', 'Bilingual web design: a studio owner on what gets missed'))
    return (f'<section class="o-press"><div class="o-wrap"><p><b>{e(lead)}</b>'
            f'<a href="{PEEK_URL}" target="_blank" rel="noopener" hreflang="en"><span lang="en">{e(title)}</span></a></p></div></section>')

def hero_trust_orig(h):
    q = e(wa(T['wa_quote']))
    chk = '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>'
    trust = ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in h['trust'])
    return (f'<section class="o-hero"><div class="o-wrap"><div>'
      f'<h1>{h["h1"].replace(chr(34)+"hl"+chr(34), chr(34)+"o-hl"+chr(34))}</h1><p class="o-lede">{e(h["lede"])}</p>'
      f'<div class="o-ctas"><a class="o-btn o-btn-gold" href="{q}" target="_blank" rel="noopener">{WA_SVG}{e(h["cta1"])}</a><a class="o-btn o-btn-ghost" href="{H("projects")}">{e(h["cta2"])}</a></div>'
      f'<p class="o-promise">{chk}<span>{e(h["promise"])}</span></p></div>'
      f'<figure class="o-showcase" style="margin:0">'
      f'<div class="o-sc-back"><div class="o-browser"><div class="o-browser-bar"><i></i><i></i><i></i></div><img src="{U("kon")}" alt="{'Sitio web de Kön Arquitectura' if LANG == 'es' else 'Kön Arquitectura website'}" width="1200" height="750"></div></div>'
      f'<div class="o-sc-front"><div class="o-browser"><div class="o-browser-bar"><i></i><i></i><i></i></div><img src="{U("jc-sitio")}" alt="{'Sitio web de JC Events' if LANG == 'es' else 'JC Events website'}" width="1200" height="750"></div></div>'
      f'<div class="o-phone o-sc-phone"><img src="{U("guille-m")}" alt="{'Sitio web de Guille Autos en celular' if LANG == 'es' else 'Guille Autos website on a phone'}" width="390" height="844"></div>'
      f'</figure></div></section>'
      f'<section class="o-trust"><div class="o-wrap">{trust}</div></section>'
      + press_strip())

HOME_X = {
 'en': dict(trust=[('9', 'projects and digital products'), ('15+', 'years working in technology'), ('3', 'languages of client support: English, Spanish and Portuguese'), ('$0', 'for the proposal and the quote')],
            h1='A website that explains what you sell in <span class="hl">5 seconds</span>, so customers can message you.',
            lede='We design and build websites, booking systems and online stores for businesses and schools, in English, Spanish or both. You tell us what you offer; we build a site that shows your business, helps customers find you and makes it easy to contact you.',
            cta1='Get your free proposal',
            about_p='Leimbek Web Studio is a web studio in Las Vegas. You talk directly to the people who build your site, in English, Spanish or Portuguese, with no middlemen. The website is available in English and Spanish.'),
 'es': dict(trust=[('9', 'proyectos y productos digitales'), ('15+', 'años trabajando en tecnología'), ('3', 'idiomas de atención al cliente: español, inglés y portugués'), ('$0', 'por la propuesta y el presupuesto')],
            h1='Una web que explica lo que vendes en <span class="hl">5 segundos</span>, para que tus clientes puedan escribirte.',
            lede='Diseñamos y programamos sitios, sistemas de citas y tiendas en línea para negocios y escuelas, en español, en inglés o en los dos. Tú nos cuentas qué ofreces; nosotros construimos un sitio que muestra tu negocio, ayuda a que te encuentren y facilita que te contacten.',
            cta1='Pide tu propuesta gratis',
            about_p='Leimbek Web Studio es un estudio web en Las Vegas. Hablas directo con quienes hacen tu sitio, en español, inglés o portugués, sin intermediarios. El sitio web está disponible en español e inglés.')}

GAIN_X = {
 'en': {'phone': 'Most of your customers will see you on their phone. We design for them first.', 'chat': 'Every page has a button to your WhatsApp with the message already written, so asking takes one tap.',
        'globe': 'English and Spanish on the same site, so customers can read you in the language they prefer.'},
 'es': {'phone': 'La mayoría de tus clientes te va a ver desde el teléfono. Diseñamos primero para ellos.', 'chat': 'Cada página tiene un botón a tu WhatsApp con el mensaje ya escrito, para que preguntar cueste un toque.',
        'globe': 'Español e inglés en el mismo sitio, para que cada cliente te lea en el idioma que prefiere.'}}
STEP_NOTE = {'en': 'Delivery time depends on the scope. Your proposal includes the estimated date.',
             'es': 'El plazo depende del alcance. Tu propuesta incluye la fecha estimada.'}
PROD_P = {'en': 'Platforms we built and run ourselves.', 'es': 'Plataformas que construimos y operamos nosotros.'}
SHOP_LINK = {'en': 'View in the shop ›', 'es': 'Ver en la tienda ›'}
SHOP_SLUG = {'HolaGo': 'holago-spanish-course', 'Passport to English': 'passport-to-english'}

GOOGLE_NOTE = {
 'en': 'We prepare your site for Google and Maps, so people nearby who search for what you sell have a better chance of finding you. We cannot promise a specific position in the results.',
 'es': 'Preparamos tu sitio para Google y Maps, para que las personas cerca de ti que buscan lo que vendes tengan más posibilidades de encontrarte. No podemos prometer una posición concreta en los resultados.'}

NQ = {
 'en': dict(h='Leimbek Shop', sub='The online store for digital products', p='Templates, ebooks, courses and digital tools to learn, work and create. You pay once and download right away. Passport to English is a monthly plan.',
            cta='Explore Leimbek Shop', all='See all products', from_='From $1', shop='https://shop.leimbekwebstudio.com/',
            items=[('Tools', 'Leimbek AI Prompt Vault', '1,000 premium AI prompts for entrepreneurs and professionals', '$10', 'leimbek-ai-prompt-vault', 'b5e1b44a8ca17890d7c748ed.jpg'),
                   ('Templates', 'Bakery Website Template', 'Bilingual EN/ES site, 5 pages', '$10', 'bakery-website-template', 'd9c4db5583045a4e45e64130.jpg'),
                   ('Tools', 'Dynamic Page Builder', 'An HTML, CSS and JS playground', 'Free', 'dynamic-page-builder', '6784a35f6c6ee0b2b3ea.webp'),
                   ('Infographics', 'Lisbon in 3 days', 'An illustrated travel plan', '$1', 'lisbon-3-days', 'lisbon-3-days-leimbek-en.webp')]),
 'es': dict(h='Leimbek Shop', sub='La tienda en línea de productos digitales', p='Plantillas, ebooks, cursos y herramientas digitales para aprender, trabajar y crear. Pagas una vez y descargas al instante. Passport to English es un plan mensual.',
            cta='Explora Leimbek Shop', all='Ver todos los productos', from_='Desde $1', shop='https://shop.leimbekwebstudio.com/es/',
            items=[('Herramientas', 'Leimbek AI Prompt Vault', '1,000 prompts de IA para emprendedores y profesionales', '$10', 'leimbek-ai-prompt-vault', '4c2fb549712c76854f9f4324.jpg'),
                   ('Plantillas', 'Plantilla web para panadería', 'Sitio bilingüe EN/ES, 5 páginas', '$10', 'bakery-website-template', 'd9c4db5583045a4e45e64130.jpg'),
                   ('Herramientas', 'Dynamic Page Builder', 'Un taller de HTML, CSS y JS', 'Gratis', 'dynamic-page-builder', '6784a35f6c6ee0b2b3ea.webp'),
                   ('Infografías', 'Lisboa en 3 días', 'Un plan de viaje ilustrado', '$1', 'lisbon-3-days', 'lisbon-3-days-leimbek-es.webp')]),
}
DEV = {
 'en': dict(name='DevPortal', st_label='Available', d='A web development course platform: HTML, CSS and Java courses with interactive lessons and certification exams, in English and Spanish.',
            price='$15 one-time', price_note='Instant download', cta='See DevPortal'),
 'es': dict(name='DevPortal', st_label='Disponible', d='Una plataforma de cursos de desarrollo web: HTML, CSS y Java con lecciones interactivas y exámenes de certificación, en español e inglés.',
            price='$15 pago único', price_note='Descarga inmediata', cta='Ver DevPortal')}

def shop_section():
    n = NQ[LANG]
    cards = ''.join(
        f'<a class="o-nqc" href="https://shop.leimbekwebstudio.com/{"es/" if LANG == "es" else ""}p/{slug}"><img src="https://shop.leimbekwebstudio.com/uploads/{img}" alt="" width="400" height="300" loading="lazy" referrerpolicy="no-referrer"><div class="b"><p class="k">{e(cat)}</p><h3>{e(nm)}</h3><p class="d">{e(d)}</p><p class="go">{e(SHOP_LINK[LANG][:-2])}<span aria-hidden="true"> ›</span></p></div></a>'
        for cat, nm, d, pr, slug, img in n['items'])
    return (f'<section class="o-nq" id="leimbek-shop"><div class="o-wrap"><div class="o-nq-head"><div><h2>{e(n["h"])}</h2><p class="s">{e(n["sub"])}</p><p class="d">{e(n["p"])}</p></div>'
            f'<div class="o-nq-cta"><a class="o-btn o-btn-gold" href="{e(n["shop"])}" target="_blank" rel="noopener">{e(n["cta"])}</a></div></div>'
            f'<div class="o-nq-grid">{cards}</div>'
            f'<p class="o-nq-more"><a href="{e(n["shop"])}" target="_blank" rel="noopener">{e(n["all"])}<span aria-hidden="true"> ›</span></a></p></div></section>')

SVCIMG = {'leimbek-shop.webp': 'leimbek-shop-inicio.webp', 'devportal.webp': 'devportal-cursos.webp'}
PRODIMG = {'holago.webp': 'holago-curso.webp', 'passport.webp': 'passport-cursos.webp'}
HOMEIMG = {'JC Events': 'jc-galeria', 'Guille Autos': 'guille-catalogo', 'Kön Arquitectura': 'kon-proyectos', 'HolaGo': 'holago-curso', 'DevPortal': 'devportal-cursos'}

def body_home():
    h = T['home']
    if EXPORT:
        h = {**h, **HOME_X[LANG]}
        h['prod_p'] = PROD_P[LANG]
        h['gains'] = [(i, a, GOOGLE_NOTE[LANG]) if i == 'search' else (i, a, GAIN_X[LANG].get(i, d)) for i, a, d in h['gains']]
    trust = ''.join(f'<div style="border-top:1.5px solid #0E1B33;padding-top:14px"><b>{e(a)}</b><span class="muted">{e(b)}</span></div>' for a, b in h['trust'])
    gains = ''.join(f'<div class="gain"><span class="i">{ic(i, 26)}</span><div><h3 class="t4">{e(a)}</h3><p class="muted" style="font-size:17px">{e(d)}</p></div></div>' for i, a, d in h['gains'])
    icons = ['monitor', 'calendar', 'bag', 'book', 'tool']
    svcs = ''
    for n, s in enumerate(T['services']['items']):
        more_l = f'<a class="tl" href="{H("svc:" + s["id"])}">{e(h["svc_link"])}<span class="sr-only">: {e(s["h"])}</span><span aria-hidden="true"> ›</span></a>'
        if EXPORT:
            act = (f'<div class="o-cardact" style="margin-top:auto"><a class="o-btn o-btn-gold" '
                   f'href="{wa(s["msg"])}" target="_blank" rel="noopener">{WA_SVG}{e(s["cta"])}</a>{more_l}</div>')
        else:
            act = f'<div class="row" style="padding-top:6px;margin-top:auto">{wabtn(s["msg"], s["cta"], "p-navy" if s["main"] else "p-line")}{more_l}</div>'
        if EXPORT:
            simg = ['guille-autos', 'jc-citas', 'leimbek-shop-store', 'holago', 'guille-autos'][n]
            pic = f'<img src="{U("devportal" if n == 4 else simg)}" alt="" width="900" height="562" loading="lazy">'
            svcs += (f'<article class="o-svc">{pic}<span class="i">{ic(icons[n], 28)}</span><h3>{e(s["h"])}</h3>'
                     f'<p class="d">{e(s["d"])}</p>{ul(s["incl"][:3])}{act}</article>')
            continue
        svcs += (f'<article class="card lift"><img class="im" src="{U(s["img"])}" alt=""><div class="bd">'
                 f'<span style="color:#8A5F0B">{ic(icons[n], 28)}</span><h3 class="t3" style="font-size:28px">{e(s["h"])}</h3>'
                 f'<p class="muted" style="font-size:17px">{e(s["d"])}</p>{ul(s["incl"][:3])}'
                 f'{act}</div></article>')

    prods = ''
    for p in T['products']['items']:
        if EXPORT and LANG == 'es' and p.get('cta') in ('Empezar la unidad 1 gratis', 'Empezar la prueba gratis'):
            p = {**p, 'cta': {'Empezar la unidad 1 gratis': 'Unidad 1 gratis', 'Empezar la prueba gratis': 'Prueba gratis'}[p['cta']]}
        if EXPORT and p['name'] == 'Leimbek Shop':
            p = {**p, **DEV[LANG], 'logo': '', 'href': f'https://shop.leimbekwebstudio.com/{"es/" if LANG == "es" else ""}p/devportal', 'devp': True}
        mark = (f'<img class="mk" src="{U(p["logo"])}" alt="">' if p['logo'] else f'<span class="mk" style="background:{p["color"]}" aria-hidden="true">{p["mark"]}</span>')
        if EXPORT and p.get('devp'):
            mark = '<img class="mk" src="https://shop.leimbekwebstudio.com/uploads/b9c1f1c551339a0616cb13e7.jpg" alt="" referrerpolicy="no-referrer" style="background:#fff;object-fit:cover">'
        if EXPORT and p['name'] == 'Passport to English':
            mark = f'<img class="mk" src="{U("passport-icon")}" alt="" style="background:#fff;object-fit:contain;padding:3px">'
        act = (f'<div class="o-cardact" style="padding-top:6px"><a class="o-btn o-btn-gold" href="{e(p["href"])}">{e(p["cta"])}</a></div>') if EXPORT else f'<div>{pill(p["href"], p["cta"], "p-navy")}</div>'
        slug = SHOP_SLUG.get(p['name'])
        shoplink = (f'<a class="shoplink" href="https://shop.leimbekwebstudio.com/{"es/" if LANG == "es" else ""}p/{slug}" target="_blank" rel="noopener">{e(SHOP_LINK[LANG])}</a>' if slug else '<span class="shoplink"></span>')
        prods += (f'<article class="card lift pc" style="background:#F4F5F8"><div class="bd" style="gap:14px"><div class="row" style="flex-wrap:nowrap;gap:14px">{mark}<div><h3 class="t4" style="font-size:22px">{e(p["name"])}</h3><span class="st">{e(p["st_label"])}</span></div></div>'
                  f'<p class="muted" style="font-size:17px">{e(p["d"])}</p>'
                  f'{act}{shoplink}</div></article>') if EXPORT else (f'<article class="card lift pc" style="background:#F4F5F8"><div class="bd" style="gap:14px"><div class="row" style="flex-wrap:nowrap;gap:14px">{mark}<div><h3 class="t4" style="font-size:22px">{e(p["name"])}</h3><span class="st">{e(p["st_label"])}</span></div></div>'
                  f'<p class="muted" style="font-size:17px">{e(p["d"])}</p><p class="price" style="margin-top:auto;padding-top:10px;font-size:22px">{e(p["price"])}<small>{e(p["price_note"])}</small></p>'
                  f'{act}</div></article>')
    cases = ''
    for n, c in enumerate(T['projects']['items']):
        big = n < 2
        cases += (f'<a class="card2 lift" href="{e(c["href"])}" style="{"grid-column:span 2" if big else ""}"><img class="im" src="{U(c["img"])}" alt="{e(c["h"])}" style="{"aspect-ratio:2/1" if big else ""}">'
                  f'<div class="bd"><p class="sm" style="color:#E8B54A;font-weight:600">{e(c["kind"])}</p><h3 class="t4">{e(c["h"])}</h3><p style="color:#B6C0D8;font-size:17px">{e(c["d"])}</p></div></a>')
    if EXPORT:
        vp = 'Ver proyecto' if LANG == 'es' else 'View project'
        cases = ''.join(
            f'<article class="o-pj"><img src="{U(HOMEIMG.get(c["h"].split(":")[0], c["img"]))}" alt="" loading="lazy"><div class="b">'
            f'<p class="k">{e(c["kind"])}</p><h3>{e(c["h"])}</h3><p class="d">{e(c["d"])}</p>'
            f'<div class="o-cardact" style="margin-top:auto"><a class="o-btn o-btn-gold" href="{e(c["href"])}" target="_blank" rel="noopener">{vp}<span class="sr-only">: {e(c["h"])}</span></a></div></div></article>'
            for c in T['projects']['items'] if any(k in c['h'] for k in ('JC Events', 'Guille Autos', 'Kön')))
    steps = ''.join(f'<li class="step"><span class="n">{n+1}</span><h3 class="t4">{e(a)}</h3><p class="muted">{e(g)}</p></li>' for n, (a, _, g) in enumerate(T['process']['steps']))
    osteps = '<ol class="o-steps">' + ''.join(f'<li><span class="o-n">{n+1}</span><h3>{e(a)}</h3><p>{e(g)}</p></li>' for n, (a, _, g) in enumerate(T['process']['steps'])) + '</ol>'
    o = C.OWNERS[0]
    about_sec = f'''<section class="sec mist" id="about"><div class="w feat">
<img src="{U(o["photo"])}" alt="{e(o["name"])}" style="width:100%;max-width:440px;aspect-ratio:1;object-fit:cover;border-radius:40px;display:block">
<div class="tx"><h2 class="t2">{e(h["about_h"])}</h2><p class="lede">{e(h["about_p"])}</p><p><b style="font-weight:600">{e(o["name"])}</b>, {e(o["role"][LANG].lower())}</p><a class="tl" href="{H("about")}">{e(h["about_more"])}<span aria-hidden="true"> ›</span></a></div>
</div></section>'''
    if EXPORT:
        people = ''.join(
            f'<article class="o-person{" rev" if n else ""}"><img src="{U(ph.replace("-about.webp","-home.webp"))}" alt="{e(nm)}" loading="lazy"><div class="t"><h3>{e(nm)}</h3><p class="r">{e(rl)}</p><p>{e(bio)}</p></div></article>'
            for n, (ph, nm, rl, bio) in enumerate(TEAM[LANG]))
        about_sec = (f'<section class="sec o-who mist" id="about"><div class="o-wrap"><div class="o-sec-head"><h2>{e(h["about_h"])}</h2><p>{e(h["about_p"])}</p></div>'
                     f'<div class="o-team">{people}</div><p style="margin-top:32px;text-align:center"><a class="tl" href="{H("about")}">{e(h["about_more"])}<span aria-hidden="true"> ›</span></a></p></div></section>')
    flat = [qa for _, qas in T['faq']['groups'] for qa in qas]
    faq = ''.join(f'<details{" open" if n == 0 else ""}><summary><span>{e(flat[i][0])}</span><span class="pl" aria-hidden="true">+</span></summary><p>{e(flat[i][1])}</p></details>' for n, i in enumerate(T['faq']['home_ids']))
    demo_top = f'''
<section class="sec" style="padding-bottom:0;text-align:center"><div class="w" style="display:flex;flex-direction:column;align-items:center;gap:26px">
<h1 class="t1" style="max-width:12em">{e(plain(h["h1"]))}</h1>
<p class="lede">{e(h["lede"])}</p>
<div class="row" style="justify-content:center;gap:12px 28px">{wabtn(T["wa_quote"], h["cta1"])}<a class="tl" href="{H("projects")}" style="font-size:19px">{e(h["cta2"])}<span aria-hidden="true"> ›</span></a></div>
<p class="muted sm" style="display:flex;gap:8px;align-items:center;justify-content:center"><span style="color:#8A5F0B">{ic("check", 20, w=2.4)}</span>{e(h["promise"])}</p>
</div>
<div class="w" style="margin-top:clamp(36px,5vw,72px)"><div class="stage" style="max-width:1080px;margin:0 auto">
<div class="dev" style="padding:0 8% 9% 0"><div class="br"><div class="bar"><i></i><i></i><i></i></div><img src="{U("jc-sitio")}" alt="JC Events"></div><div class="ph" style="width:20%"><img src="{U("guille-m")}" alt="Guille Autos"></div></div>
<p style="color:#B6C0D8;font-size:16px;padding-top:6px;text-align:center">{e(h["show_cap"])}</p>
</div></div></section>

<section style="padding:clamp(56px,7vw,96px) 0 0"><div class="w"><div class="stats">{trust}</div></div></section>
'''
    gains_sec = f'''<section class="sec"><div class="w"><div class="hd"><h2 class="t2">{e(h["gains_h"])}</h2><p class="lede">{e(h["gains_p"])}</p></div>
<div style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(420px,100%),1fr));gap:36px 64px">{gains}</div></div></section>'''
    if EXPORT:
        demo_top = hero_trust_orig(h)
        cards = ''.join(f'<div class="o-gain"><span class="i">{ic(i, 28)}</span><div><h3>{e(a)}</h3><p>{e(d)}</p></div></div>' for i, a, d in h['gains'])
        gains_sec = (f'<section class="o-gsec"><div class="o-wrap"><div class="o-sec-head"><h2>{e(h["gains_h"])}</h2><p>{e(h["gains_p"])}</p></div>'
                     f'<div class="o-gains">{cards}</div></div></section>')
    return f'''
{demo_top}
{gains_sec}

<section class="sec{" mist" if not EXPORT else ""}" id="services"><div class="w"><div class="hd"><h2 class="t2">{e(T["nav"]["services"])}</h2><p class="lede">{e(h["svc_p"])}</p></div>
<div class="{"o-svcs" if EXPORT else "cards"}" style="{"" if EXPORT else "grid-template-columns:repeat(auto-fit,minmax(min(340px,100%),1fr))"}">{svcs}</div>{more(h["svc_more"], "services")}</div></section>

{shop_section() if EXPORT else ""}
<section class="sec" id="products"><div class="w"><div class="hd"><h2 class="t2">{e(T["nav"]["products"])}</h2><p class="lede">{e(h["prod_p"])}</p></div>
<div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr))">{prods}</div>{more(h["prod_more"], "products")}</div></section>

<section class="sec {"mist" if EXPORT else "night"}" id="work"><div class="w"><div class="hd"><h2 class="t2">{e(T["nav"]["projects"])}</h2><p class="lede">{e((("Sitios web que hicimos para negocios. Abre cualquiera para verlo." if LANG=="es" else "Websites we built for businesses. Open any one to see it.") if EXPORT else h["work_p"]))}</p></div>
{('<div class="o-svcs o-pjs" id="wg">' + cases + '</div>') if EXPORT else '<div class="cards" id="wg">' + cases + '</div>'}
<p style="margin-top:36px;text-align:center"><a class="tl" href="{H("projects")}">{e(h["work_more"])}<span aria-hidden="true"> ›</span></a></p></div></section>

<section class="sec"><div class="w"><div class="hd"><h2 class="t2">{e(T["nav"]["process"])}</h2><p class="lede">{e(h["steps_p"])}</p></div>
{(osteps + '<p class="o-stepnote">' + e(STEP_NOTE[LANG]) + '</p>') if EXPORT else '<ol style="list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(240px,100%),1fr));gap:32px 36px">' + steps + '</ol>'}{more(h["steps_more"], "process")}</div></section>

{about_sec}

<section class="sec"><div class="w" style="max-width:880px"><div class="hd" style="margin-bottom:28px"><h2 class="t2">{e(T["faq"]["h1"])}</h2></div>{faq}{more(h["faq_more"], "faq")}</div></section>
'''

SVC_ALT = {
 'en': ['Website for Kön Arquitectura on a computer, with its phone version', 'Booking calendar with available times for a service', 'Leimbek Shop product catalog', 'Course portal with lessons and exercises', 'Website we keep updated for a client'],
 'es': ['Sitio de Kön Arquitectura en computadora, con su versión para celular', 'Calendario de citas con horarios disponibles para un servicio', 'Catálogo de productos de Leimbek Shop', 'Portal de cursos con lecciones y ejercicios', 'Sitio que mantenemos actualizado para un cliente'],
}
def body_services_x():
    pg = T['services']
    q = e(wa(T['wa_quote']))
    sic = {it['id']: ['monitor', 'calendar', 'bag', 'book', 'tool'][i] for i, it in enumerate(pg['items'])}
    idx = ''.join(f'<li><a href="#{it["id"]}"><span class="o-tile o-tile-s" aria-hidden="true">{ic(sic[it["id"]], 24)}</span><span class="tx"><b>{e(it["h"])}</b><span>{e(it["d"])}</span></span><i aria-hidden="true">›</i></a></li>' for it in pg['items'])
    out = (f'<section class="o-hero o-svh"><div class="o-wrap"><div>'
           f'<h1>{e(pg["h1"])}</h1><div class="o-mvis">{device('kon-proyectos', '', '')}</div><p class="o-lede">{e(pg["lede"])}</p>'
           f'<div class="o-ctas"><a class="o-btn o-btn-gold" href="{q}" target="_blank" rel="noopener">{WA_SVG}{e(HOME_X[LANG]["cta1"])}</a></div></div>'
           f'<ul class="o-svidx" aria-label="{e(pg["jump"])}">{idx}</ul></div></section>')
    for n, it in enumerate(pg['items']):
        out += f'''
<section class="o-sv{" mist" if n % 2 == 0 else ""}{" flip" if n % 2 else ""}" id="{it["id"]}"><div class="o-sv-in">
<div class="o-sv-vis">{device(SVCIMG.get(it["img"], it["img"]), it["mimg"] if it["img"] not in SVCIMG else "", SVC_ALT[LANG][n])}</div>
<div class="o-sv-tx"><span class="o-tile" aria-hidden="true">{ic(sic[it["id"]], 28)}</span><h2>{e(it["h"])}</h2><p class="lede">{e(it["d"])}</p>
<p class="o-sv-for"><b>{e(pg["for_label"])}:</b> <span class="muted">{e(it["who"])}</span></p>
<div class="o-sv-cta"><a class="o-btn o-btn-gold" href="{wa(it["msg"])}" target="_blank" rel="noopener">{WA_SVG}{e(it["cta"])}</a></div></div>
<div class="o-sv-cols"><div><h3 class="k">{e(pg["incl_label"])}</h3>{ul(it["incl"])}</div><div><h3 class="k">{e(pg["need_label"])}</h3>{ul(it["need"], "dots")}</div></div></div></section>'''
    out += f'''
<section class="sec night" style="padding:clamp(36px,4.5vw,56px) 0"><div class="w"><div class="hd" style="align-items:flex-start;text-align:left"><h2 class="t2" style="font-size:clamp(30px,3.4vw,42px)">{e(pg["extras_h"])}</h2></div>{ul(pg["extras"], "cols")}</div></section>'''
    return out

def body_services():
    if EXPORT:
        return body_services_x()
    pg = T['services']
    jump = ''.join(f'<a href="#{s["id"]}">{e(s["h"])}</a>' for s in pg['items'])
    out = page_head(pg, device('jc-sitio', 'guille-m', 'JC Events')) + f'<nav class="jump" aria-label="{e(pg["jump"])}"><div class="in">{jump}</div></nav>'
    for n, s in enumerate(pg['items']):
        bg = 'mist' if n % 2 == 0 else ''
        out += f'''
<section class="sec {bg}" id="{s["id"]}"><div class="w"><div class="feat{" flip" if n % 2 else ""}">
<div>{device(PRODIMG.get(s["img"], s["img"]), s["mimg"], s["h"])}</div>
<div class="tx"><h2 class="t2" style="font-size:clamp(30px,3.4vw,44px)">{e(s["h"])}</h2><p class="lede">{e(s["d"])}</p>
<p><b style="font-weight:600">{e(pg["for_label"])}:</b> <span class="muted">{e(s["who"])}</span></p>
<h3 class="k">{e(pg["incl_label"])}</h3>{ul(s["incl"])}<h3 class="k">{e(pg["need_label"])}</h3>{ul(s["need"], "dots")}
{wabtn(s["msg"], s["cta"])}</div></div></div></section>'''
    out += f'''
<section class="sec night"><div class="w"><div class="hd" style="align-items:flex-start;text-align:left"><h2 class="t2">{e(pg["extras_h"])}</h2></div>{ul(pg["extras"], "cols")}</div></section>'''
    return out

def body_products():
    pg = T['products']
    out = page_head(pg, device('leimbek-shop-inicio', '', '') if EXPORT else device('holago', 'holago-m', 'HolaGo'))
    for n, p in enumerate(pg['items']):
        mark = (f'<img class="mk" src="{U(p["logo"])}" alt="">' if p['logo'] else f'<span class="mk" style="background:{p["color"]}" aria-hidden="true">{p["mark"]}</span>')
        if EXPORT and p['name'] == 'Passport to English':
            mark = f'<img class="mk" src="{U("passport-icon")}" alt="" style="background:#fff;object-fit:contain;padding:3px">'
        cap = f'<p class="muted sm" style="padding-top:10px">{e(pg["preview_label"])}</p>' if p['preview'] and p['name'] != 'Leimbek Shop' else ''
        out += f'''
<section class="sec {"mist" if n % 2 == 0 else ""}"><div class="w"><div class="feat{" flip" if n % 2 else ""}">
<div>{browser(PRODIMG.get(p["img"], p["img"]), PRALT[LANG].get(p["img"], p["name"]))}{cap}</div>
<div class="tx"><div class="row" style="flex-wrap:nowrap;gap:14px">{mark}<div><h2 class="t3">{e(p["name"])}</h2><span class="st">{e(p["st_label"])}</span></div></div>
<p class="lede">{e(p["d"])}</p><h3 class="k">{e(pg["feat_label"])}</h3>{ul(p["feats"])}
<p class="price">{e(p["price"])}<small>{e(p["price_note"])}</small></p>{gold_or(p["href"], p["cta"], "p-navy")}</div></div></div></section>'''
        if p['cimg']:
            out += f'''
<section class="sec night"><div class="w"><div class="feat flip">
<div>{browser(p["cimg"], PRALT[LANG]['class'])}</div>
<div class="tx"><h2 class="t2" style="font-size:clamp(30px,3.4vw,44px)">{e(pg["class_h"])}</h2><p class="lede">{e(pg["class_p"])}</p>{ul(p["cls"])}</div></div></div></section>'''
    out += f'''
<section class="sec{" mist" if EXPORT else ""}"><div class="w" style="max-width:760px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:18px"><h2 class="t2">{e(pg["idea_h"])}</h2><p class="lede">{e(pg["idea_p"])}</p>{gold_or(wa(pg["idea_msg"]), pg["idea_cta"], "p-navy")}</div></section>'''
    return out

MP_ANDROID = 'https://multipad.leimbekwebstudio.com/descargar.html'

PRALT = {
 'en': {'multipad.webp': 'Multipad code editor with several windows open', 'holago.webp': 'HolaGo Spanish course, course screen', 'passport.webp': 'Passport to English course, course screen', 'leimbek-shop-store.webp': 'Leimbek Shop storefront', 'class': 'Multipad classroom mode'},
 'es': {'multipad.webp': 'Editor de código Multipad con varias ventanas abiertas', 'holago.webp': 'Curso de español HolaGo, pantalla del curso', 'passport.webp': 'Curso Passport to English, pantalla del curso', 'leimbek-shop-store.webp': 'Tienda Leimbek Shop', 'class': 'Modo aula de Multipad'},
}
PJALT = {
 'en': {'jc-citas.webp': 'Booking calendar of JC Events', 'jc-sitio.webp': 'JC Events website', 'guille-autos.webp': 'Guille Autos website, vehicle catalog', 'kon.webp': 'Kön Arquitectura website',
        'devportal.webp': 'DevPortal course platform', 'holago.webp': 'HolaGo Spanish course', 'passport.webp': 'Passport to English course', 'leimbek-shop.webp': 'Leimbek Shop storefront',
        'multipad.webp': 'Multipad code editor', 'scriptgen.webp': 'ScriptGen AI script generator'},
 'es': {'jc-citas.webp': 'Calendario de citas de JC Events', 'jc-sitio.webp': 'Sitio web de JC Events', 'guille-autos.webp': 'Sitio web de Guille Autos, catálogo de vehículos', 'kon.webp': 'Sitio web de Kön Arquitectura',
        'devportal.webp': 'Plataforma de cursos DevPortal', 'holago.webp': 'Curso de español HolaGo', 'passport.webp': 'Curso Passport to English', 'leimbek-shop.webp': 'Tienda Leimbek Shop',
        'multipad.webp': 'Editor de código Multipad', 'scriptgen.webp': 'Generador de guiones ScriptGen AI'},
}

def body_projects():
    pg = T['projects']
    its = pg['items']
    pst = pg['stats']
    if EXPORT:
        its = sorted(its, key=lambda x: 0 if x['h'] == 'Leimbek Shop' else 1)
        its = its + [dict(img='scriptgen.webp', mimg='', kind=('Web app' if LANG == 'en' else 'App web'), h='ScriptGen AI', place=('Online' if LANG == 'en' else 'En línea'),
               d=('A script generator for short videos. You write the idea and it returns a script for TikTok, Reels or Shorts with a hook, structure, caption and tips.' if LANG == 'en' else
                  'Un generador de guiones para videos cortos. Escribes la idea y devuelve un guion para TikTok, Reels o Shorts con gancho, estructura, texto de descripción y consejos.'),
               built=(['Duration, tone and hook style options', 'Scripts in English, Spanish, Portuguese or French', 'Built with React and the Claude API', 'Free to try online'] if LANG == 'en' else
                      ['Opciones de duración, tono y tipo de gancho', 'Guiones en español, inglés, portugués o francés', 'Hecho con React y la API de Claude', 'Se prueba gratis en línea']),
               href='https://scriptgen-ai-zeta.vercel.app/')]
        pst = [(str(len(its)), pst[0][1])] + list(pst[1:])
    stats = ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in pst)
    stats_sec = f'<section class="sec night" style="padding:clamp(40px,5vw,64px) 0"><div class="w"><div class="stats">{stats}</div></div></section>'
    out = page_head(pg, '<div class="hero-dup">' + device('holago-curso', '', '') + '</div>' if EXPORT else device(its[0]['img'], its[0]['mimg'], its[0]['h'])) + (stats_sec if EXPORT else '')
    for n, c in enumerate(its):
        dark = (n % 2 == 1) if EXPORT else (n % 2 == 0)
        chips = ''.join(f'<li>{e(x)}</li>' for x in c['built'])
        out += f'''
<section class="sec {"night" if dark else "mist"}"><div class="w"><div class="feat{" flip" if dark else ""}">
<a href="{e(c["href"])}" style="text-decoration:none;display:block"{' tabindex="-1" aria-hidden="true"' if EXPORT else ''}>{device(c["img"], c["mimg"], PJALT[LANG].get(c["img"], c["h"]))}</a>
<div class="tx">{(f'<img class="o-clogo" src="{U("guille-logo")}" alt="" width="420" height="216">' if (EXPORT and c["h"] == "Guille Autos") else '')}<p class="sm" style="font-weight:600;color:{"#E8B54A" if dark else "#8A5F0B"}">{e(c["kind"])}{"" if (EXPORT and c["place"] in ("Online", "En línea")) else " · " + e(c["place"])}</p>
<h2 class="t2" style="font-size:clamp(30px,3.4vw,44px)">{e(c["h"])}</h2><p class="lede">{e(c["d"])}</p>
<h3 class="k">{e(pg["built_label"])}</h3><ul class="chips {"" if dark else "l"}">{chips}</ul>
<div class="row" style="gap:10px;padding-top:6px">{gold_or(c["href"], pg["open_label"], "p-gold" if dark else "p-navy", f'<span class="sr-only">: {e(c["h"])}</span>')}{(f'<a class="o-btn o-btn-gold" href="{e(MP_ANDROID)}" target="_blank" rel="noopener">{e("Download for Android" if LANG == "en" else "Descargar para Android")}<span class="sr-only">: Multipad</span></a>' if c["h"] == "Multipad" else f'<a class="o-btn o-btn-gold" href="{e(wa(T["wa_quote"]))}" target="_blank" rel="noopener">{WA_SVG}{e(pg["like_cta"])}<span class="sr-only">: {e(c["h"])}</span></a>') if EXPORT else pill(wa(T["wa_quote"]), pg["like_cta"], "p-line")}</div></div></div></div></section>'''
    out += f'''
<section class="sec"><div class="w" style="max-width:760px;text-align:center;display:flex;flex-direction:column;align-items:center;gap:18px"><h2 class="t2">{e(pg["end_h"])}</h2><p class="lede">{e(pg["end_p"])}</p>{gold_or(wa(T["wa_quote"]), T["close_cta"])}</div></section>'''
    return out

def body_process():
    pg = T['process']
    icons = ['chat', 'doc', 'tool', 'rocket']
    if EXPORT:
        icons = ['chat', 'doc', 'tool', 'globe']
        steps = ''.join(f'<li><span class="tl-ic" aria-hidden="true">{ic(icons[n], 28)}</span><div class="tl-card"><p class="tl-n" aria-hidden="true">{n+1:02d}</p><h2>{e(a)}</h2><p>{e(d)}</p>'
                        f'<p class="get">{ic("check", 20, w=2.4)}<span><b>{e(pg["get_label"])}:</b> {e(g)}</span></p></div></li>'
                        for n, (a, d, g) in enumerate(pg['steps']))
        return page_head(pg, mvis=device('jc-galeria', '', '')) + f'''
<section class="sec mist" style="padding-top:clamp(48px,6vw,80px)"><div class="w"><ol class="timeline" role="list">{steps}</ol></div></section>
<section class="sec night"><div class="w" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(380px,100%),1fr));gap:48px 80px">
<div class="tx"><h2 class="t2" style="font-size:clamp(30px,3.4vw,44px)">{e(pg["need_h"])}</h2>{ul(pg["need"])}</div>
<div class="tx"><h2 class="t2" style="font-size:clamp(30px,3.4vw,44px)">{e(pg["after_h"])}</h2><p class="lede">{e(pg["after_p"])}</p>{gold_wa(T["wa_quote"], T["close_cta"])}</div></div></section>'''
    pg = T['process']
    icons = ['chat', 'doc', 'tool', 'rocket']
    steps = ''.join(f'<li class="tlc"><div class="row" style="justify-content:space-between;flex-wrap:nowrap"><span class="n">{n+1:02d}</span>{('<span class="o-tile">'+ic(icons[n], 28)+'</span>') if EXPORT else ('<span style="color:#0A1630">'+ic(icons[n], 30)+'</span>')}</div>'
                    f'<h2 class="t3" style="font-size:28px">{e(a)}</h2><p class="muted">{e(d)}</p><p class="get">{ic("check", 20, w=2.4)}<span><b style="font-weight:600">{e(pg["get_label"])}:</b> {e(g)}</span></p></li>'
                    for n, (a, d, g) in enumerate(pg['steps']))
    return page_head(pg) + f'''
<section class="sec mist" style="padding-top:clamp(48px,6vw,80px)"><div class="w"><ol style="list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(440px,100%),1fr));gap:20px">{steps}</ol></div></section>
<section class="sec night"><div class="w" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(380px,100%),1fr));gap:48px 80px">
<div class="tx"><h2 class="t2" style="font-size:clamp(30px,3.4vw,44px)">{e(pg["need_h"])}</h2>{ul(pg["need"])}</div>
<div class="tx"><h2 class="t2" style="font-size:clamp(30px,3.4vw,44px)">{e(pg["after_h"])}</h2><p class="lede">{e(pg["after_p"])}</p>{gold_wa(T["wa_quote"], T["close_cta"])}</div></div></section>'''

TEAM = {
  'en': [
    ('gustavo-about.webp', 'Gustavo Leimbek', 'Founder and web developer',
     'Gustavo worked 15 years in the editorial systems department of a newspaper in Mexico, the last 10 as its head. Since 2016 he has provided remote IT support in the United States, and for more than three years he has built websites, booking systems and online stores. He holds an A.A.S. in Software & Web Development.'),
    ('jesse-about.webp', 'Jesse Leimbek', 'Co-founder',
     'Jesse has a B.A. in Graphic Design from San José State University and has worked as a substitute teacher in Clark County elementary schools since 2019. He holds a 120-hour TESOL certificate and works in English and Spanish.')],
  'es': [
    ('gustavo-about.webp', 'Gustavo Leimbek', 'Fundador y desarrollador web',
     'Gustavo trabajó 15 años en el departamento de sistemas editoriales de un periódico en México, los últimos 10 como jefe del área. Desde 2016 da soporte técnico remoto en Estados Unidos, y desde hace más de tres años programa sitios web, sistemas de citas y tiendas en línea. Tiene un A.A.S. en Software & Web Development.'),
    ('jesse-about.webp', 'Jesse Leimbek', 'Cofundador',
     'Jesse tiene una licenciatura (B.A.) en Diseño Gráfico de San José State University y trabaja como profesor sustituto en escuelas primarias del condado de Clark desde 2019. Tiene un certificado TESOL de 120 horas y trabaja en inglés y español.')]}

TEAM_FACTS = {
 'en': [['15 years in editorial systems','A.A.S. in Software & Web Development','English, Spanish and Portuguese'],
        ['B.A. in Graphic Design','TESOL certificate, 120 hours','Substitute teacher since 2019','English and Spanish']],
 'es': [['15 años en sistemas editoriales','A.A.S. en Software & Web Development','Español, inglés y portugués'],
        ['Licenciatura en Diseño Gráfico','Certificado TESOL de 120 horas','Profesor sustituto desde 2019','Español e inglés']]}

def body_about():
    pg = T['about']
    team = ''
    for o in C.OWNERS:
        team += f'''<article class="feat"><img src="{U(o["photo"])}" alt="{e(o["name"])}" style="width:100%;max-width:460px;aspect-ratio:1;object-fit:cover;border-radius:40px;display:block">
<div class="tx"><h3 class="t3">{e(o["name"])}</h3><p style="color:#8A5F0B;font-weight:600">{e(o["role"][LANG])}</p>{"".join(f'<p class="muted">{e(x)}</p>' for x in o["bio"][LANG])}
<ul class="chips l">{"".join(f"<li>{e(f)}</li>" for f in o["facts"][LANG])}</ul><a class="tl" href="{o["link"]}">{e(pg["more_label"])}<span aria-hidden="true"> ›</span></a></div></article>'''
    if EXPORT:
        team = ''.join(
            f'<article class="o-person big{" rev" if n else ""}"><img src="{U(ph)}" alt="{e(nm)}" loading="lazy"><div class="t"><h3>{e(nm)}</h3><p class="r">{e(rl)}</p><p>{e(bio)}</p>'
            f'<ul class="o-chips">{"".join(f"<li>{e(f)}</li>" for f in TEAM_FACTS[LANG][n])}</ul></div></article>'
            for n, (ph, nm, rl, bio) in enumerate(TEAM[LANG]))
        team = f'<div class="o-teamcol">{team}</div>'
    vicons = ['chat', 'doc', 'check', 'globe']
    values = ''.join(f'<div class="card" style="padding:28px;gap:12px;background:#F4F5F8"><span style="color:#8A5F0B">{ic(vicons[n], 30)}</span><h3 class="t4">{e(a)}</h3><p class="muted" style="font-size:17px">{e(d)}</p></div>' for n, (a, d) in enumerate(pg['values']))
    visual = f'<img src="{U("logo")}" alt="Leimbek Web Studio" style="width:100%;max-width:380px;height:auto;display:block;margin:0 auto">'
    if EXPORT:
        visual = (f'<video class="o-logovid" muted playsinline preload="none" width="696" height="361" poster="{U("logo-anim-final")}" aria-label="Leimbek Web Studio">'
                  f'<source src="{U("logo-anim-webm")}" type="video/webm"><source src="{U("logo-anim")}" type="video/mp4"></video>')
        values = ''.join(f'<div class="card" style="padding:28px;gap:12px;background:#F4F5F8"><span class="o-tile">{ic(vicons[n], 28)}</span><h3 class="t4">{e(a)}</h3><p class="muted" style="font-size:17px">{e(d)}</p></div>' for n, (a, d) in enumerate(pg['values']))
    return page_head(pg, visual) + f'''
<section class="sec mist"><div class="w"><div class="hd"><h2 class="t2">{e(pg["team_h"])}</h2></div>{team}</div></section>
<section class="sec"><div class="w"><div class="hd"><h2 class="t2">{e(pg["values_h"])}</h2></div>
<div class="cards" style="grid-template-columns:repeat(auto-fit,minmax(min(250px,100%),1fr))">{values}</div></div></section>'''

def body_faq():
    pg = T['faq']
    groups = ''.join(f'<div style="margin-bottom:44px"><h2 class="t3" style="margin-bottom:10px">{e(g)}</h2>' + ''.join(f'<details><summary><span>{e(q)}</span><span class="pl" aria-hidden="true">+</span></summary><p>{e(a)}</p></details>' for q, a in qas) + '</div>' for g, qas in pg['groups'])
    side = f'''<aside style="background:#0A1630;color:#fff;border-radius:32px;padding:clamp(24px,3vw,36px);display:flex;flex-direction:column;gap:16px;align-self:start;position:sticky;top:84px" class="night">
<h3 class="t3" style="font-size:28px">{e(pg["side_h"])}</h3><p class="bub me" style="color:#0E1B33">{e(pg["side_q"])}</p><p class="bub them" style="color:#0E1B33">{e(pg["side_a"])}</p>
{gold_wa(T["wa_quote"], pg["side_cta"])}<p class="muted sm">{e(T["mail_or"])} <span style="color:#fff">{EMAIL}</span></p></aside>'''
    return page_head(pg, mvis=device('leimbek-shop-store', '', '')) + f'<section class="sec" style="padding-top:0"><div class="w" style="display:grid;grid-template-columns:repeat(auto-fit,minmax(min(380px,100%),1fr));gap:48px 64px;align-items:start"><div>{groups}</div>{side}</div></section>'

PRIV = {
 'en': dict(h1='Privacy policy', lede='What this website does with your information. It is short because the site collects very little.', secs=[
   ('What the contact form does', 'The form does not store or send anything by itself. When you press the WhatsApp or email button, your device opens WhatsApp or your email app with the details you typed. You decide whether to send them. Leimbek Web Studio only receives what you send.'),
   ('What the chat assistant does', 'The WhatsApp bubble opens an automated assistant. If you leave your name, email and WhatsApp number, we store them with the conversation and your project details to reply to you and prepare your proposal. We do not sell them or share them for advertising. You can use the chat without leaving your details. Your browser remembers the conversation while the tab is open.'),
   ('Cookies and analytics', 'This website does not set cookies and does not use analytics or advertising trackers. Fonts and most images load from this site. Product screenshots load from our store, shop.leimbekwebstudio.com. Our web host keeps standard server logs (IP address, browser and date).'),
   ('What we do with messages you send', 'We use your message to reply to you and to prepare a quote. We do not sell it or share it for advertising. WhatsApp (Meta) or your email provider will process the message under their own policies.'),
   ('Payments', 'This site does not take payments. HolaGo, Passport to English, PhotoEvent and Leimbek Shop take card payments through Stripe on their own sites, and each has its own terms.'),
   ('Links to other sites', 'Some links open WhatsApp, social networks and our other sites in a new tab. Those sites have their own privacy practices.'),
   ('Contact', 'To ask about or delete a message or the details you left us, write to ' + EMAIL + '.')]),
 'es': dict(h1='Política de privacidad', lede='Qué hace este sitio con tu información. Es corta porque el sitio recoge muy poco.', secs=[
   ('Qué hace el formulario de contacto', 'El formulario no guarda ni envía nada por sí solo. Al tocar el botón de WhatsApp o de correo, tu dispositivo abre WhatsApp o tu app de correo con los datos que escribiste. Tú decides si los envías. Leimbek Web Studio solo recibe lo que tú envías.'),
   ('Qué hace el asistente del chat', 'El globo de WhatsApp abre un asistente automático. Si nos dejas tu nombre, email y número de WhatsApp, los guardamos junto con la conversación y los datos de tu proyecto para responderte y preparar tu propuesta. No los vendemos ni los compartimos con fines de publicidad. Puedes usar el chat sin dejar tus datos. Mientras la pestaña está abierta, tu navegador recuerda la conversación.'),
   ('Cookies y analítica', 'Este sitio no usa cookies, analítica ni rastreadores de publicidad. Las fuentes y la mayoría de las imágenes se cargan desde este sitio. Las capturas de productos se cargan desde nuestra tienda, shop.leimbekwebstudio.com. Nuestro hosting guarda registros estándar del servidor (dirección IP, navegador y fecha).'),
   ('Qué hacemos con los mensajes que envías', 'Usamos tu mensaje para responderte y preparar una cotización. No lo vendemos ni lo compartimos con fines de publicidad. WhatsApp (Meta) o tu proveedor de correo procesan el mensaje según sus propias políticas.'),
   ('Pagos', 'Este sitio no cobra. HolaGo, Passport to English, PhotoEvent y Leimbek Shop cobran con tarjeta mediante Stripe en sus propios sitios, y cada uno tiene sus propios términos.'),
   ('Enlaces a otros sitios', 'Algunos enlaces abren WhatsApp, redes sociales y nuestros otros sitios en una pestaña nueva. Esos sitios tienen sus propias prácticas de privacidad.'),
   ('Contacto', 'Para consultar o borrar un mensaje o los datos que nos dejaste, escribe a ' + EMAIL + '.')]),
}

def body_privacy():
    pg = PRIV[LANG]
    secs = ''.join(f'<h2 class="t3" style="margin:36px 0 10px">{e(h)}</h2><p class="muted">{e(t)}</p>' for h, t in pg['secs'])
    return page_head(pg) + f'<section class="sec" style="padding-top:0"><div class="w"><div style="max-width:760px">{secs}</div></div></section>'

BODIES = dict(home=body_home, services=body_services, products=body_products, projects=body_projects, process=body_process, about=body_about, faq=body_faq, privacy=body_privacy)

def doc(key, height):
    body = BODIES[key]()
    return f'''<!doctype html>
<html lang="{LANG}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Leimbek Web Studio, {key}</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Cinzel:wght@400..700&family=Cormorant+Garamond:wght@400..700&family=Source+Sans+3:wght@400..700&display=swap">
<style>{CSS}</style>
</helmet>
<div class="page">
{header(key)}
<main>{body}
{closing()}</main>
{footer()}
</div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":1440,"height":{height}}}}}'>
{SCRIPT}
</script>
</body>
</html>
'''

def phone_doc(key, h):
    name = PAGEFILE[key].replace('.dc.html', '')
    return f'''<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{key} on a phone</title>
<script src="./support.js"></script>
</head>
<body>
<x-dc>
<helmet>
<style>body{{margin:0}}</style>
</helmet>
<div style="width: 100%"><dc-import name="{name}" hint-size="100%,{h - 100}px"></dc-import></div>
</x-dc>
<script type="text/x-dc" data-dc-script data-props='{{"$preview":{{"width":390,"height":{h}}}}}'>
class Component extends DCLogic {{
  renderVals() {{ return {{}}; }}
}}
</script>
</body>
</html>
'''

TITLES = {'home': 'Home', 'services': 'Services', 'products': 'Products', 'projects': 'Projects', 'process': 'How we work', 'about': 'About us', 'faq': 'FAQ'}
PAGEFILE = {k: f'Page{n}{k.capitalize()}.dc.html' for n, k in enumerate(C.ROUTES)}

if __name__ == '__main__':
    hp = '/home/claude/gen/heights.json'
    hts = json.load(open(hp)) if os.path.exists(hp) else {}
    for f in os.listdir(OUT):
        if f.startswith(('Page', 'Phone')) or f == 'Main.dc.html':
            os.remove(os.path.join(OUT, f))
    boards, order = {}, []
    x = 0
    for k in C.ROUTES:
        h = hts.get(k, {}).get('d', 6000)
        open(f'{OUT}/{PAGEFILE[k]}', 'w').write(doc(k, h))
        boards[PAGEFILE[k]] = dict(x=x, y=0, w=1440, h=h, title=f'{TITLES[k]}, computadora', expand='fill', is_interactive=True)
        order.append(PAGEFILE[k]); x += 1520
    for k in C.ROUTES:
        h = hts.get(k, {}).get('p', 9000)
        fn = 'Phone' + PAGEFILE[k][4:]
        open(f'{OUT}/{fn}', 'w').write(phone_doc(k, h))
        boards[fn] = dict(x=x, y=0, w=390, h=h, title=f'{TITLES[k]}, teléfono', expand='fill', is_interactive=True)
        order.append(fn); x += 470
    boards['Current.dc.html'] = dict(x=x + 40, y=0, w=1440, h=900, title='Portada actual, para comparar')
    order.append('Current.dc.html')
    json.dump({"v": 3, "createdOnFiles": {"v": 1, "at": "2026-12-17T15:00:00Z"}, "title": "Leimbek Web Studio: demo de rediseño", "launch": {"view": "canvas"},
               "pages": [], "boards": boards, "order": order, "notes": {}, "designSystems": []}, open(f'{OUT}/canvas.json', 'w'))
    print('ok', len(order))
