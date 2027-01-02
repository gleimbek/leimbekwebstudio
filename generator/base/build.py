"""Genera el sitio de Leimbek Web Studio en dist/: inglés en la raíz (idioma principal) y español en /es/.
Una página por sección del menú; los textos están en content.py.
Uso: python3 build.py"""
import html, json, os, shutil
from PIL import Image, ImageDraw, ImageFont

from content import T, ROUTES, OWNERS, SITE, LINKEDIN, GITHUB, MULTIPAD, EMAIL, WA as WA_NUMBER, wa
import urllib.parse
ROOT = os.path.dirname(os.path.abspath(__file__))
SRC, DIST = os.path.join(ROOT, 'src'), os.path.join(ROOT, 'dist')
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf'


ICON = {
    'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.2-.2-.5-.3Z"/></svg>',
    'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
    'search': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    'chat': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-5A8 8 0 1 1 21 12Z"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg>',
    'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3Z"/></svg>',
    'doc': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M14 3H7a2 2 0 0 0-2 2v14a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2V8Z"/><path d="M14 3v5h5M9 13h6M9 17h4"/></svg>',
    'tool': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="m8 9-4 3 4 3M16 9l4 3-4 3M13.5 5l-3 14"/></svg>',
    'rocket': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M5 15c-1.5 1.3-2 4-2 6 2 0 4.7-.5 6-2M9 18l-3-3c1.5-6 6-11 14-12-1 8-6 12.5-11 15Z"/><circle cx="15" cy="9" r="1.6"/></svg>',
    'menu': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    'fb': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8V6.2c0-.8.2-1.2 1.4-1.2H17V2h-2.6C11.3 2 10 3.6 10 6.1V8H8v3h2v11h4V11h2.7l.3-3Z"/></svg>',
    'in': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 3.5a2 2 0 1 1 0 4 2 2 0 0 1 0-4ZM3 9h3v12H3zm6 0h2.9v1.7h.1A3.2 3.2 0 0 1 14.9 9c3.1 0 3.6 2 3.6 4.6V21h-3v-6.5c0-1.6 0-3.5-2.1-3.5S11 12.7 11 14.4V21H9z"/></svg>',
    'x': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.3-8.3L2 3h6.3l4.4 5.8Zm-1.1 16.2h1.7L7.4 4.7H5.6Z"/></svg>',
    'link': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1 1"/><path d="M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1-1"/></svg>',
    'share': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 14v5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-5"/></svg>',
}

e = html.escape
PAGES = [k for k in ROUTES if k != 'home']
NAV = list(ROUTES)  # el menú empieza con Home

def R(key, t):
    return ROUTES[key][t['lang']]

def ul(items, cls='ticks'):
    return f'<ul class="{cls}">' + ''.join(f'<li>{e(x)}</li>' for x in items) + '</ul>'

def more(href, label, dark=False):
    return f'<p class="more-row"><a class="more{" on-dark" if dark else ""}" href="{href}">{e(label)}</a></p>'

def ext(href):
    return f'href="{e(href)}" target="_blank" rel="noopener"'

def wa_btn(msg, label, cls='btn btn-gold'):
    return f'<a class="{cls}" {ext(wa(msg))}>{ICON["wa"]}{e(label)}</a>'

def flat_faq(t):
    return [qa for _, qas in t['faq']['groups'] for qa in qas]

def faq_html(qas):
    return '<div class="faq-list">' + ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in qas) + '</div>'

def mailto(t):
    return f'mailto:{EMAIL}?subject=' + urllib.parse.quote(t['mail_subject'])

def mail_line(t):
    return f'<p class="mail-line">{e(t["mail_or"])} <a href="{e(mailto(t))}">{EMAIL}</a></p>'

