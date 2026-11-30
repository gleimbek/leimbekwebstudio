"""Genera el sitio de Leimbek Web Studio en dist/: inglés en la raíz (idioma principal) y español en /es/.
Uso: python3 build.py"""
import html, json, os, shutil, urllib.parse
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.dirname(os.path.abspath(__file__))
SRC, DIST = os.path.join(ROOT, 'src'), os.path.join(ROOT, 'dist')
SITE = 'https://leimbekwebstudio.com'
WA = '17256001802'
LINKEDIN = 'https://www.linkedin.com/in/gleimbek/'
GITHUB = 'https://github.com/gleimbek'
MULTIPAD = 'https://gleimbek.github.io/Multipad-site/'
FONT = '/usr/share/fonts/truetype/google-fonts/ofl/sourcesans3/SourceSans3[wght].ttf'

def wa(msg):
    return f'https://wa.me/{WA}?text=' + urllib.parse.quote(msg)

ICON = {
    'wa': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2Zm0 18.2a8.2 8.2 0 0 1-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1 1 12 20.2Zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1a6.7 6.7 0 0 1-3.3-2.9c-.2-.4.2-.4.7-1.3.1-.2 0-.3 0-.4l-.8-1.8c-.2-.5-.4-.4-.6-.4h-.5a1 1 0 0 0-.7.3 3 3 0 0 0-.9 2.2 5.2 5.2 0 0 0 1.1 2.8 11.9 11.9 0 0 0 4.6 4c1.7.7 2.4.8 3.2.7a2.8 2.8 0 0 0 1.8-1.3 2.3 2.3 0 0 0 .2-1.3c-.1-.1-.2-.2-.5-.3Z"/></svg>',
    'check': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M20 6 9 17l-5-5"/></svg>',
    'search': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><circle cx="11" cy="11" r="7"/><path d="m20 20-3.5-3.5"/></svg>',
    'chat': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linejoin="round" aria-hidden="true"><path d="M21 12a8 8 0 0 1-11.6 7.1L4 20.5l1.4-5A8 8 0 1 1 21 12Z"/></svg>',
    'phone': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><rect x="6" y="2.5" width="12" height="19" rx="2.5"/><path d="M11 18.5h2"/></svg>',
    'globe': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" aria-hidden="true"><circle cx="12" cy="12" r="9"/><path d="M3 12h18M12 3c2.5 2.7 3.8 5.7 3.8 9s-1.3 6.3-3.8 9c-2.5-2.7-3.8-5.7-3.8-9S9.5 5.7 12 3Z"/></svg>',
    'menu': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2.2" stroke-linecap="round" aria-hidden="true"><path d="M4 7h16M4 12h16M4 17h16"/></svg>',
    'fb': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M14 8V6.2c0-.8.2-1.2 1.4-1.2H17V2h-2.6C11.3 2 10 3.6 10 6.1V8H8v3h2v11h4V11h2.7l.3-3Z"/></svg>',
    'in': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M4.5 3.5a2 2 0 1 1 0 4 2 2 0 0 1 0-4ZM3 9h3v12H3zm6 0h2.9v1.7h.1A3.2 3.2 0 0 1 14.9 9c3.1 0 3.6 2 3.6 4.6V21h-3v-6.5c0-1.6 0-3.5-2.1-3.5S11 12.7 11 14.4V21H9z"/></svg>',
    'x': '<svg viewBox="0 0 24 24" fill="currentColor" aria-hidden="true"><path d="M17.8 3h3.1l-6.8 7.7L22 21h-6.2l-4.9-6.4L5.3 21H2.2l7.3-8.3L2 3h6.3l4.4 5.8Zm-1.1 16.2h1.7L7.4 4.7H5.6Z"/></svg>',
    'link': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" aria-hidden="true"><path d="M10 14a4.5 4.5 0 0 0 6.4 0l3-3a4.5 4.5 0 0 0-6.4-6.4l-1 1"/><path d="M14 10a4.5 4.5 0 0 0-6.4 0l-3 3a4.5 4.5 0 0 0 6.4 6.4l1-1"/></svg>',
    'share': '<svg viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2" stroke-linecap="round" stroke-linejoin="round" aria-hidden="true"><path d="M12 3v12M7 8l5-5 5 5M5 14v5a2 2 0 0 0 2 2h10a2 2 0 0 0 2-2v-5"/></svg>',
}

