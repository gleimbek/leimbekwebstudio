/* Bot de Leimbek Web Studio. Convierte el globo de WhatsApp (.o-waf) en un chat.
   Si algo falla, el globo sigue funcionando como enlace normal a WhatsApp. */
(function () {
"use strict";
var globe = document.querySelector("a.o-waf");
if (!globe || !window.fetch || !document.body.attachShadow || window.__lwbot) return;
window.__lwbot = true;

var demo = window.LWB_DEMO || null;
var base = document.currentScript && document.currentScript.src ? document.currentScript.src.replace(/[^\/]*$/, "") : "/bot/";
var L = (document.documentElement.lang || "en").slice(0, 2) === "es" ? "es" : "en";
var T = {
es: {
  title: "Asistente de Leimbek", sub: "Automático. El equipo responde en 24 h o menos.", open: "Abrir el chat de ayuda", close: "Cerrar el chat", log: "Conversación",
  hi: "¡Hola! Soy el asistente automático de Leimbek Web Studio. ¿En qué te ayudo?", ph: "Escribe tu pregunta", send: "Enviar pregunta", typing: "Escribiendo…",
  quote: "Quiero mi propuesta gratis", human: "Hablar con una persona", more: "Otra pregunta", moreA: "Claro. Elige un tema o escribe tu pregunta.",
  quoteA: "¡Con gusto! Son tres preguntas rápidas para preparar tu propuesta.\n\n1 de 3. ¿Qué tipo de proyecto es?",
  types: ["Sitio web para mi negocio", "Sistema de citas", "Tienda en línea", "Herramientas para educación", "Soporte para mi sitio actual", "Todavía no sé"],
  needA: "2 de 3. ¿Qué necesitas?", need: "Cuéntanos tu proyecto", needPh: "Qué vendes, qué quieres que la gente haga en el sitio, sitios que te gustan...", eNeed: "Escribe qué necesitas para continuar.", biz: "Nombre del negocio (opcional)", cont: "Continuar",
  budA: "3 de 3. ¿Qué presupuesto aproximado tienes?", buds: ["Todavía no sé", "Menos de $500", "De $500 a $1,500", "De $1,500 a $3,000", "Más de $3,000"],
  lastA: "¡Listo! ¿A dónde te mandamos la propuesta con el precio por escrito? Sin compromiso.",
  rows: { type: "Proyecto", biz: "Negocio", budget: "Presupuesto", need: "Necesito" }, mq: "Quiero una propuesta.",
  humanA: "Claro. Déjanos tus datos para no perder el contacto y seguimos por WhatsApp.",
  unk: "Esa respuesta prefiero que te la dé el equipo. Déjanos tus datos y seguimos por WhatsApp.",
  again: "Ya tenemos tus datos. Puedes seguir ahora mismo con el equipo por WhatsApp.", anon: "Puedes escribirle directo al equipo por WhatsApp.",
  found: "Esto encontré en Leimbek Shop, con descarga inmediata:",
  thx: "¡De nada! Aquí estoy si te surge otra duda.", hello: "¡Hola! Cuéntame qué necesitas o elige un tema.",
  name: "Nombre", email: "Email", phone: "WhatsApp", cc: "Código de país", save: "Enviar mis datos", saving: "Enviando…", skip: "Seguir sin dejar mis datos",
  eN: "Escribe tu nombre.", eE: "Revisa el email, por ejemplo ana@correo.com.", eP: "Escribe el número completo, con código de área.",
  priv: "Los usamos solo para responderte.", privL: "Privacidad", privU: "/es/privacidad/",
  ok: function (n) { return "¡Gracias, " + n + "! Recibimos tus datos y te contactamos en 24 horas o menos. Si prefieres no esperar, escríbenos ahora:"; },
  fail: "No pudimos guardar tus datos en este momento. Mándalos por WhatsApp con este botón, el mensaje ya está escrito:",
  wa: "Continuar en WhatsApp", newTab: " (se abre en una pestaña nueva)", you: "Cliente", bot: "Bot",
  m1: "Hola, vi leimbekwebstudio.com.", m2: "Soy ", m3: "Mi consulta: ", m4: "Quiero una propuesta para mi negocio."
},
en: {
  title: "Leimbek assistant", sub: "Automated. The team replies within 24 h.", open: "Open the help chat", close: "Close the chat", log: "Conversation",
  hi: "Hi! I am the automated assistant at Leimbek Web Studio. How can I help?", ph: "Type your question", send: "Send question", typing: "Typing…",
  quote: "Get my free proposal", human: "Talk to a person", more: "Another question", moreA: "Sure. Pick a topic or type your question.",
  quoteA: "Gladly! Three quick questions so we can prepare your proposal.\n\n1 of 3. What type of project is it?",
  types: ["Website for my business", "Booking system", "Online store", "Tools for education", "Support for my current site", "Not sure yet"],
  needA: "2 of 3. What do you need?", need: "Tell us about your project", needPh: "What you sell, what you want people to do on the site, sites you like...", eNeed: "Tell us what you need to continue.", biz: "Business name (optional)", cont: "Continue",
  budA: "3 of 3. What is your approximate budget?", buds: ["Not sure yet", "Under $500", "$500 to $1,500", "$1,500 to $3,000", "More than $3,000"],
  lastA: "All set! Where should we send the proposal with the price in writing? No strings attached.",
  rows: { type: "Project", biz: "Business", budget: "Budget", need: "I need" }, mq: "I would like a proposal.",
  humanA: "Of course. Leave your details so we don't lose touch, and we continue on WhatsApp.",
  unk: "I would rather have the team answer that one. Leave your details and we continue on WhatsApp.",
  again: "We already have your details. You can continue with the team on WhatsApp right now.", anon: "You can message the team directly on WhatsApp.",
  found: "Here is what I found in Leimbek Shop, with instant download:",
  thx: "You're welcome! I'm here if anything else comes up.", hello: "Hi! Tell me what you need or pick a topic.",
  name: "Name", email: "Email", phone: "WhatsApp", cc: "Country code", save: "Send my details", saving: "Sending…", skip: "Continue without leaving my details",
  eN: "Enter your name.", eE: "Check the email, for example ana@mail.com.", eP: "Enter the full number, with area code.",
  priv: "We only use them to reply to you.", privL: "Privacy", privU: "/privacy/",
  ok: function (n) { return "Thank you, " + n + "! We have your details and will contact you within 24 hours. If you would rather not wait, message us now:"; },
  fail: "We could not save your details right now. Send them on WhatsApp with this button, the message is already written:",
  wa: "Continue on WhatsApp", newTab: " (opens in a new tab)", you: "Client", bot: "Bot",
  m1: "Hi, I saw leimbekwebstudio.com.", m2: "I am ", m3: "My question: ", m4: "I would like a proposal for my business."
}}[L];
var CC = [["1","US/CA"],["52","MX"],["54","AR"],["591","BO"],["55","BR"],["56","CL"],["57","CO"],["506","CR"],["593","EC"],["503","SV"],["34","ES"],["502","GT"],["504","HN"],["505","NI"],["507","PA"],["595","PY"],["51","PE"],["598","UY"],["58","VE"]];
var INTENT = {
  human: /\b(hablar|comunicarme|contactar|talk|speak|chat)\b.*\b(alguien|ustedes|persona|humano|asesor|agente|gustavo|jesse|person|human|someone|agent|you|team|equipo)\b|\b(llamenme|me llaman|me pueden llamar|una llamada|call me)\b|^(una )?(persona|humano|asesor|agente|human|agent|person)$/,
  quote: /\b(quiero|necesito|mandame|dame|me interesa|want|need|send me|interested in)\b.*\b(propuesta|cotizacion|presupuesto|proposal|quote|estimate)\b/,
  thx: /^(muchas )?(gracias|thanks|thank you|ok|okay|perfecto|perfect|listo|great|genial|obrigad[oa])[\s!.]*(muchas gracias|gracias|thanks|thank you)?[\s!.]*$/,
  hello: /^(hola|buenas|buenos dias|buenas tardes|buenas noches|hi|hello|hey|ola)[\s!.,]*$/
};

/* ---------- estado: dura solo mientras la pestaña está abierta ---------- */
var S = { log: [], sent: false, quoted: false, lead: {}, p: {} };
try { var old = JSON.parse(sessionStorage.getItem("lwbot")); if (old && old.L === L) S = old.S; } catch (e) {}
function keep() { try { sessionStorage.setItem("lwbot", JSON.stringify({ L: L, S: S })); } catch (e) {} }

var kb = null, cat = [], ai = true, ui = null, busy = false;

function norm(s) { return s.toLowerCase().normalize("NFD").replace(/[\u0300-\u036f]/g, "").replace(/[^a-z0-9@.+ ]/g, " ").replace(/\s+/g, " ").trim(); }
/* Frases exactas valen más que palabras sueltas. */
function match(q) {
  var t = " " + norm(q) + " ", best = null, top = 0;
  kb.faq.forEach(function (f) {
    var n = 0;
    f.kw.es.concat(f.kw.en.filter(function (k) { return f.kw.es.indexOf(k) < 0; })).forEach(function (k) {
      if (t.indexOf(" " + k) >= 0) n += (k.indexOf(" ") > 0 ? 2 : 1) * (f.w || 1);
    });
    if (n > top) { top = n; best = f; }
  });
  return best;
}
/* Busca en el catálogo de la tienda cuando preguntan por una plantilla o material. */
var GEN = "plantilla plantillas template templates web website sitio pagina paginas pages page bilingue bilingual para for una unos con the and del los las que tienen tienes have you do any hay algun alguna busco quiero need want precio cuesta cuanto much does cost shop tienda store venden sell".split(" ");
function shop(q) {
  var t = norm(q); if (!cat.length || !/plantilla|template|guia|cheat|workbook|cuaderno|infografi|infographic|sopa|word search|prompt|libro|book|pdf/.test(t)) return null;
  var w = t.split(" ").filter(function (x) { return x.length > 2 && GEN.indexOf(x) < 0; }).map(function (x) { return x.replace(/e?s$/, ""); });
  var hit = cat.map(function (c) {
    var h = " " + norm((c.es || "") + " " + (c.en || "") + " " + c.s.replace(/-/g, " ")), n = 0;
    w.forEach(function (x) { if (h.indexOf(" " + x) >= 0) n++; });
    return { c: c, n: n };
  }).filter(function (x) { return x.n; }).sort(function (a, b) { return b.n - a.n; });
  if (!hit.length) return null;
  return T.found + "\n" + hit.filter(function (x) { return x.n === hit[0].n; }).slice(0, 3).map(function (x) {
    var c = x.c, es = c.es && (L === "es" || !c.en);
    return "\n" + (es ? c.es : c.en || c.es) + (c.p ? ": $" + c.p.replace(".00", "") : "") + "\nhttps://shop.leimbekwebstudio.com/" + (es ? "es/" : "") + "p/" + c.s;
  }).join("\n");
}
function harvest(q) {
  var e = q.match(/[^\s@,;<>]+@[^\s@,;<>]+\.[a-z]{2,}/i), p = q.match(/\+?\d[\d\s().-]{7,}\d/);
  if (e) S.lead.email = e[0];
  if (p && p[0].replace(/\D/g, "").length >= 8) S.lead.phone = p[0].trim();
}
function post(file, body) {
  var c = window.AbortController ? new AbortController() : null, t = setTimeout(function () { if (c) c.abort(); }, 30000);
  return fetch(base + file, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body), signal: c ? c.signal : undefined })
    .then(function (r) { clearTimeout(t); return r.json().then(function (j) { j.status = r.status; return j; }); });
}
function waLink(full) {
  var q = S.log.filter(function (m) { return m.r === "user" && !m.chip; }).map(function (m) { return m.t; });
  var topics = S.log.filter(function (m) { return m.r === "user" && m.chip === 2; }).map(function (m) { return m.t; });
  var ask = (q.length ? q.slice(-3) : topics.slice(-2)).join(" / ").slice(0, 500), l = S.lead;
  var a = [T.m1 + (full && l.name ? " " + T.m2 + l.name + "." : ""), S.p.type ? T.mq : ask ? T.m3 + ask : T.m4];
  Object.keys(T.rows).forEach(function (k) { if (S.p[k]) a.push(T.rows[k] + ": " + S.p[k]); });
  if (full && l.email) a.push(T.email + ": " + l.email);
  if (full && l.phone) a.push(T.phone + ": +" + String(l.phone).replace(/\D/g, ""));
  return "https://wa.me/" + (kb ? kb.whatsapp : "17256001802") + "?text=" + encodeURIComponent(a.join("\n"));
}