def contact_form(t):
    f = t['form']
    opts = lambda xs: ''.join(f'<option>{e(x)}</option>' for x in xs)
    data = e(json.dumps({k: f[k] for k in ('intro', 'l_name', 'l_business', 'l_type', 'l_budget', 'l_msg')} | {'wa': WA_NUMBER, 'email': EMAIL, 'subject': t['mail_subject']}, ensure_ascii=False), quote=True)
    return f'''<form class="cform" data-cfg="{data}">
    <h3>{e(f['h'])}</h3>
    <label>{e(f['name'])}<input name="name" autocomplete="name" required></label>
    <label>{e(f['business'])}<input name="business" autocomplete="organization"></label>
    <div class="cform-row">
      <label>{e(f['type'])}<select name="type">{opts(f['types'])}</select></label>
      <label>{e(f['budget'])}<select name="budget">{opts(f['budgets'])}</select></label>
    </div>
    <label>{e(f['msg'])}<textarea name="msg" rows="4" required placeholder="{e(f['msg_ph'])}"></textarea></label>
    <div class="cform-btns">
      <button class="btn btn-gold" type="submit" value="wa">{ICON['wa']}{e(f['send_wa'])}</button>
      <button class="btn btn-ghost" type="submit" value="mail">{e(f['send_mail'])}</button>
    </div>
    <p class="cform-note">{e(f['note'])}</p>
  </form>'''

def share_close(t):
    sl = t['share_labels']
    share = ''.join(f'<a data-share="{k}" href="#" target="_blank" rel="noopener">{ICON[i]}{sl[k]}</a>' for k, i in [('whatsapp', 'wa'), ('facebook', 'fb'), ('linkedin', 'in'), ('x', 'x')])
    share += f'<button type="button" data-share="copy">{ICON["link"]}{sl["copy"]}</button><button type="button" data-share="native">{ICON["share"]}{sl["native"]}</button>'
    return f'''
<section class="share"><div class="wrap">
  <div><h2>{e(t['share_h'])}</h2><p>{e(t['share_p'])}</p></div>
  <div class="share-btns">{share}</div>
</div></section>

<section class="close" id="contact"><div class="wrap"><div class="close-card">
  <div class="close-text">
    <img class="close-logo" src="/img/logo.webp" alt="Leimbek Web Studio" width="640" height="533">
    <h2>{e(t['close_h'])}</h2>
    <p>{e(t['close_p'])}</p>
    <div class="ctas">
      {wa_btn(t['wa_quote'], t['close_cta'])}
      <a class="btn btn-ghost" href="{R('about', t)}">{e(t['close_cta2'])}</a>
    </div>
    {mail_line(t)}
  </div>
  {contact_form(t)}
</div></div></section>'''