C = {
'en': dict(
  lang='en', path='/', other='/es/', other_label='ES', other_name='Español',
  title='Leimbek Web Studio | Websites that bring you customers',
  desc='Websites, booking systems and online stores for businesses and schools, in English and Spanish. Free proposal and quote over WhatsApp.',
  og_alt='Leimbek Web Studio logo: a golden phoenix on navy blue',
  og_line='Websites that bring you customers',
  skip='Skip to content',
  nav=[('#services', 'Services'), ('#products', 'Products'), ('#projects', 'Projects'), ('#how-i-work', 'How I work'), ('#faq', 'FAQ')],
  menu='Open menu', top_cta='Get a quote on WhatsApp',
  wa_quote='Hi Gustavo, I saw leimbekwebstudio.com and I would like a proposal for my business.',
  h1='A website your customers get in <span class="hl">5 seconds</span>, and then message you.',
  lede='I design and build websites, booking systems and online stores for businesses and schools, in English, Spanish or both. You tell me what you sell; I make sure it looks good, gets found and sells.',
  cta1='Get your free proposal', cta2='See projects',
  promise='No strings attached: you see the proposal and the price in writing first, then you decide.',
  studio_file='rosas-bakery.html', studio_cap='This is how a website comes together: code on the left, what your customer sees on the right.',
  sv_tag='Mexican sweet bread since 1998', sv_h="Rosa's Bakery", sv_p='Conchas, orejas and rosca fresh out of the oven, in Las Vegas.',
  sv_menu=[('Concha', '$1.50'), ('Oreja', '$1.75'), ('Rosca de reyes', '$24')], sv_btn='Order on WhatsApp',
  gains_h='What a good website changes',
  gains_p='A website is not decoration. It is the employee who answers at 3 a.m., in two languages, and never takes a day off.',
  gains=[
    ('search', 'People find you when they search for what you sell', 'Google and Maps show your business to people looking for exactly that, near you.'),
    ('chat', 'They message you with one tap', 'Every page has a button to your WhatsApp with the message already written. Fewer doubts, more orders.'),
    ('phone', 'It looks good on a phone', 'Almost all your customers will see you on their phone. I design for them first.'),
    ('globe', "You speak every customer's language", 'English and Spanish on the same site, so you do not lose half your customers.'),
  ],
  svc_h='Services', svc_p='Pick where to start. If you are not sure what you need, tell me about your business and I will tell you.',
  svcs=[
    ('main', 'A website for your business', 'So people find you, understand what you offer and message you.',
     ['Designed around your brand', 'Made for phones', 'In English, Spanish or both', 'WhatsApp button and quote form', 'Ready to show up on Google'],
     'I want my website', 'Hi Gustavo, I want a website for my business.'),
    ('main alt', 'Booking system', 'Customers book from their phone and you manage everything from a dashboard.',
     ['Services and opening hours calendar', 'Dashboard to accept or move appointments', 'Installs as an app on the phone', 'Like the one I built for JC Events'],
     'I want online booking', 'Hi Gustavo, I am interested in a booking system for my business.'),
    ('', 'Online store', 'Sell products or downloads and take card payments.',
     ['Secure payments with Stripe', 'Automatic file delivery', 'Dashboard with your sales'],
     'I want to sell online', 'Hi Gustavo, I want to sell online.'),
    ('', 'Tools for education', 'For teachers, tutors and schools.',
     ['Web courses with modules and exercises', 'Exams with a PDF certificate', 'Interactive class materials'],
     "Let's talk about your school", 'Hi Gustavo, I am interested in a tool for my classes.'),
    ('', 'Support and maintenance', 'Your site up to date, fast and secure, without you having to think about it.',
     ['Text, photo and price updates', 'Backups', 'Over 15 years of tech support'],
     'I need support', 'Hi Gustavo, I need support for my website.'),
  ],
  prod_h='Products', prod_p='Besides custom projects, Leimbek Web Studio builds its own tools.',
  prods=[
    ('MP', '#2a4068', 'Multipad', 'live', 'Available',
     'Free code editor for computer, tablet and phone, with several windows at once. It includes a classroom mode so HTML, CSS and JavaScript teachers can create exercises with automatic tests.',
     'Free', 'In English, Spanish, Portuguese and French', 'Download free', MULTIPAD, False),
    ('PE', '#a8172f', 'Passport to English', 'soon', 'Coming soon',
     'English course for daily life and work in the United States: 50 units in 5 levels, from beginner to advanced.',
     'From $10.99 a month', 'With a 7-day free trial', 'Tell me when it opens', wa('Hi Gustavo, let me know when Passport to English opens.'), True),
    ('LS', '#f07a24', 'Leimbek Store', 'soon', 'Coming soon',
     'Digital products ready to download: resources for your business and your classes.',
     'One-time payment', 'Instant download', 'Tell me when it opens', wa('Hi Gustavo, let me know when the store opens.'), True),
  ],
  work_h='Projects', work_p='Real work for businesses and schools. Tap any of them to see it running.',
  cases=[
    ('big', 'jc-citas.webp', 'Live project', 'JC Events: booking system', 'Customers of this event company in San Jose, California, book from their phone, and the owner manages appointments, services and photos from a dashboard.', 'https://jc-events-appointment.onrender.com/'),
    ('big', 'jc-sitio.webp', 'Website proposal', 'JC Events: website', 'Bilingual site with services, a gallery by event type, quote requests and direct WhatsApp.', 'https://gleimbek.github.io/JC_Events/'),
    ('', 'guille-autos.webp', 'Website proposal', 'Guille Autos', 'Car catalog with real photos and a form that writes the message and sends it on WhatsApp.', 'https://gleimbek.github.io/guilleautos/'),
    ('', 'kon.webp', 'Website proposal', 'Kön Arquitectura', 'Finished and ongoing work of an architecture studio in Argentina.', 'https://gleimbek.github.io/kon/'),
    ('', 'devportal.webp', 'Education', 'DevPortal', 'Bilingual HTML, CSS and JavaScript courses with exams and a PDF certificate.', 'https://gleimbek.github.io/Devportal/'),
  ],
  steps_h='How I work', steps_p='Four steps, and at each one you know what comes next.',
  steps=[
    ('Tell me about your business', 'On WhatsApp, in your own words: what you sell, to whom and what you want to achieve.'),
    ('I send you a proposal', 'An initial design, what is included and the price in writing. Free.'),
    ('I build it, you give feedback', 'You watch the site take shape and ask for changes before it goes live.'),
    ('We launch and I show you how', 'I put it online with your domain and show you how to update it. I stay available for support.'),
  ],
  about_h="Hi, I'm Gustavo Leimbek",
  about_p=['Leimbek Web Studio is me: a web developer in Las Vegas with over 15 years in tech support and over 3 years designing and building websites.',
           'You work with me directly, no middlemen, in English, Spanish or Portuguese. I treat your business the way I would want mine to be treated.'],
  about_alt='Photo of Gustavo Leimbek',
  facts=['A.A.S. in Software & Web Development', 'GPA 3.98, Phi Theta Kappa', 'Programming teaching assistant', 'English, Spanish and Portuguese'],
  faq_h='Frequently asked questions',
  faq=[
    ('How much does a website cost?', 'It depends on what you need: a simple business page does not cost the same as a store. You get the price in writing before I start, free and with no commitment.'),
    ('How long does it take?', 'The delivery date comes with the proposal. A business page is usually ready well before a booking system or a store.'),
    ('I know nothing about tech. Is that a problem?', 'Not at all. Tell me about your business the way you would tell a customer, and I take care of the technical side. At the end I show you how to make simple changes.'),
    ('Do you work with businesses outside Las Vegas?', 'Yes. Everything happens online, and I work with businesses in the United States and Latin America.'),
    ('Can I start small?', 'Yes. Many businesses start with one page and the WhatsApp button, and add booking or a store later.'),
  ],
  share_h='Know someone who needs a website?',
  share_p='Send them this page. You will save them hours of looking for someone to build it.',
  share_labels=dict(whatsapp='WhatsApp', facebook='Facebook', linkedin='LinkedIn', x='X', copy='Copy link', native='Share'),
  close_h='Tell me about your business. I will reply with a proposal.',
  close_p='One message is enough to start. The proposal and the quote cost nothing.',
  close_cta='Message me on WhatsApp', close_cta2='See my LinkedIn',
  foot_tag='Websites, booking systems and digital tools for businesses and schools.',
  foot_h1='Products', foot_h2='Contact', foot_city='Las Vegas, Nevada',
  rights='All rights reserved.',
  wa_float='Message on WhatsApp',
),
'es': dict(
  lang='es', path='/es/', other='/', other_label='EN', other_name='English',
  title='Leimbek Web Studio | Sitios web que traen clientes',
  desc='Sitios web, sistemas de citas y tiendas en línea para negocios y escuelas, en español e inglés. Propuesta y presupuesto sin costo, por WhatsApp.',
  og_alt='Logo de Leimbek Web Studio: un fénix dorado sobre azul marino',
  og_line='Sitios web que traen clientes',
  skip='Saltar al contenido',
  nav=[('#servicios', 'Servicios'), ('#productos', 'Productos'), ('#proyectos', 'Proyectos'), ('#como-trabajo', 'Cómo trabajo'), ('#preguntas', 'Preguntas')],
  menu='Abrir menú', top_cta='Cotiza por WhatsApp',
  wa_quote='Hola Gustavo, vi leimbekwebstudio.com y quiero una propuesta para mi negocio.',
  h1='Un sitio web que tus clientes entienden en <span class="hl">5 segundos</span>, y luego te escriben.',
  lede='Diseño y programo sitios, sistemas de citas y tiendas en línea para negocios y escuelas, en español, en inglés o en los dos. Tú me cuentas qué vendes; yo me encargo de que se vea bien, se encuentre y venda.',
  cta1='Pide tu propuesta gratis', cta2='Ver proyectos',
  promise='Sin compromiso: primero ves la propuesta y el precio por escrito, y después decides.',
  studio_file='panaderia-dona-rosa.html', studio_cap='Así se arma un sitio: el código a la izquierda y lo que ve tu cliente a la derecha.',
  sv_tag='Pan dulce desde 1998', sv_h='Panadería Doña Rosa', sv_p='Conchas, orejas y rosca recién salidas del horno, en Las Vegas.',
  sv_menu=[('Concha', '$1.50'), ('Oreja', '$1.75'), ('Rosca de reyes', '$24')], sv_btn='Pedir por WhatsApp',
  gains_h='Lo que cambia con un buen sitio',
  gains_p='Un sitio no es un adorno. Es el empleado que atiende a las 3 de la mañana, en dos idiomas, sin tomarse vacaciones.',
  gains=[
    ('search', 'Te encuentran cuando buscan lo que vendes', 'Google y Maps muestran tu negocio a quien está buscando justo eso, cerca de ti.'),
    ('chat', 'Te escriben con un toque', 'Cada página lleva un botón a tu WhatsApp con el mensaje ya escrito. Menos dudas, más pedidos.'),
    ('phone', 'Se ve bien en el celular', 'Casi todos tus clientes te van a ver desde el teléfono. Diseño primero para ellos.'),
    ('globe', 'Hablas el idioma de cada cliente', 'Español e inglés en el mismo sitio, para no dejar ir a la mitad de tus clientes.'),
  ],
  svc_h='Servicios', svc_p='Elige por dónde empezar. Si no sabes qué necesitas, cuéntame tu negocio y te lo digo.',
  svcs=[
    ('main', 'Sitio web para tu negocio', 'Para que te encuentren, sepan qué ofreces y te escriban.',
     ['Diseño a la medida de tu marca', 'Adaptado a celulares', 'En español, inglés o los dos', 'Botón de WhatsApp y formulario de cotización', 'Listo para aparecer en Google'],
     'Quiero mi sitio', 'Hola Gustavo, quiero un sitio web para mi negocio.'),
    ('main alt', 'Sistema de citas', 'Tus clientes reservan desde el celular y tú administras todo desde un panel.',
     ['Calendario de servicios y horarios', 'Panel para aceptar o mover citas', 'Se instala como app en el teléfono', 'Como el que hice para JC Events'],
     'Quiero agendar citas en línea', 'Hola Gustavo, me interesa un sistema de citas para mi negocio.'),
    ('', 'Tienda en línea', 'Vende productos o descargas y cobra con tarjeta.',
     ['Pagos seguros con Stripe', 'Entrega automática de archivos', 'Panel con tus ventas'],
     'Quiero vender en línea', 'Hola Gustavo, quiero vender en línea.'),
    ('', 'Herramientas para educación', 'Para docentes, tutores e instituciones.',
     ['Cursos web con módulos y ejercicios', 'Exámenes con certificado en PDF', 'Material interactivo para clases'],
     'Hablemos de tu escuela', 'Hola Gustavo, me interesa una herramienta para mis clases.'),
    ('', 'Soporte y mantenimiento', 'Tu sitio al día, rápido y seguro, sin que tengas que pensar en eso.',
     ['Cambios de textos, fotos y precios', 'Copias de seguridad', 'Más de 15 años de soporte técnico'],
     'Necesito soporte', 'Hola Gustavo, necesito soporte para mi sitio web.'),
  ],
  prod_h='Productos', prod_p='Además de los proyectos a la medida, Leimbek Web Studio hace sus propias herramientas.',
  prods=[
    ('MP', '#2a4068', 'Multipad', 'live', 'Disponible',
     'Editor de código gratis para computadora, tablet y celular, con varias ventanas a la vez. Incluye un modo aula para que maestros de HTML, CSS y JavaScript creen ejercicios con pruebas automáticas.',
     'Gratis', 'En español, inglés, portugués y francés', 'Descargar gratis', MULTIPAD, False),
    ('PE', '#a8172f', 'Passport to English', 'soon', 'Muy pronto',
     'Curso de inglés para la vida diaria y el trabajo en Estados Unidos: 50 unidades en 5 niveles, del básico al avanzado.',
     'Desde $10.99 al mes', 'Con 7 días de prueba gratis', 'Avísame cuando abra', wa('Hola Gustavo, avísame cuando abra Passport to English.'), True),
    ('LS', '#f07a24', 'Tienda Leimbek', 'soon', 'Muy pronto',
     'Productos digitales listos para descargar: recursos para tu negocio y para tus clases.',
     'Pago único', 'Descarga inmediata', 'Avísame cuando abra', wa('Hola Gustavo, avísame cuando abra la tienda.'), True),
  ],
  work_h='Proyectos', work_p='Trabajo real para negocios y escuelas. Toca cualquiera para verlo funcionando.',
  cases=[
    ('big', 'jc-citas.webp', 'Proyecto real', 'JC Events: sistema de citas', 'Los clientes de esta empresa de eventos en San José, California, reservan desde el celular y la dueña administra citas, servicios y fotos desde un panel.', 'https://jc-events-appointment.onrender.com/'),
    ('big', 'jc-sitio.webp', 'Propuesta de sitio', 'JC Events: sitio web', 'Sitio bilingüe con servicios, galería por tipo de evento, cotización y WhatsApp directo.', 'https://gleimbek.github.io/JC_Events/'),
    ('', 'guille-autos.webp', 'Propuesta de sitio', 'Guille Autos', 'Catálogo de autos con fotos reales y un formulario que arma el mensaje y lo manda por WhatsApp.', 'https://gleimbek.github.io/guilleautos/'),
    ('', 'kon.webp', 'Propuesta de sitio', 'Kön Arquitectura', 'Obras terminadas y en construcción de un estudio de arquitectura en Argentina.', 'https://gleimbek.github.io/kon/'),
    ('', 'devportal.webp', 'Educación', 'DevPortal', 'Cursos bilingües de HTML, CSS y JavaScript con exámenes y certificado en PDF.', 'https://gleimbek.github.io/Devportal/'),
  ],
  steps_h='Cómo trabajo', steps_p='Cuatro pasos, y en cada uno sabes qué sigue.',
  steps=[
    ('Me cuentas tu negocio', 'Por WhatsApp, en tus palabras: qué vendes, a quién y qué te gustaría lograr.'),
    ('Te mando la propuesta', 'Un diseño inicial, lo que incluye y el precio por escrito. Sin costo.'),
    ('Construyo y tú opinas', 'Ves el sitio avanzar y pides cambios antes de publicarlo.'),
    ('Publicamos y te enseño', 'Lo pongo en línea con tu dominio y te muestro cómo actualizarlo. Sigo disponible para soporte.'),
  ],
  about_h='Hola, soy Gustavo Leimbek',
  about_p=['Detrás de Leimbek Web Studio estoy yo: desarrollador web en Las Vegas, con más de 15 años dando soporte técnico y más de 3 diseñando y programando sitios.',
           'Trabajo directo contigo, sin intermediarios, en español, inglés o portugués. Te atiendo como me gustaría que atendieran a mi propio negocio.'],
  about_alt='Foto de Gustavo Leimbek',
  facts=['A.A.S. en Software & Web Development', 'GPA 3.98, Phi Theta Kappa', 'Asistente de profesor de programación', 'Español, inglés y portugués'],
  faq_h='Preguntas frecuentes',
  faq=[
    ('¿Cuánto cuesta un sitio?', 'Depende de lo que necesites: no cuesta lo mismo una página de presentación que una tienda. Te doy el precio por escrito antes de empezar, sin costo y sin compromiso.'),
    ('¿Cuánto tarda?', 'Junto con la propuesta te doy la fecha de entrega. Un sitio de presentación suele estar listo mucho antes que un sistema de citas o una tienda.'),
    ('No sé nada de tecnología. ¿Hay problema?', 'Ninguno. Me cuentas tu negocio como se lo contarías a un cliente y yo me encargo de lo técnico. Al final te enseño lo que necesitas para hacer cambios simples.'),
    ('¿Trabajas con negocios fuera de Las Vegas?', 'Sí. Todo se hace en línea, y trabajo con negocios en Estados Unidos y en Latinoamérica.'),
    ('¿Puedo empezar con algo pequeño?', 'Sí. Muchos negocios empiezan con una página y el botón de WhatsApp, y después agregan citas o una tienda.'),
  ],
  share_h='¿Conoces a alguien que necesita un sitio web?',
  share_p='Compártele esta página. Le ahorras horas buscando a quién pedírselo.',
  share_labels=dict(whatsapp='WhatsApp', facebook='Facebook', linkedin='LinkedIn', x='X', copy='Copiar enlace', native='Compartir'),
  close_h='Cuéntame de tu negocio. Te respondo con una propuesta.',
  close_p='Un mensaje basta para empezar. La propuesta y el presupuesto no cuestan nada.',
  close_cta='Escribir por WhatsApp', close_cta2='Ver mi LinkedIn',
  foot_tag='Sitios web, sistemas de citas y herramientas digitales para negocios y escuelas.',
  foot_h1='Productos', foot_h2='Contacto', foot_city='Las Vegas, Nevada',
  rights='Todos los derechos reservados.',
  wa_float='Escribir por WhatsApp',
),
}