/* ---------- interfaz ---------- */
function el(tag, cls, txt) { var n = document.createElement(tag); if (cls) n.className = cls; if (txt != null) n.textContent = txt; return n; }
var WA = '<svg viewBox="0 0 24 24" width="20" height="20" fill="currentColor" aria-hidden="true">' + (globe.querySelector("svg") ? globe.querySelector("svg").innerHTML : "") + "</svg>";
/* Hoja de estilos aparte: la política de seguridad del sitio no permite <style> en la página. */
var VER = ((document.currentScript && document.currentScript.src.match(/\?.*$/)) || [""])[0];

function build() {
  var host = el("div"); document.body.appendChild(host);
  var r = host.attachShadow({ mode: "open" }), st = el(demo ? "style" : "link"), p = el("section", "p");
  if (demo) st.textContent = demo.css; else { st.rel = "stylesheet"; p.style.visibility = "hidden"; st.onload = st.onerror = function () { p.style.visibility = ""; focusIn(); }; st.href = base + "bot.css" + VER; }
  p.setAttribute("role", "dialog"); p.setAttribute("aria-label", T.title);
  var h = el("header"), img = el("img"), d = el("div"), x = el("button", "x");
  img.src = (demo && demo.logo) || "/img/fenix.webp"; img.alt = ""; img.onerror = function () { img.remove(); };
  d.append(el("b", "", T.title), el("small", "", T.sub));
  x.type = "button"; x.setAttribute("aria-label", T.close);
  x.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M6 6l12 12M18 6 6 18"/></svg>';
  h.append(img, d, x);
  var l = el("div", "l"); l.setAttribute("role", "log"); l.setAttribute("aria-label", T.log); l.tabIndex = 0;
  var f = el("form", "b"), i = el("input"), g = el("button", "g");
  i.placeholder = T.ph; i.setAttribute("aria-label", T.ph); i.maxLength = 500; i.autocomplete = "off"; i.enterKeyHint = "send";
  g.setAttribute("aria-label", T.send);
  g.innerHTML = '<svg viewBox="0 0 24 24" width="22" height="22" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M5 12h14M13 6l6 6-6 6"/></svg>';
  f.append(i, g); p.append(h, l, f); r.append(st, p);
  x.onclick = hide;
  p.addEventListener("keydown", function (e) { if (e.key === "Escape") hide(); });
  f.addEventListener("submit", function (e) { e.preventDefault(); var q = i.value.trim(); if (!q || busy || !kb) return; i.value = ""; ask(q); });
  ui = { p: p, l: l, i: i };
}
function down(n) { ui.l.scrollTop = n && n.offsetHeight > ui.l.clientHeight * .7 ? n.offsetTop - ui.l.offsetTop - 12 : ui.l.scrollHeight; }
function draw(r, t) {
  var m = el("div", "m " + r);
  t.split(/(https:\/\/[^\s)]+[^\s).,])/).forEach(function (s, k) {
    if (k % 2) { var a = el("a", "", s.replace(/^https:\/\//, "").replace(/\/$/, "")); a.href = s; a.target = "_blank"; a.rel = "noopener"; m.append(a); } else m.append(s);
  });
  ui.l.append(m); return m;
}
function say(r, t, chip) { S.log.push({ r: r, t: t, chip: chip || 0 }); if (S.log.length > 60) S.log.shift(); keep(); draw(r, t); down(); }
function clear() { ui.l.querySelectorAll(".c,form.f").forEach(function (n) { n.remove(); }); }
function chips(list) {
  var c = el("div", "c");
  list.forEach(function (o) { var b = el("button", "", o[0]); b.type = "button"; b.onclick = function () { if (busy) return; clear(); say("user", o[0], o[2] || 1); focusIn(); o[1](); }; c.append(b); });
  ui.l.append(c); down();
}
function menu() {
  chips(kb.faq.filter(function (f) { return f.menu; }).map(function (f) { return [f.label[L], function () { answer(f.a[L]); }, 2]; }).concat([[T.human, function () { handoff(T.humanA); }]]));
}
function next() { chips([[T.quote, quote], [T.human, function () { handoff(T.humanA); }], [T.more, function () { say("bot", T.moreA); menu(); }]]); }
function answer(t) { say("bot", t); next(); }
function wa(full) {
  var a = el("a", "w"); a.href = waLink(full); a.target = "_blank"; a.rel = "noopener"; a.innerHTML = WA;
  a.append(T.wa, el("span", "v", T.newTab)); ui.l.append(a); down();
}
function handoff(t) {
  if (S.sent) { say("bot", T.again); wa(true); return; }
  say("bot", t); form();
}

/* Encuesta de propuesta: las mismas preguntas del formulario "Cuéntanos tu proyecto".
   Si el cliente la interrumpe con otra duda, continúa donde se quedó. */
function quote() {
  var p = S.p;
  if (S.sent && S.quoted) { say("bot", T.again); wa(true); return; }
  function pick(list, k) { chips(list.map(function (t) { return [t, function () { p[k] = t; keep(); quote(); }]; })); }
  if (!p.type) { say("bot", T.quoteA); pick(T.types, "type"); }
  else if (!p.need) { say("bot", T.needA); needForm(); }
  else if (!p.budget) { say("bot", T.budA); pick(T.buds, "budget"); }
  else { say("bot", T.lastA); form(); }
}
function needForm() {
  var f = el("form", "f"), l1 = el("label", "", T.need), ta = el("textarea"), e = el("p", "e", T.eNeed), l2 = el("label", "", T.biz), i = el("input"), d1 = el("div"), d2 = el("div");
  f.noValidate = true; ta.id = "lw-need"; l1.htmlFor = ta.id; ta.rows = 3; ta.maxLength = 1000; ta.placeholder = T.needPh; ta.required = true;
  e.id = "lw-need-e"; e.hidden = true; ta.setAttribute("aria-describedby", e.id); i.id = "lw-biz"; l2.htmlFor = i.id; i.maxLength = 120; i.autocomplete = "organization";
  ta.addEventListener("input", function () { e.hidden = true; ta.removeAttribute("aria-invalid"); });
  d1.append(l1, ta, e); d2.append(l2, i); f.append(d1, d2, el("button", "g", T.cont));
  f.addEventListener("submit", function (ev) {
    ev.preventDefault(); var v = ta.value.trim();
    if (!v) { e.hidden = false; ta.setAttribute("aria-invalid", "true"); ta.focus(); return; }
    S.p.need = v; S.p.biz = i.value.trim(); clear(); say("user", v, 1); focusIn(); quote();
  });
  ui.l.append(f); down(f);
}

function form() {
  var f = el("form", "f"), F = {}; f.noValidate = true;
  function field(k, type, ac, err) {
    var d = el("div"), lb = el("label", "", T[k]), i = el("input"), e = el("p", "e", err);
    i.id = "lw-" + k; i.type = type; i.autocomplete = ac; i.maxLength = 120; lb.htmlFor = i.id; e.id = i.id + "-e"; e.hidden = true;
    i.value = S.lead[k] || ""; i.setAttribute("aria-describedby", e.id); i.required = true;
    i.addEventListener("input", function () { mark(k, true); });
    d.append(lb, i, e); f.append(d); F[k] = { i: i, e: e, d: d };
  }
  function mark(k, ok) { F[k].e.hidden = ok; if (ok) F[k].i.removeAttribute("aria-invalid"); else F[k].i.setAttribute("aria-invalid", "true"); }
  field("name", "text", "name", T.eN); field("email", "email", "email", T.eE); field("phone", "tel", "tel-national", T.eP);
  var cc = el("select"), row = el("div", "r"); cc.setAttribute("aria-label", T.cc);
  CC.forEach(function (c) { var o = el("option", "", c[1] + " +" + c[0]); o.value = c[0]; cc.append(o); });
  F.phone.d.insertBefore(row, F.phone.e); row.append(cc, F.phone.i);
  var hp = el("input", "h"); hp.name = "website"; hp.tabIndex = -1; hp.autocomplete = "off"; hp.setAttribute("aria-hidden", "true");
  var b = el("button", "g", T.save), s = el("button", "s", T.skip), n = el("p", "n", T.priv + " "), pl = el("a", "", T.privL);
  s.type = "button"; pl.href = T.privU; pl.target = "_blank"; n.append(pl); f.append(hp, n, b, s);
  s.onclick = function () { clear(); say("bot", T.anon); wa(false); };
  f.addEventListener("submit", function (e) {
    e.preventDefault(); if (b.disabled) return;
    var raw = F.phone.i.value.trim(), dg = raw.replace(/\D/g, ""), intl = raw.charAt(0) === "+" || raw.slice(0, 2) === "00";
    var ph = intl ? dg.replace(/^00/, "") : dg.length === 11 && cc.value === "1" && dg.charAt(0) === "1" ? dg : cc.value + dg;
    var v = { name: F.name.i.value.trim(), email: F.email.i.value.trim(), phone: ph };
    var ok = { name: v.name.length > 1, email: /^[^\s@]+@[^\s@]+\.[^\s@.]{2,}$/.test(v.email), phone: cc.value === "1" && !intl ? ph.length === 11 : ph.length >= 10 && ph.length <= 15 };
    var first = null; Object.keys(ok).forEach(function (k) { mark(k, ok[k]); if (!ok[k] && !first) first = k; });
    if (first) { F[first].i.focus(); return; }
    b.disabled = true; b.textContent = T.saving;
    var body = Object.assign({ lang: L, page: location.pathname, website: hp.value, project: S.p, chat: S.log.map(function (m) { return (m.r === "user" ? T.you : T.bot) + ": " + m.t; }).join("\n").slice(-4800) }, v);
    (demo ? new Promise(function (r) { setTimeout(r, 600, { ok: true }); }) : post("lead.php", body)).then(function (j) {
      if (j.fields && j.fields.length) { j.fields.forEach(function (k) { if (F[k]) mark(k, false); }); b.disabled = false; b.textContent = T.save; F[j.fields[0]].i.focus(); return; }
      done(j.ok === true);
    }, function () { done(false); });
    function done(good) { v.phone = "+" + v.phone; S.lead = v; S.sent = good; S.quoted = good && !!S.p.budget; clear(); say("bot", good ? T.ok(v.name.split(" ")[0]) : T.fail); wa(true); focusIn(); }
  });
  ui.l.append(f); down(f);
}

function ask(q) {
  clear(); harvest(q); say("user", q);
  var t = norm(q);
  if (INTENT.thx.test(t)) { say("bot", T.thx); return; }
  if (INTENT.hello.test(t)) { say("bot", T.hello); menu(); return; }
  if (INTENT.human.test(t)) { handoff(T.humanA); return; }
  if (INTENT.quote.test(t)) { quote(); return; }
  function local() { var p = shop(q), f; if (p) { answer(p); return; } f = match(q); if (f) answer(f.a[L]); else handoff(T.unk); }
  if (!ai || demo) { local(); return; }
  busy = true; var w = draw("bot t", T.typing); down();
  post("chat.php", { page: location.pathname, messages: S.log.slice(-12).map(function (m) { return { role: m.r === "user" ? "user" : "assistant", content: m.t }; }) }).then(function (j) {
    busy = false; w.remove(); if (j.ai === false) ai = false;
    if (!j.reply && !j.human && !j.quote) { local(); return; }
    if (j.quote) { if (j.reply) say("bot", j.reply); quote(); return; }
    if (j.human) handoff(j.reply || T.unk); else answer(j.reply);
  }, function () { busy = false; w.remove(); local(); });
}

function start() {
  if (!S.log.length) { say("bot", T.hi); menu(); return; }
  S.log.forEach(function (m) { draw(m.r, m.t); });
  if (S.sent) wa(true); next();
}
function show() {
  if (ui) ui.p.hidden = false;
  else {
    build();
    (demo ? Promise.resolve(demo.kb) : fetch(base + "kb.json", { cache: "no-cache" }).then(function (r) { if (!r.ok) throw 0; return r.json(); }))
      .then(function (k) {
        kb = k; start();
        if (demo) cat = demo.cat; else fetch(base + "catalogo.json").then(function (r) { return r.json(); }).then(function (c) { cat = c; }, function () {});
      }, function () { draw("bot", T.anon); wa(false); });
  }
  globe.style.visibility = "hidden";
  focusIn();
}
/* En celular no se abre el teclado hasta que la persona toca el campo. */
function focusIn() { (matchMedia("(pointer:coarse)").matches ? ui.l : ui.i).focus({ preventScroll: true }); }
function hide() { ui.p.hidden = true; globe.style.visibility = ""; globe.focus(); }

/* El sitio oculta el globo en celulares; con el bot sí se muestra. */
if (getComputedStyle(globe).display === "none") globe.style.display = "grid";
globe.setAttribute("role", "button"); globe.setAttribute("aria-haspopup", "dialog"); globe.setAttribute("aria-label", T.open);
globe.addEventListener("click", function (e) { if (e.ctrlKey || e.metaKey || e.shiftKey) return; e.preventDefault(); show(); });
globe.addEventListener("keydown", function (e) { if (e.key === " ") { e.preventDefault(); show(); } });
})();