# ───────── Portada ─────────
def body_home(t):
    h = t['home']
    gains = ''.join(f'<div class="gain"><span class="ic">{ICON[i]}</span><div><h3>{e(a)}</h3><p>{e(d)}</p></div></div>' for i, a, d in h['gains'])
    svcs = ''
    icons = ['globe', 'chat', 'search', 'doc', 'tool']
    for n, s in enumerate(t['services']['items']):
        cls = ('main alt' if n == 1 else 'main') if s['main'] else ''
        btn = 'btn btn-gold btn-sm' if s['main'] else 'btn btn-ghost btn-sm'
        svcs += (f'<article class="svc {cls}"><div class="svc-img"><img src="/img/{s["img"]}" alt="" width="1200" height="750" loading="lazy"></div>'
                 f'<div class="svc-body"><span class="svc-ic">{ICON[icons[n]]}</span><h3>{e(s["h"])}</h3><p>{e(s["d"])}</p>{ul(s["incl"][:3])}'
                 f'<div class="svc-foot"><a class="{btn}" {ext(wa(s["msg"]))}>{ICON["wa"] if s["main"] else ""}{e(s["cta"])}</a>'
                 f'<a class="svc-link" href="{R("services", t)}#{s["id"]}">{e(h["svc_link"])}</a></div></div></article>')
    prods = ''
    for p_ in t['products']['items']:
        btn = 'btn-gold' if p_['st'] == 'live' else 'btn-ghost'
        prods += (f'<article class="prod"><div class="prod-top"><span class="prod-logo" style="background:{p_["color"]}" aria-hidden="true">{p_["mark"]}</span>'
                  f'<div><h3>{e(p_["name"])}</h3><span class="status {p_["st"]}">{e(p_["st_label"])}</span></div></div>'
                  f'<div class="prod-body"><p>{e(p_["d"])}</p><p class="price">{e(p_["price"])}<small>{e(p_["price_note"])}</small></p>'
                  f'<a class="btn {btn} btn-sm" {ext(p_["href"])}>{e(p_["cta"])}</a></div></article>')
    cases = ''.join(
        f'<a class="case{" big" if n < 2 else ""}" {ext(c["href"])}><img src="/img/{c["img"]}" alt="{e(c["h"])}" loading="lazy" width="1200" height="675">'
        f'<div><p class="kind">{e(c["kind"])}</p><h3>{e(c["h"])}</h3><p>{e(c["d"])}</p></div></a>'
        for n, c in enumerate(t['projects']['items']))
    steps = ''.join(f'<li><h3>{e(a)}</h3><p>{e(g)}</p></li>' for a, _, g in t['process']['steps'])
    faqs = flat_faq(t)
    trust = ''.join(f'<div><b>{e(a)}</b><span>{e(c)}</span></div>' for a, c in h['trust'])
    o = OWNERS[0]
    return f'''
<section class="hero"><div class="wrap">
  <div>
    <h1>{h['h1']}</h1>
    <p class="lede">{e(h['lede'])}</p>
    <div class="ctas">
      {wa_btn(t['wa_quote'], h['cta1'])}
      <a class="btn btn-ghost" href="{R('projects', t)}">{e(h['cta2'])}</a>
    </div>
    <p class="promise">{ICON['check']}<span>{e(h['promise'])}</span></p>
  </div>
  <figure class="showcase">
    <div class="sc-back">{browser('kon.webp', 'Kön Arquitectura', lazy=False)}</div>
    <div class="sc-front">{browser('jc-sitio.webp', 'JC Events', lazy=False)}</div>
    <div class="phone sc-phone"><img src="/img/guille-m.webp" alt="Guille Autos" width="390" height="844"></div>
    <figcaption>{e(h['show_cap'])}</figcaption>
  </figure>
</div></section>

<section class="trust"><div class="wrap">{trust}</div></section>

<section><div class="wrap">
  <div class="sec-head"><h2>{e(h['gains_h'])}</h2><p>{e(h['gains_p'])}</p></div>
  <div class="gains">{gains}</div>
</div></section>

<section class="services"><div class="wrap">
  <div class="sec-head"><h2>{e(t['nav']['services'])}</h2><p>{e(h['svc_p'])}</p></div>
  <div class="svc-grid">{svcs}</div>
  {more(R('services', t), h['svc_more'])}
</div></section>

<section><div class="wrap">
  <div class="sec-head"><h2>{e(t['nav']['products'])}</h2><p>{e(h['prod_p'])}</p></div>
  <div class="prods">{prods}</div>
  {more(R('products', t), h['prod_more'])}
</div></section>

<section class="work"><div class="wrap">
  <div class="sec-head"><h2>{e(t['nav']['projects'])}</h2><p>{e(h['work_p'])}</p></div>
  <div class="work-grid">{cases}</div>
  {more(R('projects', t), h['work_more'], dark=True)}
</div></section>

<section><div class="wrap">
  <div class="sec-head"><h2>{e(t['nav']['process'])}</h2><p>{e(h['steps_p'])}</p></div>
  <ol class="steps">{steps}</ol>
  {more(R('process', t), h['steps_more'])}
</div></section>

<section class="about"><div class="wrap">
  <div class="about-photo"><img src="/img/{o['photo']}" alt="{e(o['name'])}" width="560" height="560" loading="lazy"></div>
  <div><h2>{e(h['about_h'])}</h2><p>{e(h['about_p'])}</p>
  <p class="who"><b>{e(o['name'])}</b>, {e(o['role'][t['lang']].lower())}</p>
  {more(R('about', t), h['about_more'])}</div>
</div></section>

<section><div class="wrap">
  <div class="sec-head"><h2>{e(t['faq']['h1'])}</h2></div>
  {faq_html([faqs[i] for i in t['faq']['home_ids']])}
  {more(R('faq', t), h['faq_more'])}
</div></section>
'''