e = html.escape

def studio_parts(t):
    menu = '\n'.join(f'  <li>{n} <b>{p}</b></li>' for n, p in t['sv_menu'])
    return [
        f'<p class="tag">{t["sv_tag"]}</p>',
        f'<h1>{t["sv_h"]}</h1>',
        f'<p>{t["sv_p"]}</p>',
        f'<ul class="menu">\n{menu}\n</ul>',
        f'<a href="https://wa.me/...">{t["sv_btn"]}</a>',
    ]

def page(t):
    p = t['path']
    pre = '' if p == '/' else '../'
    url = SITE + p
    og = f'{SITE}/img/og-{t["lang"]}.png'
    quote = wa(t['wa_quote'])
    nav = ''.join(f'<a href="{h}">{e(l)}</a>' for h, l in t['nav'])
    ids = [h[1:] for h, _ in t['nav']]
    gains = ''.join(f'<div class="gain"><span class="ic">{ICON[i]}</span><div><h3>{e(h)}</h3><p>{e(d)}</p></div></div>' for i, h, d in t['gains'])
    svcs = ''
    for cls, h, d, items, cta, msg in t['svcs']:
        main = 'main' in cls
        btn = 'btn btn-gold btn-sm' if main else 'btn btn-ghost btn-sm'
        svcs += (f'<article class="svc {cls}"><h3>{e(h)}</h3><p>{e(d)}</p><ul>'
                 + ''.join(f'<li>{e(x)}</li>' for x in items)
                 + f'</ul><a class="{btn}" href="{e(wa(msg))}" target="_blank" rel="noopener">{ICON["wa"] if main else ""}{e(cta)}</a></article>')
    prods = ''
    for mark, color, name, st, st_label, d, price, price_note, cta, href, ghost in t['prods']:
        prods += (f'<article class="prod"><div class="prod-top"><span class="prod-logo" style="background:{color}" aria-hidden="true">{mark}</span>'
                  f'<div><h3>{e(name)}</h3><span class="status {st}">{e(st_label)}</span></div></div>'
                  f'<div class="prod-body"><p>{e(d)}</p><p class="price">{e(price)}<small>{e(price_note)}</small></p>'
                  f'<a class="btn {"btn-ghost" if ghost else "btn-gold"} btn-sm" href="{e(href)}" target="_blank" rel="noopener">{e(cta)}</a></div></article>')
    cases = ''.join(
        f'<a class="case {cls}" href="{e(href)}" target="_blank" rel="noopener"><img src="{pre}img/{img}" alt="{e(h)}" loading="lazy" width="1200" height="675">'
        f'<div><p class="kind">{e(k)}</p><h3>{e(h)}</h3><p>{e(d)}</p></div></a>'
        for cls, img, k, h, d, href in t['cases'])
    steps = ''.join(f'<li><h3>{e(h)}</h3><p>{e(d)}</p></li>' for h, d in t['steps'])
    facts = ''.join(f'<li>{e(f)}</li>' for f in t['facts'])
    faq = ''.join(f'<details><summary>{e(q)}</summary><p>{e(a)}</p></details>' for q, a in t['faq'])
    sl = t['share_labels']
    share = ''.join(f'<a data-share="{k}" href="#" target="_blank" rel="noopener">{ICON[i]}{sl[k]}</a>' for k, i in [('whatsapp', 'wa'), ('facebook', 'fb'), ('linkedin', 'in'), ('x', 'x')])
    share += f'<button type="button" data-share="copy">{ICON["link"]}{sl["copy"]}</button><button type="button" data-share="native">{ICON["share"]}{sl["native"]}</button>'
    sv_menu = ''.join(f'<div><span>{e(n)}</span><b>{e(p_)}</b></div>' for n, p_ in t['sv_menu'])
    parts = e(json.dumps(studio_parts(t), ensure_ascii=False), quote=True)
    ld = json.dumps({
        '@context': 'https://schema.org', '@type': 'ProfessionalService', 'name': 'Leimbek Web Studio', 'url': SITE,
        'logo': f'{SITE}/img/icon-512.png', 'image': og, 'description': t['desc'],
        'founder': {'@type': 'Person', 'name': 'Gustavo Leimbek'},
        'address': {'@type': 'PostalAddress', 'addressLocality': 'Las Vegas', 'addressRegion': 'NV', 'addressCountry': 'US'},
        'areaServed': ['US', 'Latin America'], 'availableLanguage': ['en', 'es', 'pt'],
        'sameAs': [LINKEDIN, GITHUB],
    }, ensure_ascii=False)
    brand = f'<a class="brand" href="{p}"><img src="{pre}img/fenix.webp" alt="" width="320" height="156"><span><b>LEIMBEK</b><small>WEB STUDIO</small></span></a>'
    return f'''<!doctype html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(t['title'])}</title>
<meta name="description" content="{e(t['desc'])}">
<link rel="canonical" href="{url}">
<link rel="alternate" hreflang="en" href="{SITE}/">
<link rel="alternate" hreflang="es" href="{SITE}/es/">
<link rel="alternate" hreflang="x-default" href="{SITE}/">
<meta name="theme-color" content="#0f1f3d">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Leimbek Web Studio">
<meta property="og:title" content="{e(t['title'])}">
<meta property="og:description" content="{e(t['desc'])}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="{e(t['og_alt'])}">
<meta property="og:locale" content="{'es_US' if t['lang'] == 'es' else 'en_US'}">
<meta name="twitter:card" content="summary_large_image">
<link rel="icon" href="{pre}img/favicon.ico" sizes="any">
<link rel="icon" href="{pre}img/favicon-32.png" type="image/png" sizes="32x32">
<link rel="apple-touch-icon" href="{pre}img/apple-touch-icon.png">
<link rel="preload" href="{pre}fonts/bricolage-grotesque-latin-wght-normal.woff2" as="font" type="font/woff2" crossorigin>
<link rel="stylesheet" href="{pre}css/site.css?v=2">
<script type="application/ld+json">{ld}</script>
</head>
<body>
<a class="skip" href="#main">{e(t['skip'])}</a>
<header class="top"><div class="wrap">
  {brand}
  <nav class="nav" id="nav">{nav}</nav>
  <a class="lang" href="{t['other']}" hreflang="{'en' if t['lang'] == 'es' else 'es'}" title="{t['other_name']}">{t['other_label']}</a>
  <a class="btn btn-gold btn-sm" href="{e(quote)}" target="_blank" rel="noopener">{ICON['wa']}{e(t['top_cta'])}</a>
  <button class="menu-btn" type="button" aria-controls="nav" aria-expanded="false" aria-label="{e(t['menu'])}">{ICON['menu']}</button>
</div></header>

<main id="main">
<section class="hero"><div class="wrap">
  <div>
    <h1>{t['h1']}</h1>
    <p class="lede">{e(t['lede'])}</p>
    <div class="ctas">
      <a class="btn btn-gold" href="{e(quote)}" target="_blank" rel="noopener">{ICON['wa']}{e(t['cta1'])}</a>
      <a class="btn btn-ghost" href="#{ids[2]}">{e(t['cta2'])}</a>
    </div>
    <p class="promise">{ICON['check']}<span>{e(t['promise'])}</span></p>
  </div>
  <figure style="margin:0">
    <div class="studio" aria-hidden="true">
      <div class="studio-bar"><i></i><i></i><i></i><span>{t['studio_file']}</span></div>
      <div class="studio-body">
        <pre class="studio-code" data-parts="{parts}"></pre>
        <div class="studio-view">
          <p class="sv-tag">{e(t['sv_tag'])}</p>
          <p class="sv-h">{e(t['sv_h'])}</p>
          <p class="sv-p">{e(t['sv_p'])}</p>
          <div class="sv-menu">{sv_menu}</div>
          <span class="sv-btn">{ICON['wa']}{e(t['sv_btn'])}</span>
        </div>
      </div>
    </div>
    <figcaption class="studio-cap">{e(t['studio_cap'])}</figcaption>
  </figure>
</div></section>

<section><div class="wrap">
  <div class="sec-head"><h2>{e(t['gains_h'])}</h2><p>{e(t['gains_p'])}</p></div>
  <div class="gains">{gains}</div>
</div></section>

<section class="services" id="{ids[0]}"><div class="wrap">
  <div class="sec-head"><h2>{e(t['svc_h'])}</h2><p>{e(t['svc_p'])}</p></div>
  <div class="svc-grid">{svcs}</div>
</div></section>

<section id="{ids[1]}"><div class="wrap">
  <div class="sec-head"><h2>{e(t['prod_h'])}</h2><p>{e(t['prod_p'])}</p></div>
  <div class="prods">{prods}</div>
</div></section>

<section class="work" id="{ids[2]}"><div class="wrap">
  <div class="sec-head"><h2>{e(t['work_h'])}</h2><p>{e(t['work_p'])}</p></div>
  <div class="work-grid">{cases}</div>
</div></section>

<section id="{ids[3]}"><div class="wrap">
  <div class="sec-head"><h2>{e(t['steps_h'])}</h2><p>{e(t['steps_p'])}</p></div>
  <ol class="steps">{steps}</ol>
</div></section>

<section class="about"><div class="wrap">
  <div class="about-photo"><img src="{pre}img/gustavo.webp" alt="{e(t['about_alt'])}" width="560" height="560" loading="lazy"></div>
  <div><h2>{e(t['about_h'])}</h2>{''.join(f'<p>{e(x)}</p>' for x in t['about_p'])}<ul class="facts">{facts}</ul></div>
</div></section>

<section id="{ids[4]}"><div class="wrap">
  <div class="sec-head"><h2>{e(t['faq_h'])}</h2></div>
  <div class="faq-list">{faq}</div>
</div></section>

<section class="share"><div class="wrap">
  <div><h2>{e(t['share_h'])}</h2><p>{e(t['share_p'])}</p></div>
  <div class="share-btns">{share}</div>
</div></section>

<section class="close"><div class="wrap"><div class="close-card">
  <img src="{pre}img/fenix.webp" alt="" width="320" height="156">
  <h2>{e(t['close_h'])}</h2>
  <p>{e(t['close_p'])}</p>
  <div class="ctas">
    <a class="btn btn-gold" href="{e(quote)}" target="_blank" rel="noopener">{ICON['wa']}{e(t['close_cta'])}</a>
    <a class="btn btn-ghost" href="{LINKEDIN}" target="_blank" rel="noopener">{e(t['close_cta2'])}</a>
  </div>
</div></div></section>
</main>

<footer class="foot"><div class="wrap">
  <div>{brand}<p style="margin-top:14px">{e(t['foot_tag'])}</p></div>
  <div><h3>{e(t['foot_h1'])}</h3><ul><li><a href="{MULTIPAD}" target="_blank" rel="noopener">Multipad</a></li><li><a href="#{ids[1]}">Passport to English</a></li></ul></div>
  <div><h3>{e(t['foot_h2'])}</h3><ul><li><a href="{e(quote)}" target="_blank" rel="noopener">WhatsApp</a></li><li><a href="{LINKEDIN}" target="_blank" rel="noopener">LinkedIn</a></li><li><a href="{GITHUB}" target="_blank" rel="noopener">GitHub</a></li><li>{e(t['foot_city'])}</li></ul></div>
  <p class="legal">© 2026 Leimbek Web Studio. {e(t['rights'])}</p>
</div></footer>

<a class="wa-float" href="{e(quote)}" target="_blank" rel="noopener" aria-label="{e(t['wa_float'])}">{ICON['wa']}</a>
<script src="{pre}js/site.js?v=1" defer></script>
</body>
</html>
'''