# ───────── Piezas visuales ─────────
def browser(img, alt, lazy=True):
    return (f'<div class="browser"><div class="browser-bar"><i></i><i></i><i></i></div>'
            f'<img src="/img/{img}" alt="{e(alt)}" width="1200" height="750"{" loading=\"lazy\"" if lazy else ""}></div>')

def device(img, mimg, alt, lazy=True):
    phone = f'<div class="phone"><img src="/img/{mimg}" alt="" width="390" height="844" loading="lazy"></div>' if mimg else ''
    return f'<div class="device{" has-phone" if mimg else ""}">{browser(img, alt, lazy)}{phone}</div>'

def fan(imgs):
    return '<div class="fan">' + ''.join(f'<img src="/img/{i}" alt="" width="1200" height="750">' for i in imgs) + '</div>'

def page_head(pg, visual=''):
    cls = 'page-head with-visual' if visual else 'page-head'
    return (f'<section class="{cls}"><div class="wrap"><div class="ph-text"><h1>{e(pg["h1"])}</h1><p class="lede">{e(pg["lede"])}</p></div>'
            f'{f"<div class=\"ph-visual\">{visual}</div>" if visual else ""}</div></section>')

# ───────── Servicios ─────────
def body_services(t):
    pg = t['services']
    its = pg['items']
    jump = ''.join(f'<a href="#{s["id"]}">{e(s["h"])}</a>' for s in its)
    out = page_head(pg, fan(['jc-sitio.webp', 'devportal.webp', 'leimbek-shop.webp']))
    out += f'<nav class="jump" aria-label="{e(pg["jump"])}"><div class="wrap">{jump}</div></nav>'
    for n, s in enumerate(its):
        out += f'''
<section class="feature{" flip" if n % 2 else ""}" id="{s['id']}"><div class="wrap">
  <div class="feature-visual">{device(s['img'], s['mimg'], s['h'])}</div>
  <div class="feature-text">
    <h2>{e(s['h'])}</h2>
    <p class="detail-d">{e(s['d'])}</p>
    <p class="detail-for"><b>{e(pg['for_label'])}:</b> {e(s['who'])}</p>
    <h3>{e(pg['incl_label'])}</h3>{ul(s['incl'])}
    <h3>{e(pg['need_label'])}</h3>{ul(s['need'], 'dots')}
    {wa_btn(s['msg'], s['cta'])}
  </div>
</div></section>'''
    out += f'''
<section class="band dark"><div class="wrap">
  <h2>{e(pg['extras_h'])}</h2>{ul(pg['extras'], 'ticks cols')}
</div></section>'''
    return out

# ───────── Productos ─────────
def prod_mark(p_):
    if p_['logo']:
        return f'<img class="prod-svg" src="/img/{p_["logo"]}" alt="" width="52" height="52">'
    return f'<span class="prod-logo" style="background:{p_["color"]}" aria-hidden="true">{p_["mark"]}</span>'

def body_products(t):
    pg = t['products']
    out = page_head(pg, fan(['holago.webp', 'passport.webp', 'multipad.webp']))
    for n, p_ in enumerate(pg['items']):
        btn = 'btn-gold' if p_['st'] == 'live' else 'btn-ghost'
        cap = f'<p class="cap">{e(pg["preview_label"])}</p>' if p_['preview'] else ''
        out += f'''
<section class="feature{" flip" if n % 2 else ""}"><div class="wrap">
  <div class="feature-visual">{browser(p_['img'], p_['name'])}{cap}</div>
  <div class="feature-text">
    <div class="prod-top">{prod_mark(p_)}<div><h2>{e(p_['name'])}</h2><span class="status {p_['st']}">{e(p_['st_label'])}</span></div></div>
    <p class="detail-d">{e(p_['d'])}</p>
    <h3>{e(pg['feat_label'])}</h3>{ul(p_['feats'])}
    <p class="price">{e(p_['price'])}<small>{e(p_['price_note'])}</small></p>
    <a class="btn {btn}" {ext(p_['href'])}>{e(p_['cta'])}</a>
  </div>
</div></section>'''
        if p_['cimg']:
            out += f'''
<section class="feature dark flip"><div class="wrap">
  <div class="feature-visual">{browser(p_['cimg'], pg['class_h'])}</div>
  <div class="feature-text">
    <h2>{e(pg['class_h'])}</h2>
    <p class="detail-d">{e(pg['class_p'])}</p>
    {ul(p_['cls'])}
  </div>
</div></section>'''
    out += f'''
<section class="band"><div class="wrap narrow">
  <h2>{e(pg['idea_h'])}</h2><p>{e(pg['idea_p'])}</p>{wa_btn(pg['idea_msg'], pg['idea_cta'])}
</div></section>'''
    return out

# ───────── Proyectos ─────────
def body_projects(t):
    pg = t['projects']
    its = pg['items']
    stats = ''.join(f'<div><b>{e(a)}</b><span>{e(b)}</span></div>' for a, b in pg['stats'])
    out = page_head(pg, fan([c['img'] for c in its[:3]])) + f'<section class="stats"><div class="wrap">{stats}</div></section>'
    for n, c in enumerate(its):
        chips = ''.join(f'<li>{e(x)}</li>' for x in c['built'])
        out += f'''
<section class="proj{" dark" if n % 2 == 0 else ""}{" flip" if n % 2 else ""}"><div class="wrap">
  <a class="proj-visual" {ext(c['href'])}>{device(c['img'], c['mimg'], c['h'])}</a>
  <div class="proj-text">
    <p class="kind"><span>{e(c['kind'])}</span>{e(c['place'])}</p>
    <h2>{e(c['h'])}</h2>
    <p class="detail-d">{e(c['d'])}</p>
    <h3>{e(pg['built_label'])}</h3><ul class="chips">{chips}</ul>
    <div class="ctas">
      <a class="btn btn-gold" {ext(c['href'])}>{e(pg['open_label'])}</a>
      <a class="btn btn-ghost" {ext(wa(t['wa_quote']))}>{ICON['wa']}{e(pg['like_cta'])}</a>
    </div>
  </div>
</div></section>'''
    out += f'''
<section class="band"><div class="wrap narrow">
  <h2>{e(pg['end_h'])}</h2><p>{e(pg['end_p'])}</p>{wa_btn(t['wa_quote'], t['close_cta'])}
</div></section>'''
    return out

# ───────── Cómo trabajamos ─────────
def body_process(t):
    pg = t['process']
    icons = ['chat', 'doc', 'tool', 'rocket']
    steps = ''.join(
        f'<li><span class="tl-ic">{ICON[icons[n]]}</span><div class="tl-card"><p class="tl-n">{n + 1:02d}</p><h2>{e(a)}</h2><p>{e(d)}</p>'
        f'<p class="get">{ICON["check"]}<span><b>{e(pg["get_label"])}:</b> {e(g)}</span></p></div></li>'
        for n, (a, d, g) in enumerate(pg['steps']))
    return page_head(pg) + f'''
<section><div class="wrap"><ol class="timeline">{steps}</ol></div></section>
<section class="band dark"><div class="wrap two">
  <div><h2>{e(pg['need_h'])}</h2>{ul(pg['need'])}</div>
  <div><h2>{e(pg['after_h'])}</h2><p>{e(pg['after_p'])}</p>{wa_btn(t['wa_quote'], t['close_cta'])}</div>
</div></section>'''