def og_image(t):
    # Las imágenes para compartir ya vienen hechas en src/img; solo se vuelven a dibujar si falta alguna
    # (así la publicación automática en GitHub no necesita la fuente del sistema).
    if os.path.exists(os.path.join(SRC, 'img', f'og-{t["lang"]}.png')):
        return
    W, H = 1200, 630
    img = Image.new('RGB', (W, H), (15, 31, 61))
    logo = Image.open(os.path.join(SRC, 'img', 'logo-full.jpg')).convert('RGB')
    lh = 470
    logo = logo.resize((round(logo.width * lh / logo.height), lh), Image.LANCZOS)
    img.paste(logo, ((W - logo.width) // 2, 10))
    d = ImageDraw.Draw(img)
    big = ImageFont.truetype(FONT, 46)
    try: big.set_variation_by_axes([700])
    except Exception: pass
    small = ImageFont.truetype(FONT, 30)
    line = t['og_line']
    d.text(((W - d.textlength(line, font=big)) / 2, 498), line, font=big, fill=(232, 181, 74))
    u = 'leimbekwebstudio.com'
    d.text(((W - d.textlength(u, font=small)) / 2, 562), u, font=small, fill=(174, 184, 208))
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

def main():
    for t in C.values():
        og_image(t)
    shutil.rmtree(DIST, ignore_errors=True)
    shutil.copytree(SRC, DIST, ignore=shutil.ignore_patterns('.*', 'logo-full.jpg'))
    for t in C.values():
        out = os.path.join(DIST, t['path'].strip('/'), 'index.html')
        os.makedirs(os.path.dirname(out), exist_ok=True)
        open(out, 'w').write(page(t))
    open(os.path.join(DIST, 'robots.txt'), 'w').write(f'User-agent: *\nAllow: /\nSitemap: {SITE}/sitemap.xml\n')
    open(os.path.join(DIST, 'sitemap.xml'), 'w').write(
        '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        + ''.join(f'  <url><loc>{SITE}{t["path"]}</loc></url>\n' for t in C.values()) + '</urlset>\n')
    open(os.path.join(DIST, '.htaccess'), 'w').write(HTACCESS)
    print('Sitio generado en', DIST)

if __name__ == '__main__':
    main()