# ───────── Nosotros ─────────
def body_about(t):
    pg, L = t['about'], t['lang']
    team = ''
    for o in OWNERS:
        team += f'''
  <article class="owner">
    <div class="about-photo"><img src="/img/{o['photo']}" alt="{e(o['name'])}" width="560" height="560" loading="lazy"></div>
    <div>
      <h3>{e(o['name'])}</h3><p class="role">{e(o['role'][L])}</p>
      {''.join(f'<p>{e(x)}</p>' for x in o['bio'][L])}
      <ul class="facts">{''.join(f'<li>{e(f)}</li>' for f in o['facts'][L])}</ul>
      <a class="more" {ext(o['link'])}>{e(pg['more_label'])}</a>
    </div>
  </article>'''
    vicons = ['chat', 'doc', 'check', 'globe']
    values = ''.join(f'<div class="value"><span class="ic">{ICON[vicons[n]]}</span><h3>{e(a)}</h3><p>{e(d)}</p></div>' for n, (a, d) in enumerate(pg['values']))
    visual = '<img class="ph-logo" src="/img/logo.webp" alt="Leimbek Web Studio" width="640" height="533">'
    return page_head(pg, visual) + f'''
<section class="team-sec"><div class="wrap">
  <div class="sec-head"><h2>{e(pg['team_h'])}</h2></div>
  <div class="team">{team}</div>
</div></section>
<section><div class="wrap">
  <div class="sec-head"><h2>{e(pg['values_h'])}</h2></div>
  <div class="values">{values}</div>
</div></section>'''

# ───────── Preguntas ─────────
def body_faq(t):
    pg = t['faq']
    groups = ''.join(f'<div class="faq-group"><h2>{e(g)}</h2>{faq_html(qas)}</div>' for g, qas in pg['groups'])
    side = f'''<aside class="ask"><h3>{e(pg['side_h'])}</h3>
      <p class="bubble me">{e(pg['side_q'])}</p><p class="bubble them">{e(pg['side_a'])}</p>
      {wa_btn(t['wa_quote'], pg['side_cta'])}{mail_line(t)}</aside>'''
    return page_head(pg) + f'<section><div class="wrap faq-layout"><div>{groups}</div>{side}</div></section>'

BODIES = dict(home=body_home, services=body_services, products=body_products, projects=body_projects,
              process=body_process, about=body_about, faq=body_faq)

def jsonld(t, key):
    if key == 'home':
        return {
            '@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'Leimbek Web Studio', 'url': SITE,
            'logo': f'{SITE}/img/icon-512.png', 'image': f'{SITE}/img/og-{t["lang"]}.png', 'description': t['home']['desc'],
            'founder': [{'@type': 'Person', 'name': o['name']} for o in OWNERS],
            'address': {'@type': 'PostalAddress', 'addressLocality': 'Las Vegas', 'addressRegion': 'NV', 'addressCountry': 'US'},
            'email': EMAIL, 'areaServed': ['US', 'Latin America'], 'availableLanguage': ['en', 'es', 'pt'],
            'sameAs': [LINKEDIN, GITHUB],
        }
    if key == 'faq':
        return {'@context': 'https://schema.org', '@type': 'FAQPage', 'mainEntity': [
            {'@type': 'Question', 'name': q, 'acceptedAnswer': {'@type': 'Answer', 'text': a}} for q, a in flat_faq(t)]}
    return None

def page(t, key):
    L = t['lang']
    other = 'es' if L == 'en' else 'en'
    pg = t[key]
    url = SITE + ROUTES[key][L]
    og = f'{SITE}/img/og-{L}.png'
    nav = ''.join(f'<a href="{R(k, t)}"{" aria-current=\"page\"" if k == key else ""}>{e(t["nav"][k])}</a>' for k in NAV)
    ld = jsonld(t, key)
    ld = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>\n' if ld else ''
    brand = f'<a class="brand" href="{R("home", t)}"><img src="/img/fenix.webp" alt="" width="206" height="200"><span><b>LEIMBEK</b><small>WEB STUDIO</small></span></a>'
    quote = wa(t['wa_quote'])
    foot_nav = ''.join(f'<li><a href="{R(k, t)}">{e(t["nav"][k])}</a></li>' for k in NAV)
    return f'''<!doctype html>
<html lang="{L}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(pg['title'])}</title>
<meta name="description" content="{e(pg['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}{ROUTES[key]['en']}">
<link rel="alternate" hreflang="es" href="{SITE}{ROUTES[key]['es']}">
<link rel="alternate" hreflang="x-default" href="{SITE}{ROUTES[key]['en']}">
<meta name="theme-color" content="#0f1f3d">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Leimbek Web Studio">
<meta property="og:title" content="{e(pg['title'])}">
<meta property="og:description" content="{e(pg['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t['og_alt'])}">
<meta property="og:locale" content="{'es_US' if L == 'es' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="/img/favicon.ico" sizes="any">
<link rel="icon" href="/img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="/img/apple-touch-icon.png">
<link rel="preload" href="/fonts/cormorant-garamond-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="/css/site.css?v=6">
{ld}</head>
<body class="pg-{key}">
<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="top"><div class="wrap">
  {brand}
  <nav class="nav" id="nav">{nav}</nav>
  <a class="lang" href="{ROUTES[key][other]}" hreflang="{other}" title="{t['other_name']}">{t['other_label']}</a>
  <a class="btn btn-gold btn-sm" href="{e(quote)}" target="_blank" rel="noopener">{ICON['wa']}{e(t['top_cta'])}</a>
  <button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="{e(t['menu'])}">{ICON['menu']}</button>
</div></header>

<main id="main">
{BODIES[key](t)}
{share_close(t)}
</main>

<footer class="foot"><div class="wrap">
  <div><a href="{R('home', t)}"><img class="foot-logo" src="/img/logo.webp" alt="Leimbek Web Studio" width="640" height="533"></a><p>{e(t['foot_tag'])}</p></div>
  <div><h3>{e(t['foot_h0'])}</h3><ul>{foot_nav}</ul></div>
  <div><h3>{e(t['foot_h1'])}</h3><ul><li><a href="https://holago.leimbekwebstudio.com/" target="_blank" rel="noopener">HolaGo</a></li><li><a href="https://english.leimbekwebstudio.com/" target="_blank" rel="noopener">Passport to English</a></li><li><a href="{MULTIPAD}" target="_blank" rel="noopener">Multipad</a></li><li><a href="https://shop.leimbekwebstudio.com/" target="_blank" rel="noopener">Leimbek Shop</a></li></ul></div>
  <div><h3>{e(t['foot_h2'])}</h3><ul><li><a href="{e(quote)}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="{e(mailto(t))}">{EMAIL}</a></li><li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></li><li>{e(t['foot_city'])}</li></ul></div>
  <p class="legal">© 2027 Leimbek Web Studio. {e(t['rights'])}</p>
</div></footer>

<a class="wa-float" href="{e(quote)}" target="_blank" rel="noopener" aria-label="{e(t['wa_float'])}">{ICON['wa']}</a>
<script src="/js/site.js?v=2" defer></script>
</body>
</html>
'''


def og_image(t):
    # Las imágenes para compartir ya vienen hechas en src/img; solo se vuelven a dibujar si falta alguna
    # (así la publicación automática en GitHub no necesita la fuente del sistema).
    if os.path.exists(os.path.join(SRC, 'img', f'og-{t["lang"]}.png')):
        return
    W, H = 1200, 630
    from PIL import ImageFilter
    logo = Image.open(os.path.join(SRC, 'img', 'logo-full.jpg')).convert('RGB')
    # Fondo: el mismo logo estirado y muy desenfocado, para que los bordes no se noten
    img = logo.resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(60))
    lh = 560
    front = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
    mask = Image.new('L', front.size, 0)
    d = ImageDraw.Draw(mask)
    d.rounded_rectangle((0, 0, front.width, front.height), radius=1, fill=255)
    mask = mask.filter(ImageFilter.GaussianBlur(0))
    # Borde suave: el logo se funde con el fondo en los últimos 60 px de cada lado
    fade = Image.new('L', front.size, 255)
    fd = ImageDraw.Draw(fade)
    for k in range(60):
        v = round(255 * k / 60)
        fd.rectangle((k, k, front.width - 1 - k, front.height - 1 - k), outline=v)
    img.paste(front, ((W - front.width) // 2, 0), fade)
    d = ImageDraw.Draw(img)
    small = ImageFont.truetype(FONT, 30) if os.path.exists(FONT) else ImageFont.load_default()
    u = 'leimbekwebstudio.com'
    d.text(((W - d.textlength(u, font=small)) / 2, 578), u, font=small, fill=(233, 214, 166))
    img.save(os.path.join(SRC, 'img', f'og-{t["lang"]}.png'), optimize=True)

HTACCESS = '''# Siempre por https y sin www
RewriteEngine On
RewriteCond %{HTTPS} off [OR]
RewriteCond %{HTTP_HOST} ^www\\. [NC]
RewriteRule ^ https://leimbekwebstudio.com%{REQUEST_URI} [L,R=301]

# Caché del navegador para fuentes, imágenes, estilos y scripts
<IfModule mod_expires.c>
  ExpiresActive On
  ExpiresByType font/woff2 "access plus 1 year"
  ExpiresByType image/webp "access plus 1 month"
  ExpiresByType image/png "access plus 1 month"
  ExpiresByType text/css "access plus 1 month"
  ExpiresByType application/javascript "access plus 1 month"
  ExpiresByType text/html "access plus 0 seconds"
</IfModule>
AddType font/woff2 .woff2
AddType image/webp .webp
'''

import hashlib, re
_HASH = {}
def stamp(html_text):
    """Agrega ?v=<huella del archivo> a imágenes, estilos y scripts locales, para que el navegador
    descargue la versión nueva apenas cambia un archivo (aunque conserve el mismo nombre)."""
    def rep(m):
        attr, path = m.group(1), m.group(2)
        f = os.path.join(SRC, path.lstrip('/'))
        if not os.path.isfile(f):
            return m.group(0)
        if f not in _HASH:
            _HASH[f] = hashlib.md5(open(f, 'rb').read()).hexdigest()[:8]
        return f'{attr}="{path}?v={_HASH[f]}"'
    return re.sub(r'(src|href)="(/(?:img|css|js)/[^"?]+)(?:\?v=[^"]*)?"', rep, html_text)

def main():
    for t in T.values():
        og_image(t)
    shutil.rmtree(DIST, ignore_errors=True)
    shutil.copytree(SRC, DIST, ignore=shutil.ignore_patterns('.*', 'logo-full.jpg'))
    for t in T.values():
        for key in ROUTES:
            out = os.path.join(DIST, ROUTES[key][t['lang']].strip('/'), 'index.html')
            os.makedirs(os.path.dirname(out), exist_ok=True)
            open(out, 'w').write(stamp(page(t, key)))
    open(os.path.join(DIST, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    urls = ''
    for key in ROUTES:
        alts = ''.join(f'<xhtml:link rel="alternate" hreflang="{l}" href="{SITE}{ROUTES[key][l]}"/>' for l in ('en', 'es'))
        for l in ('en', 'es'):
            urls += f'  <url><loc>{SITE}{ROUTES[key][l]}</loc>{alts}</url>\n'
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:xhtml="http://www.w3.org/1999/xhtml">\n'
        + urls + '</urlset>\n')
    open(os.path.join(DIST, '.htaccess'), 'w').write(HTACCESS)
    print('Sitio generado en', DIST)

if __name__ == '__main__':
    main()
