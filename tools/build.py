#!/usr/bin/env python3
"""Genera las páginas del sitio de la Fundación Atenea con un sistema visual común."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from guias import GUIDES, GUIDE_FILES, EMERGENCIA, UPDATED as GUIDES_UPDATED
from videos import VIDEOS, VIDEO_FILES, BY_SLUG, IG
from articulos import ARTICULOS, a_html
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(__file__), "..")

WA = "51907841529"; WA_TXT = "907 841 529"      # WhatsApp oficial de la fundación
WA_URL = f"https://wa.me/{WA}?text=Hola%2C%20quisiera%20informaci%C3%B3n%20de%20la%20Fundaci%C3%B3n%20Atenea."
MAIL = "contacto@ateneapiuraperu.org"
ADDR = "Jr. Circunvalación N.° 1384 - Piura"
RUC = "20616737172"      # RUC activo (SUNAT)
PARTIDA = "11345692"     # partida registral SUNARP (Piura), inscrita el 21/10/2026
HOURS = "Lunes a viernes, 9:00 a 18:00"
# Cloudflare Turnstile (captcha gratuito). Clave PÚBLICA del sitio: pégala aquí y define también la variable secreta
# TURNSTILE_SECRET en Cloudflare. Vacío = sin captcha (los formularios siguen protegidos por límites de uso).
TURNSTILE_SITEKEY = ""
# Google Analytics 4: pega aquí el ID de medición (G-XXXXXXXXXX). Vacío = sin Analytics.
GA_ID = "G-S1K8KMEJD7"
# Google Search Console: token de verificación por etiqueta HTML (solo el valor de content). Vacío = sin etiqueta.
GSC_TOKEN = ""

NAV = [("nosotros.html","Nosotros"),("programas.html","Programas"),("historias.html","Historias"),
       ("involucrate.html","Involúcrate"),("transparencia.html","Transparencia"),("contacto.html","Contacto")]

def analytics_tags():
    out = ""
    if GSC_TOKEN:
        out += f'\n<meta name="google-site-verification" content="{GSC_TOKEN}">'
    if GA_ID:
        out += f'\n<script async src="https://www.googletagmanager.com/gtag/js?id={GA_ID}"></script>\n<script src="assets/analytics.js" data-ga="{GA_ID}"></script>'
    return out

def head(title, desc, canon=""):
    ld = LD if canon == "" else ""
    return f"""<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="https://ateneapiuraperu.org/assets/og-atenea-v4.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Fundación Atenea">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{title}">
<meta name="twitter:description" content="{desc}">
<meta name="twitter:image" content="https://ateneapiuraperu.org/assets/og-atenea-v4.jpg">{ld}
<meta property="og:locale" content="es_PE">
<meta name="theme-color" content="#3E0D2C">
<link rel="icon" href="assets/logo-atenea-transparente.png">
<link rel="canonical" href="https://ateneapiuraperu.org/{canon}">
<meta property="og:url" content="https://ateneapiuraperu.org/{canon}">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/atenea-v3.css?v=20261228c">{analytics_tags()}
</head>
<body>
<a class="skip" href="#contenido">Saltar al contenido</a>
"""

LD = """
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"NGO","name":"Fundación Atenea","legalName":"Fundación Atenea Piura Perú","alternateName":"Atenea Piura",
"founder":{"@type":"Person","name":"Natalia Judith Olmedo Alvarado","jobTitle":"Presidenta del Consejo de Administración y Gerente General","email":"ceo@ateneapiuraperu.org"},
"url":"https://ateneapiuraperu.org","logo":"https://ateneapiuraperu.org/assets/logo-atenea-transparente.png",
"image":"https://ateneapiuraperu.org/assets/og-atenea-v4.jpg",
"description":"Fundación sin fines de lucro con sede en Piura que acompaña a mujeres, varones, niñas, niños y familias en situación de vulnerabilidad en todo el Perú.",
"email":"contacto@ateneapiuraperu.org","nonprofitStatus":"Nonprofit",
"address":{"@type":"PostalAddress","streetAddress":"Jr. Circunvalación N.° 1384","addressLocality":"Piura","addressRegion":"Piura","addressCountry":"PE"},
"areaServed":{"@type":"Country","name":"Perú"},
"taxID":"20616737172","sameAs":["https://www.linkedin.com/company/ateneapiuraperu","https://www.instagram.com/fundacionateneapiura/","https://www.tiktok.com/@ateneapiuraperu"],
"knowsAbout":["Asesoría legal gratuita","Pensión de alimentos","Afiliación al SIS","Violencia contra la mujer","Violencia familiar","Atención psicológica a varones","Niñez","Salud","Orientación legal","Ayuda humanitaria"]}
</script>"""

def header(cur):
    items = "".join(f'<li><a href="{h}"{" aria-current=\"page\"" if h==cur else ""}>{t}</a></li>' for h,t in NAV)
    return f"""<header class="top">
  <div class="wrap">
    <a class="logo" href="index.html" aria-label="Fundación Atenea, inicio"><img src="assets/logo-atenea-transparente.png" alt="Fundación Atenea" width="146" height="56"></a>
    <nav aria-label="Principal"><ul class="nav">{items}</ul></nav>
    <a class="btn btn-mag" href="involucrate.html#donar">Donar</a>
    <details class="menu"><summary>Menú</summary><ul>{items}<li><a href="involucrate.html#donar">Donar</a></li></ul></details>
  </div>
</header>
<main id="contenido">
"""

FOOT = f"""</main>
<footer class="foot">
  <div class="wrap">
    <p class="big">Desde Piura, <span>juntos</span><br>llegamos más lejos.</p>
    <div class="foot-cols">
      <div><span class="logo-w"><img src="assets/logo-atenea-blanco.png" alt="Fundación Atenea" width="166" height="64"></span></div>
      <div><h4>Fundación</h4><ul><li><a href="nosotros.html">Nosotros</a></li><li><a href="programas.html">Programas</a></li><li><a href="historias.html">Historias</a></li><li><a href="videos.html">Videos</a></li><li><a href="transparencia.html">Transparencia y estatuto</a></li><li><a href="consultorias.html">Consultorías</a></li></ul></div>
      <div><h4>Participa</h4><ul><li><a href="involucrate.html#donar">Donar</a></li><li><a href="involucrate.html#voluntariado">Voluntariado</a></li><li><a href="involucrate.html#alianzas">Alianzas</a></li><li><a href="contacto.html">Contacto</a></li></ul></div>
      <div><h4>Contacto</h4><ul><li><!--email_off--><a href="mailto:{MAIL}">{MAIL}</a><!--/email_off--></li><li><a href="{WA_URL}" rel="noopener" target="_blank">WhatsApp {WA_TXT}</a></li><li>{ADDR}</li><li>{HOURS}</li></ul></div>
    </div>
    <div class="legal">
      <span>© 2026 Fundación Atenea · Piura, Perú · Inscrita en SUNARP (partida 11345692) · RUC 20616737172</span>
      <span><a href="privacidad.html">Privacidad</a> · <a href="terminos.html">Términos</a> · <a href="reclamaciones.html">Libro de Reclamaciones</a></span>
    </div>
  </div>
</footer>
<a class="wa-float" href="{WA_URL}" target="_blank" rel="noopener" aria-label="Escribir por WhatsApp a la Fundación Atenea"><svg viewBox="0 0 32 32" width="28" height="28" aria-hidden="true" focusable="false"><path fill="currentColor" d="M16 3C8.8 3 3 8.7 3 15.8c0 2.5.7 4.8 2 6.8L3 29l6.6-2c1.9 1 4 1.6 6.4 1.6 7.2 0 13-5.8 13-12.9S23.2 3 16 3zm0 23.300c-2.100 0-4.100-.6-5.800-1.700l-.4-.2-3.900 1.200 1.300-3.800-.3-.4a10.200 10.200 0 0 1-1.600-5.500C5.300 10 10.100 5.400 16 5.400s10.700 4.600 10.700 10.300S21.900 26.300 16 26.300zm5.900-7.600c-.3-.2-1.900-.9-2.200-1-.3-.1-.5-.2-.7.200-.2.300-.8 1-1 1.200-.2.200-.4.200-.7.100-.3-.2-1.400-.5-2.600-1.600-1-.9-1.600-1.900-1.800-2.300-.2-.3 0-.5.100-.6l.5-.6c.2-.2.200-.3.300-.5.100-.2.100-.4 0-.6-.1-.2-.7-1.700-1-2.300-.3-.6-.5-.5-.7-.5h-.6c-.2 0-.6.100-.9.400-.3.300-1.200 1.200-1.200 2.800s1.200 3.300 1.400 3.500c.2.200 2.400 3.600 5.700 5 .8.300 1.400.5 1.900.7.8.2 1.500.2 2.100.1.600-.1 1.900-.8 2.200-1.500.3-.8.3-1.400.2-1.500-.1-.2-.3-.3-.6-.4z"/></svg><span>WhatsApp</span></a>
<script src="assets/atenea-v2.js?v=20261228c"></script>
</body>
</html>
"""

def crumb(*parts):
    out = ['<a href="index.html">Inicio</a>']
    for p in parts:
        out.append(f'<a href="{p[0]}">{p[1]}</a>' if isinstance(p, tuple) else p)
    return '<nav class="crumb" aria-label="Ruta de navegación">' + '<span aria-hidden="true">/</span>'.join(out) + '</nav>'

def phero(crumbs, h1, lead, side="", img=None, cap=None, alt=None, cls="", srcset=None):
    media = (f'<figure class="pimg {cls}"><img src="assets/img/{img}" {f'srcset="{srcset}" sizes="(max-width:900px) 100vw, 1200px" ' if srcset else ''}alt="{alt or cap or 'Jornada comunitaria de la Fundación Atenea en Piura'}" width="1600" height="900" fetchpriority="high">{'<p class="pimg-quote">Una mano sola ayuda.<br><span>Muchas, transforman.</span></p>' if 'mosaico' in cls else ''}<figcaption>{cap or "Jornada comunitaria de la Fundación Atenea en Piura."}</figcaption></figure>'
             if img else '<div class="pband" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i></div>')
    return f"""<section class="phero"><div class="wrap">
  {crumb(*crumbs)}
  <h1>{h1}</h1>
  <div class="meta"><p class="lead">{lead}</p><div class="side">{side}</div></div>
  {media}
</div></section>
"""

def shead(num, eyebrow, h2, p="", cls="h2"):
    return f'<div class="shead"><div><p class="eyebrow"><b>{num}</b> {eyebrow}</p><h2 class="{cls}">{h2}</h2></div>{f"<p class=\"lead\">{p}</p>" if p else ""}</div>'

def cta(h="Hoy alguien necesita que <span class=\"ital\">no lo dejemos solo.</span>"):
    return f"""<section class="cta"><div class="wrap">
  <h2>{h}</h2>
  <div class="btns"><a class="btn btn-main" href="involucrate.html#donar">Donar ahora →</a><a class="btn btn-line" href="contacto.html">Contáctanos</a></div>
</div></section>
"""

def faq(items):
    return '<div class="faq">' + "".join(f"<details><summary>{q}</summary><p>{a}</p></details>" for q,a in items) + '</div>'

FAQ = [
 ("¿La ayuda de la fundación tiene algún costo?","No. Toda la orientación y el apoyo que brindamos son gratuitos y confidenciales. Nunca te pediremos dinero a cambio de ayuda."),
 ("¿Cómo sé que mi donación llega a quien la necesita?","Publicaremos estados financieros y una memoria anual con resultados, personas atendidas y uso de los fondos. Solo recibiremos donaciones por los canales oficiales publicados en esta web, que aún no están habilitados."),
 ("¿La fundación está formalmente constituida?","Sí. La Fundación Atenea Piura Perú está inscrita en SUNARP (partida N.º 11345692, Piura, inscrita el 21 de octubre de 2026) y tiene RUC 20616737172. Está en trámite su inscripción ante el Consejo de Supervigilancia de Fundaciones; publicaremos cada documento en la sección de Transparencia."),
 ("¿Quién puede pedir ayuda?","Mujeres y varones en situación de violencia o abandono, niñas y niños en riesgo, personas enfermas sin recursos y familias en situación de vulnerabilidad, desde Piura y a distancia en todo el Perú. Escríbenos y evaluamos tu caso sin compromiso."),
 ("¿Cómo puedo ser voluntaria, voluntario o aliado?","Para ser voluntaria o voluntario, llena el formulario de la página de voluntariado; para alianzas, escríbenos desde contacto contándonos tu organización. Buscamos profesionales de salud, derecho, psicología, educación y comunicación, además de empresas e instituciones."),
]

STEPS = """<div class="steps">
  <div class="step"><b>01</b><h3>Nos cuentas tu caso</h3><p>Por el formulario, por correo o a distancia. Te escuchamos sin juicios y con total reserva.</p></div>
  <div class="step"><b>02</b><h3>Evaluamos tu situación</h3><p>Una profesional revisa contigo qué necesitas: salud, orientación, ayuda material o acompañamiento.</p></div>
  <div class="step"><b>03</b><h3>Te acompañamos</h3><p>Activamos el apoyo, te conectamos con los servicios que correspondan y hacemos seguimiento.</p></div>
</div>"""

PROGRAMS = [
 ("programa-mujeres.html","Mujeres que avanzan","mujeres-v2.jpg","Acompañamiento a mujeres en situación de violencia, abandono o jefatura de hogar, hasta su autonomía económica.","var(--magenta)"),
 ("programa-varones.html","Varones y familias","orientacion-v2.jpg","Orientación psicológica, legal y social para varones que sufren maltrato, y apoyo a las familias para convivir sin violencia.","var(--coral)"),
 ("programa-ninez.html","Niñez protegida","ninez-v2.jpg","Nutrición, refuerzo escolar y espacios de cuidado para niñas y niños mientras sus familias se recuperan.","var(--amber)"),
 ("programa-salud.html","Salud y acompañamiento","salud-v2.jpg","Medicamentos, exámenes, traslados y compañía para personas enfermas sin recursos.","var(--sky)"),
 ("programa-orientacion.html","Orientación gratuita","orientacion-v2.jpg","Asesoría legal, psicológica y social, presencial o a distancia, con profesionales habilitados.","var(--coral)"),
 ("programa-ayuda.html","Ayuda humanitaria","ayuda-v2.jpg","Kits, salud y reconstrucción para familias afectadas por lluvias y emergencias en la región.","var(--violet)"),
]

def prog_cards():
    return '<div class="pgrid">' + "".join(
        f'<a class="pcard" href="{h}"><img src="assets/img/{im}" alt="" width="1400" height="933"><span class="pn"><span>0{i+1}</span><span>Ver programa →</span></span><h3>{t}</h3><p>{d}</p></a>'
        for i,(h,t,im,d,c) in enumerate(PROGRAMS)) + '</div>'

def prog_rows(exclude=None):
    out = []
    i = 0
    for h,t,im,d,c in PROGRAMS:
        if h == exclude: continue
        i += 1
        out.append(f'<a class="row" href="{h}"><span class="n">0{i}</span><h3>{t}</h3><p class="body">{d}</p><span class="go">Ver programa →</span></a>')
    return '<div class="rows">' + "".join(out) + '</div>'

PAGES = {}

def related_guides(file):
    gs = [g for g in GUIDES if file in g["related"]]
    if not gs: return ""
    rows = "".join(f'<a class="row" href="{g["file"]}"><span class="n">{g["tag"]}</span><h3>{g["short"]}</h3><span class="go">Leer guía →</span></a>' for g in gs)
    return f"""<section class="sec bg-white"><div class="wrap">
  {shead("·","Guías prácticas",'Información <span class="ital">que te sirve.</span>')}
  <div class="rows">{rows}</div>
</div></section>
"""

# ---------------- INICIO ----------------
PAGES["index.html"] = ("Fundación Atenea · Piura, Perú", "Fundación sin fines de lucro con sede en Piura que acompaña a mujeres, varones, niñas, niños y familias en situación de vulnerabilidad en todo el Perú.", "index.html", f"""
<section class="fb">
  <img src="assets/img/portada-v5.jpg" alt="Equipo de voluntariado y profesionales de la Fundación Atenea saludando junto a los banners de la fundación durante una jornada comunitaria en Piura" width="2200" height="955" fetchpriority="high">
  <span class="tag-i">Fundación sin fines de lucro · Sede en Piura · Todo el Perú</span>
  <div class="wrap">
    <h1>Juntos por un <span class="ital">mejor mañana.</span></h1>
    <div class="fb-meta">
      <p>Acompañamos a mujeres, varones, niñas, niños y familias que enfrentan violencia, enfermedad o pobreza, con orientación gratuita y confidencial, apoyo concreto y seguimiento. Nadie debería cargar solo lo que puede cargarse entre todos.</p>
      <div class="btns"><a class="btn btn-main" href="contacto.html">Necesito ayuda →</a><a class="btn btn-line" href="involucrate.html">Quiero ayudar</a></div>
    </div>
  </div>
</section>

<section class="sec tight bg-white"><div class="wrap">
  <div class="trust">
    <div><i></i><b>Atención gratuita</b><span>Ninguna persona paga por la ayuda que recibe.</span></div>
    <div><i></i><b>Confidencial</b><span>Datos protegidos por la Ley N.º 29733.</span></div>
    <div><i></i><b>Mujeres y varones</b><span>Atendemos a toda persona en situación de vulnerabilidad.</span></div>
    <div><i></i><b>Todo el Perú</b><span>Sede en Piura y orientación a distancia en todo el país.</span></div>
  </div>
</div></section>

<section class="sec"><div class="wrap g12">
  <p class="eyebrow" style="grid-column:1/4"><b>01</b> Dónde estamos hoy</p>
  <div style="grid-column:4/13">
    <p class="statement">Atenea está en sus primeros pasos. <em>Ya salimos a terreno y puedes ver cada jornada en <a href="videos.html">nuestros videos</a>.</em> No inventamos cifras: cada logro se publica aquí, con fecha y con evidencia.</p>
    <div class="road" style="margin-top:72px">
      <div class="st on"><i></i><span class="pill">En curso</span><h3>Constitución e inscripción</h3><p>Escritura pública e inscripción en SUNARP (21/10/2026) concluidas; en trámite la inscripción ante el Consejo de Supervigilancia de Fundaciones.</p></div>
      <div class="st on"><i></i><span class="pill">En curso</span><h3>Consejo, equipo y aliados</h3><p>Consejo de Administración designado en la escritura de constitución; en curso, los convenios con universidades y colegios profesionales.</p></div>
      <div class="st on"><i></i><span class="pill">En curso</span><h3>Primeras campañas</h3><p>Orientación gratuita, salud y ayuda humanitaria, con voluntariado capacitado.</p></div>
      <div class="st"><i></i><span class="pill">Próximamente</span><h3>Primer informe público</h3><p>Resultados, personas atendidas y estados financieros, publicados en esta web.</p></div>
    </div>
  </div>
</div></section>

<section class="sec bg-white"><div class="wrap g12">
  <p class="eyebrow" style="grid-column:1/4"><b>02</b> Por qué existimos</p>
  <div style="grid-column:4/13">
    <p class="statement">En Piura, más de una de cada cuatro personas vive en pobreza. Detrás de esa cifra hay <em>mujeres que sostienen hogares solas</em>, varones que sufren maltrato en silencio, niñas y niños con anemia y familias que enfrentan una enfermedad sin red. Atenea nace en Piura para ser esa red y quiere serlo en todo el Perú.</p>
    <div class="facts f3" style="margin-top:72px">
      <div><strong>28,1 %</strong><span>de la población de Piura en pobreza monetaria; el promedio nacional es 25,7 %.</span><small>INEI, 2025</small></div>
      <div><strong>4 578</strong><span>casos de violencia atendidos por los CEM de Piura entre enero y julio de 2026.</span><small>MIMP, Programa Warmi Ñan</small></div>
      <div><strong>43,7 %</strong><span>de niñas y niños de 6 a 35 meses en Piura tiene anemia.</span><small>INEI, ENDES 2025</small></div>
    </div>
  </div>
</div></section>

<section class="sec"><div class="wrap">
  {shead("03","Programas",'Seis frentes, <span class="ital mag">una misma familia.</span>',"Cada caso entra por una puerta, pero se atiende completo: una persona que llega por violencia suele necesitar también salud, escuela para sus hijos y un ingreso propio.")}
  {prog_cards()}
</div></section>

<section class="band">
  <img src="assets/img/costa-v2.jpg" alt="Jornada comunitaria de la Fundación Atenea en un arenal de Piura, con carpas, módulos de atención y vecinos" width="2000" height="1333">
  <div class="wrap">
    <p class="eyebrow" style="color:rgba(255,255,255,.75)"><b style="color:#F6E08A">Piura</b> Costa norte del Perú</p>
    <h2 class="h2" style="margin-top:20px">Del desierto al mar, <span class="ital">nadie se queda atrás.</span></h2>
    <p>Nacemos en Piura y trabajaremos con campañas en sus ocho provincias y orientación a distancia para personas de todo el Perú.</p>
  </div>
</section>

<section class="sec bg-white"><div class="wrap">
  {shead("04","Cómo ayudar",'Hay muchas formas <span class="ital">de sumar.</span>',"Estamos construyendo la red desde el inicio. Tu aporte puede ser tiempo, conocimiento o recursos.")}
  <div class="cols">
    <div class="col"><span class="k">Dona</span><h3>Tu aporte, en ayuda concreta</h3><p>Los canales oficiales de donación se habilitarán al concluir la inscripción. Te avisaremos aquí y por correo.</p><p><a class="tlink" href="involucrate.html#donar">Ver cómo donar →</a></p></div>
    <div class="col"><span class="k">Voluntariado</span><h3>Tu tiempo y tu profesión</h3><p>Salud, derecho, psicología, trabajo social, educación y comunicación: sumamos profesionales y estudiantes.</p><p><a class="tlink" href="involucrate.html#voluntariado">Quiero ser voluntaria/o →</a></p></div>
    <div class="col"><span class="k">Alianzas</span><h3>Empresas e instituciones</h3><p>Programas de responsabilidad social, convenios y consultorías: lo recaudado va íntegro a los programas.</p><p><a class="tlink" href="involucrate.html#alianzas">Ser aliado →</a></p></div>
  </div>
</div></section>

<section class="sec bg-sand"><div class="wrap split">
  <div class="l">
    <p class="eyebrow"><b>05</b> Estatuto y transparencia</p>
    <h2 class="h2" style="margin-top:28px">Las reglas <span class="ital">que nos damos.</span></h2>
  </div>
  <div class="r">
    <p class="lead" style="color:var(--ink)">La Fundación Atenea es una persona jurídica sin fines de lucro, con domicilio en Piura, regida por el Código Civil y supervisada por el Consejo de Supervigilancia de Fundaciones. Su patrimonio se destina solo a sus fines y no se reparte entre quienes la dirigen.</p>
    <div class="btns" style="margin-top:36px"><a class="btn btn-main" href="transparencia.html#estatuto">Leer el estatuto</a><a class="btn btn-line" href="transparencia.html">Transparencia</a></div>
  </div>
</div></section>

<section class="sec bg-white"><div class="wrap split">
  <div class="l">
    <p class="eyebrow"><b>06</b> Contacto</p>
    <h2 class="h2" style="margin-top:28px">Escríbenos. <span class="ital mag">Respondemos.</span></h2>
    <dl class="kv" style="margin-top:48px">
      <div><dt>Correo</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
      <div><dt>Sede</dt><dd>{ADDR} · Perú</dd></div>
      <div><dt>Atención</dt><dd>{HOURS}</dd></div>
    </dl>
  </div>
  <div class="r">{{FORM}}</div>
</div></section>
""")

CONTACT_FORM = """<form class="form" name="contacto" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-mail="Consulta desde la web" novalidate>
  <input type="hidden" name="form-name" value="contacto"><p hidden><label>No llenar: <input name="bot-field"></label></p>
  <div class="f full"><span class="flabel" id="motivo-l">Motivo</span>
    <div class="chips" role="radiogroup" aria-labelledby="motivo-l">
      <input type="radio" name="motivo" id="m1" value="Necesito ayuda" checked><label for="m1">Necesito ayuda</label>
      <input type="radio" name="motivo" id="m2" value="Quiero donar"><label for="m2">Donar</label>
      <input type="radio" name="motivo" id="m3" value="Voluntariado"><label for="m3">Voluntariado</label>
      <input type="radio" name="motivo" id="m4" value="Alianza o consultoría"><label for="m4">Alianza o consultoría</label>
      <input type="radio" name="motivo" id="m5" value="Prensa"><label for="m5">Prensa</label>
    </div>
  </div>
  <div class="f"><label for="nombre">Nombre</label><input id="nombre" name="nombre" autocomplete="name" required></div>
  <div class="f"><label for="contacto">Teléfono o correo</label><input id="contacto" name="contacto" autocomplete="email" required></div>
  <div class="f full"><label for="mensaje">Mensaje</label><textarea id="mensaje" name="mensaje" required></textarea></div>
  <label class="consent"><input type="checkbox" name="autorizo" value="si" required> Autorizo el tratamiento de mis datos conforme a la Ley N.º 29733, solo para atender mi consulta.</label>
  <div class="send"><button class="btn btn-main" type="submit">Enviar mensaje →</button><small role="status">Respondemos en 48 horas hábiles.</small></div>
  <p class="callout" style="grid-column:1/-1;margin:0"><strong>¿Estás en peligro ahora?</strong> Llama a la Línea 100 (gratuita, 24 horas) o a la Policía al 105.</p>
</form>"""

# ---------------- NOSOTROS ----------------
PAGES["nosotros.html"] = ("Nosotros · Fundación Atenea", "Quiénes somos: una fundación piurana al lado de quienes atraviesan sus momentos más difíciles.", "nosotros.html",
phero(["Nosotros"], 'Cada persona es una pieza. <span class="ital mag">Juntas, un mosaico.</span>',
 "La Fundación Atenea nace en Piura para estar al lado de quienes atraviesan sus momentos más difíciles: una enfermedad sin recursos, una situación de violencia, el abandono o la pobreza.",
 '<a class="btn btn-main" href="#equipo">Cómo nos organizamos</a><a class="btn btn-line" href="transparencia.html#estatuto">Leer el estatuto</a>', "mujeres-v2.jpg") + f"""
<section class="sec"><div class="wrap g12">
  <p class="eyebrow" style="grid-column:1/4"><b>01</b> Propósito</p>
  <div style="grid-column:4/13">
    <p class="statement">Como el mosaico de nuestro logo, creemos que cada persona que ayudamos, cada voluntaria y cada aliado <em>suman color a una misma causa</em>: que nadie enfrente sola lo que puede enfrentarse acompañada.</p>
    <div class="cols c2" style="margin-top:72px">
      <div class="col"><span class="k">Misión</span><h3>Estar presentes</h3><p>Brindar apoyo, acompañamiento y oportunidades a mujeres, varones, niñas, niños y familias en situación de vulnerabilidad en el Perú.</p></div>
      <div class="col"><span class="k">Visión</span><h3>Ser referente</h3><p>Ser la fundación referente en el Perú en asistencia social cercana, transparente y con impacto medible.</p></div>
    </div>
  </div>
</div></section>

<section class="sec bg-ink"><div class="wrap">
  {shead("02","Valores",'Cinco palabras <span class="ital cor">que se cumplen.</span>')}
  <div class="rows">
    <div class="row"><span class="n">01</span><h3>Empatía</h3><p class="body">Escuchamos antes de proponer. Cada historia es distinta.</p></div>
    <div class="row"><span class="n">02</span><h3>Dignidad</h3><p class="body">Ayudar nunca significa decidir por la otra persona.</p></div>
    <div class="row"><span class="n">03</span><h3>Transparencia</h3><p class="body">Rendimos cuentas de cada sol y de cada acción.</p></div>
    <div class="row"><span class="n">04</span><h3>Compromiso</h3><p class="body">Acompañamos hasta que la familia pueda caminar sola.</p></div>
    <div class="row"><span class="n">05</span><h3>Respeto</h3><p class="body">Tratamos a cada persona con dignidad, sin importar quién sea.</p></div>
  </div>
</div></section>

<section class="sec bg-white" id="equipo"><div class="wrap">
  {shead("03","Cómo nos organizamos",'Un gobierno claro, <span class="ital">áreas con función.</span>',"Estos son los órganos y las áreas previstos en el estatuto y en nuestro organigrama, y las personas que hoy los dirigen.")}
  <div class="cols">
    <div class="col"><span class="k">Gobierno</span><h3>Consejo de Administración</h3><p>Tres miembros (presidencia, secretaría y tesorería), con cargos ad honorem por seis años. Dirige la fundación y aprueba sus estados financieros.</p></div>
    <div class="col"><span class="k">Gestión</span><h3>Gerencia General</h3><p>Representa legalmente a la fundación, ejecuta las decisiones del Consejo y presenta los estados financieros y la memoria anual.</p></div>
    <div class="col"><span class="k">Atención</span><h3>Programas</h3><p>Salud, mujeres, varones y familias, niñez, orientación gratuita y ayuda humanitaria, con profesionales habilitados.</p></div>
    <div class="col"><span class="k">Recursos</span><h3>Administración y finanzas</h3><p>Contabilidad externa, tesorería y registro de cada donación.</p></div>
    <div class="col"><span class="k">Red</span><h3>Alianzas y voluntariado</h3><p>Convenios con universidades y colegios profesionales, y voluntariado capacitado.</p></div>
    <div class="col"><span class="k">Confianza</span><h3>Ética y datos personales</h3><p>Atiende quejas y reclamos y cuida el tratamiento de los datos conforme a la Ley N.º 29733.</p></div>
  </div>
  <h3 id="consejo" style="margin:72px 0 8px">Consejo de Administración y Gerencia General</h3>
  <p class="muted" style="margin:0 0 24px">Periodo 2026-2032, según la escritura de constitución inscrita en SUNARP (partida N.º 11345692).</p>
  <div class="cols">
    <div class="col"><span class="k">Presidenta y Gerente General</span><h3>Natalia Judith Olmedo Alvarado</h3><p>Presidenta del Consejo, fundadora y representante legal de la fundación.<br><!--email_off--><a href="mailto:ceo@ateneapiuraperu.org">ceo@ateneapiuraperu.org</a><!--/email_off--></p></div>
    <div class="col"><span class="k">Secretaria del Consejo</span><h3>Marisol Alvarado Choquehuanca</h3><p>Lleva el libro de actas y la documentación del Consejo.</p></div>
    <div class="col"><span class="k">Tesorero del Consejo</span><h3>Franz Ricardo Fossa Morales</h3><p>Supervisa el manejo de los fondos y su rendición de cuentas.</p></div>
  </div>
</div></section>

<section class="sec bg-sand"><div class="wrap">
  {shead("04","Cómo trabajamos",'Serio, cercano <span class="ital">y medible.</span>')}
  <div class="cols c4">
    <div class="col"><span class="k">Pilar 1</span><h3>Institucionalidad</h3><p>Constitución por escritura pública, inscripción en SUNARP (partida 11345692) y trámite ante el Consejo de Supervigilancia de Fundaciones.</p></div>
    <div class="col"><span class="k">Pilar 2</span><h3>Aliados y voluntariado</h3><p>Universidades, colegios profesionales, empresas e instituciones de Piura y de todo el país.</p></div>
    <div class="col"><span class="k">Pilar 3</span><h3>Campañas en territorio</h3><p>Salud, ayuda humanitaria y orientación gratuita, empezando por las provincias de Piura.</p></div>
    <div class="col"><span class="k">Pilar 4</span><h3>Rendición de cuentas</h3><p>Resultados, personas atendidas y estados financieros que se publicarán en esta web.</p></div>
  </div>
</div></section>

<section class="sec bg-white" id="ods"><div class="wrap">
  {shead("05","Agenda 2030",'Alineados con los <span class="ital">ODS.</span>',"Nuestro trabajo contribuye a cuatro Objetivos de Desarrollo Sostenible de las Naciones Unidas, con la salud como prioridad principal.")}
  <div class="cols c4">
    <div class="col"><span class="k">ODS 3 · Principal</span><h3>Salud y bienestar</h3><p>Apoyo a personas enfermas en situación de vulnerabilidad: medicamentos, exámenes, traslados y acompañamiento. Metas 3.8 y 3.d.</p></div>
    <div class="col"><span class="k">ODS 5</span><h3>Igualdad de género</h3><p>Prevención de la violencia contra la mujer, acompañamiento y talleres para su autonomía y emprendimiento. Metas 5.2 y 5.a.</p></div>
    <div class="col"><span class="k">ODS 1</span><h3>Fin de la pobreza</h3><p>Jornadas de apoyo humanitario con alimentos, ropa e higiene, y apoyo a familias afectadas por emergencias. Metas 1.2 y 1.5.</p></div>
    <div class="col"><span class="k">ODS 10</span><h3>Reducción de las desigualdades</h3><p>Atención a niñas, niños, adultos mayores, personas con discapacidad y zonas rurales, con orientación gratuita. Meta 10.2.</p></div>
  </div>
</div></section>

<section class="sec bg-sand" id="en-terreno"><div class="wrap">
  {shead("06","En terreno",'Así se ve <span class="ital">una jornada.</span>',"Primera campaña médica gratuita de la fundación: domingo 25 de octubre, desde las 9:00 a. m., en la UPIS Villa El Salvador (Castilla, Piura), para acercar salud y prevención a personas vulnerables del sector. Hubo medicina general, psicología, obstetricia, odontología y corte de cabello. Las imágenes de niñas y niños se publican con la autorización de sus madres, padres o tutores; no mostramos a personas recibiendo atención médica. <a href=\"historias.html#primera-actividad\">Ver nuestra primera actividad →</a>")}
  <div class="gal">
    <figure class="wide"><img src="assets/img/jornada/equipo-1.jpg" alt="Equipo de voluntarias, voluntarios y profesionales de la Fundación Atenea junto a los banners de la fundación" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>El equipo de la fundación y su voluntariado.</figcaption></figure>
    <figure><img src="assets/img/jornada/jornada-general.jpg" alt="Vista general de una jornada comunitaria bajo carpas anaranjadas, con módulos de atención" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Una jornada comunitaria: carpas, módulos y vecinos.</figcaption></figure>
    <figure><img src="assets/img/jornada/medicamentos-1.jpg" alt="Voluntarios entregando medicamentos en la mesa de la jornada de salud" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Entrega de medicamentos.</figcaption></figure>
    <figure><img src="assets/img/jornada/medicamentos-2.jpg" alt="Dos voluntarios de la fundación atendiendo la mesa de medicamentos" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Voluntariado en la mesa de salud.</figcaption></figure>
    <figure><img src="assets/img/jornada/profesionales.jpg" alt="Profesionales de salud conversando entre risas durante la jornada" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Profesionales que donan su tiempo.</figcaption></figure>
    <figure><img src="assets/img/jornada/voluntarias.jpg" alt="Dos voluntarias intercambiando información en una de las carpas" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Orientación en cada módulo.</figcaption></figure>
    <figure><img src="assets/img/jornada/equipo-2.jpg" alt="Grupo de voluntariado y equipo de la fundación frente a los banners de Atenea" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Juntos por un mejor mañana.</figcaption></figure>
    <figure><img src="assets/img/jornada/ninos-grupo.jpg" alt="Niñas y niños junto a las animadoras de la jornada, en una foto grupal" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Una tarde de juego y alegría.</figcaption></figure>
    <figure><img src="assets/img/jornada/ninos-regalos.jpg" alt="Niñas y niños corriendo con sus bolsitas de regalo durante la jornada" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Cada niña y niño se lleva una sonrisa.</figcaption></figure>
    <figure><img src="assets/img/jornada/ninos-juegos.jpg" alt="Niñas y niños jugando a jalar la soga con las animadoras" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Juegos y recreación para la niñez.</figcaption></figure>
  </div>
</div></section>
""" + cta())

# ---------------- PROGRAMAS ----------------
PAGES["programas.html"] = ("Programas · Fundación Atenea", "Seis líneas de acción para acompañar a mujeres, varones, niñas, niños, personas enfermas y familias en todo el Perú.", "programas.html",
phero(["Programas"], 'Seis formas de <span class="ital mag">estar presentes.</span>',
 "Mujeres, niñez, salud, orientación y ayuda humanitaria. Toda la atención es gratuita y confidencial.",
 '<a class="btn btn-main" href="contacto.html">Solicitar apoyo →</a><small>En emergencias: Línea 100 · Policía 105</small>') + f"""
<section class="sec bg-white"><div class="wrap">
  {shead("01","Qué hacemos",'Elige <span class="ital mag">por dónde entrar.</span>',"Cada programa tiene su puerta, pero trabajamos el caso completo con la familia.")}
  {prog_cards()}
</div></section>
<section class="sec bg-ink"><div class="wrap">
  {shead("02","¿Necesitas ayuda?",'No tienes que hacerlo solo ni sola. <span class="ital cor">Así te acompañamos.</span>',"Tus datos se protegen conforme a la Ley N.º 29733.")}
  {STEPS}
  <div class="btns" style="margin-top:56px"><a class="btn btn-main" href="contacto.html">Solicitar apoyo</a><a class="btn btn-line" href="mailto:ayuda@ateneapiuraperu.org">Escribir por correo</a></div>
</div></section>
<section class="sec"><div class="wrap">
  {shead("03","Piura en cifras",'La realidad <span class="ital">que queremos cambiar.</span>',"Detrás de cada cifra hay una mujer, un varón, una niña o un paciente que necesita apoyo.")}
  <div class="facts">
    <div><strong>28,1 %</strong><span>de la población de Piura vive en pobreza monetaria.</span><small>INEI, 2025</small></div>
    <div><strong>4 578</strong><span>casos de violencia atendidos por los CEM de Piura, enero–julio 2026.</span><small>MIMP, Warmi Ñan</small></div>
    <div><strong>48,9 %</strong><span>de las mujeres de Piura de 15 a 49 años que han tenido pareja sufrió violencia de ella alguna vez.</span><small>INEI, ENDES 2023</small></div>
    <div><strong>43,7 %</strong><span>de niñas y niños de 6 a 35 meses tiene anemia.</span><small>INEI, ENDES 2025</small></div>
  </div>
</div></section>
<section class="sec bg-white"><div class="wrap">
  {shead("04","Cobertura",'Desde Piura <span class="ital">a todo el país.</span>',"Nacemos en Piura, con campañas previstas en sus ocho provincias y orientación a distancia para todo el Perú.")}
  <div class="cols c4">""" + "".join(f'<div class="col"><span class="k">Provincia</span><h3>{p}</h3></div>' for p in ["Piura","Sullana","Paita","Talara","Sechura","Morropón","Ayabaca","Huancabamba"]) + """</div>
</div></section>
""" + cta())

def program(file, name, lead, img, offers, who, needs, quote, cite, h1, story=None):
    rel = related_guides(file)
    offers_html = "".join(f'<div class="col"><h3>{t}</h3><p>{d}</p></div>' for t,d in offers)
    who_html = "".join(f"<li>{w}</li>" for w in who)
    needs_html = "".join(f"<li>{n}</li>" for n in needs)
    PAGES[file] = (f"{name} · Fundación Atenea", lead, "programas.html",
    phero([("programas.html","Programas"), name], h1, lead,
      f'<a class="btn btn-main" href="contacto.html">Solicitar apoyo →</a><a class="btn btn-line" href="mailto:ayuda@ateneapiuraperu.org">Escribir por correo</a>', img) + f"""
<section class="sec"><div class="wrap">
  {shead("01","Qué ofrecemos",'Así <span class="ital">te apoyamos.</span>')}
  <div class="cols c4">{offers_html}</div>
</div></section>
<section class="sec bg-white"><div class="wrap split">
  <div class="l"><p class="eyebrow"><b>02</b> A quién ayudamos</p><h2 class="h2-s" style="margin:28px 0 40px">¿Este programa <span class="ital">es para ti?</span></h2><ul class="list">{who_html}</ul></div>
  <div class="r"><p class="eyebrow"><b>03</b> Requisitos</p><h2 class="h2-s" style="margin:28px 0 40px">Qué <span class="ital">necesitas.</span></h2><ul class="list amber">{needs_html}</ul>
  <p class="callout">La atención es gratuita y confidencial. Si te falta algún documento, igual te escuchamos.</p></div>
</div></section>
<section class="sec bg-ink"><div class="wrap">
  {shead("04","Cómo acceder",'Tres pasos <span class="ital cor">simples.</span>')}
  {STEPS}
</div></section>
{story or '''<section class="sec bg-white"><div class="wrap">
  <p class="eyebrow"><b>05</b> Nuestro compromiso</p>
  <p class="statement" style="margin-top:40px">Te escuchamos sin juicios y con reserva. <em>Este programa está en etapa de inicio:</em> la atención se activará a medida que concluya la inscripción de la fundación y se complete la red de profesionales.</p>
  <p class="callout" style="margin-top:40px"><strong>¿Es una emergencia?</strong> Llama a la Línea 100 (gratuita, 24 horas) o a la Policía al 105. Si quieres que te avisemos cuando el programa esté activo, escríbenos desde la página de contacto.</p>
</div></section>'''}
{rel}<section class="sec"><div class="wrap">
  {shead("06","Otros programas",'Conoce <span class="ital">también.</span>')}
  {prog_rows(exclude=file)}
</div></section>
""" + cta())

program("programa-mujeres.html","Mujeres que avanzan",
 "Apoyamos a mujeres en situación de violencia, abandono o jefatura de hogar para que recuperen su seguridad y su autonomía económica.",
 "mujeres-v2.jpg",
 [("Acompañamiento en casos de violencia","Orientación, acompañamiento a denuncias y articulación con el CEM y la Policía."),("Apoyo psicológico","Sesiones individuales y grupos de apoyo con psicólogas especializadas."),("Capacitación","Talleres de oficios, habilidades digitales y educación financiera."),("Emprendimiento","Capital semilla, asesoría y ferias para vender sus productos.")],
 ["Mujeres víctimas de violencia física, psicológica, sexual o económica.","Madres jefas de hogar en situación de pobreza.","Mujeres en situación de abandono."],
 ["DNI (si no lo tienes, igual te atendemos).","Contarnos tu situación: la atención es confidencial."],
 "Tras salir de una relación violenta, recibió acompañamiento psicológico y legal. Luego participó en el taller de repostería y hoy vende sus productos en ferias de Piura.",
 "Testimonio anónimo · Mujeres que avanzan", 'Mujeres <span class="ital mag">que avanzan.</span>')

program("programa-varones.html","Varones y familias",
 "Acompañamos a varones que sufren maltrato físico, psicológico o económico, y apoyamos a las familias para convivir sin violencia. Nadie tiene que callar lo que le pasa.",
 "orientacion-v2.jpg",
 [("Apoyo psicológico","Sesiones individuales y grupos de apoyo con psicólogos y psicólogas colegiados."),("Orientación legal","Cómo denunciar, qué medidas de protección existen y a dónde acudir, con derivación a la Policía, el Ministerio Público y los CEM."),("Convivencia sin violencia","Talleres para parejas y familias sobre comunicación, crianza y manejo de conflictos."),("Derivación y seguimiento","Te conectamos con los servicios públicos que corresponden y hacemos seguimiento a tu caso.")],
 ["Varones víctimas de maltrato físico, psicológico o económico.","Padres y esposos que sufren amenazas o violencia en su hogar.","Familias que necesitan ayuda para convivir sin violencia."],
 ["DNI (si no lo tienes, igual te atendemos).","Contarnos tu situación: la atención es confidencial."],
 "", "", 'Varones <span class="ital mag">y familias.</span>',
 story='''<section class="sec bg-white"><div class="wrap">
  <p class="eyebrow"><b>05</b> Cómo cuidamos tu caso</p>
  <p class="statement" style="margin-top:40px">Te escuchamos sin juicios y con reserva. Un profesional colegiado evalúa tu situación primero. <em>No hacemos mediación en casos de violencia:</em> si hay riesgo, te acompañamos a las autoridades.</p>
  <p class="callout" style="margin-top:40px"><strong>¿Estás en peligro ahora?</strong> Llama a la Línea 100 (gratuita, 24 horas, atiende a mujeres y varones) o a la Policía al 105.</p>
</div></section>''')

program("programa-ninez.html","Niñez protegida",
 "Cuidamos que niñas y niños crezcan sanos, aprendan y jueguen en un entorno seguro mientras sus familias se recuperan.",
 "ninez-v2.jpg",
 [("Nutrición","Tamizaje y prevención de anemia, suplementos y orientación alimentaria a las familias."),("Refuerzo escolar","Acompañamiento en tareas, lectura y útiles escolares para que nadie deje la escuela."),("Espacios de cuidado","Ludoteca y cuidado infantil mientras sus madres asisten a talleres o citas."),("Protección","Detección de riesgo y articulación con la DEMUNA y los servicios de protección.")],
 ["Hijas e hijos de mujeres atendidas por la fundación.","Niñas y niños de 0 a 12 años en situación de pobreza o riesgo.","Familias con niñas o niños con anemia o desnutrición."],
 ["DNI o partida de nacimiento de la niña o el niño.","Tarjeta de control de salud, si la tienen.","Acompañamiento de la madre, padre o apoderado."],
 "Su hija tenía anemia moderada. Con las visitas mensuales y la orientación en alimentación, a los seis meses sus valores ya eran normales.",
 "Luz C. · Catacaos", 'Niñez <span class="ital mag">protegida.</span>')

program("programa-salud.html","Salud y acompañamiento",
 "Acompañamos a personas enfermas sin recursos para que nadie deje su tratamiento por falta de dinero o de compañía.",
 "salud-v2.jpg",
 [("Medicamentos y exámenes","Cubrimos total o parcialmente medicamentos, análisis e imágenes no cubiertos por el SIS."),("Traslados","Movilidad a citas, quimioterapias y hemodiálisis en Piura y, cuando se requiere, a Lima."),("Acompañamiento","Voluntariado que acompaña a pacientes y familias en hospitalizaciones y trámites."),("Orientación en salud","Afiliación al SIS, citas y derechos como paciente.")],
 ["Personas con enfermedades crónicas o graves: cáncer, insuficiencia renal, diabetes, VIH, entre otras.","Pacientes en situación de pobreza o sin red de apoyo familiar.","Adultos mayores y personas con discapacidad."],
 ["DNI del paciente.","Informe o receta médica reciente.","Declaración simple de situación económica (te ayudamos a llenarla)."],
 "Rosa fue diagnosticada con cáncer de mama y no podía pagar los exámenes complementarios. La fundación cubrió sus análisis y organizó sus traslados. Hoy continúa su tratamiento acompañada por una voluntaria.",
 "Rosa, 52 años · Castilla", 'Salud que <span class="ital mag">acompaña.</span>')

program("programa-orientacion.html","Orientación gratuita",
 "Asesoría legal, psicológica y social gratuita, presencial o a distancia, a cargo de profesionales habilitados.",
 "orientacion-v2.jpg",
 [("Asesoría legal","Alimentos, tenencia, violencia familiar, herencias y trámites ante el Estado."),("Atención psicológica","Primera escucha, contención emocional y derivación a servicios especializados."),("Orientación social","Acceso a SIS, Pensión 65, Juntos y otros programas sociales."),("Atención a distancia","Consultas por WhatsApp o videollamada para quienes no pueden movilizarse.")],
 ["Cualquier persona en situación de vulnerabilidad de la región Piura.","Prioridad a mujeres, pacientes y adultos mayores."],
 ["Solo necesitas contarnos tu caso.","DNI y documentos relacionados, si los tienes."],
 "No sabía cómo acceder a Pensión 65. Con la orientación de la fundación reunió sus documentos y hoy recibe la pensión.",
 "Don Julio, 71 años · Piura", 'Orientación <span class="ital mag">gratuita.</span>')

program("programa-ayuda.html","Ayuda humanitaria",
 "Llevamos ayuda inmediata a familias afectadas por lluvias, inundaciones y otras emergencias en la región Piura.",
 "ayuda-v2.jpg",
 [("Kits de emergencia","Alimentos, agua, abrigo, higiene y útiles para familias damnificadas."),("Campañas de salud","Atención básica y medicamentos en zonas afectadas."),("Voluntariado en territorio","Brigadas para distribución y apoyo comunitario."),("Reconstrucción","Apoyo para recuperar la vivienda y los medios de vida.")],
 ["Familias damnificadas por emergencias y desastres naturales.","Comunidades rurales con difícil acceso a servicios.","Albergues y comedores populares."],
 ["Registro en el padrón de la zona afectada o constancia de la autoridad local.","DNI del jefe o jefa de familia."],
 "Durante las lluvias intensas, su vivienda se inundó. Recibieron kits de alimentos e higiene y, semanas después, materiales para reparar el techo.",
 "Familia Quispe · Sechura", 'Ayuda <span class="ital mag">humanitaria.</span>')

# ---------------- HISTORIAS ----------------
PAGES["historias.html"] = ("Guías y novedades · Fundación Atenea", "Guías prácticas y novedades de la Fundación Atenea.", "historias.html",
phero(["Guías y novedades"], 'Información <span class="ital mag">que acompaña.</span>',
 "Guías prácticas para quienes enfrentan violencia, enfermedad o pobreza, y las novedades de la fundación a medida que ocurran.",
 '<a class="btn btn-main" href="#guias">Ver guías</a>') + f"""
<section class="sec" id="guias"><div class="wrap">
  {shead("01","Guías",'Información <span class="ital">que acompaña.</span>')}
  <div class="rows">
    <article class="row"><span class="n">Violencia</span><h3>¿Sufres violencia? Estos son tus canales de ayuda gratuitos</h3><div class="body"><p>Nadie tiene que enfrentar la violencia solo ni sola. En el Perú existen servicios gratuitos y confidenciales todos los días, para mujeres y para varones.</p><ul><li style="margin-bottom:10px"><strong>Línea 100:</strong> gratuita, 24 horas, orientación y derivación inmediata.</li><li><strong>Centros Emergencia Mujer:</strong> atención legal, psicológica y social gratuita; atienden también a varones.</li><li><strong>Emergencia:</strong> Policía al 105.</li></ul></div></article>
    <article class="row"><span class="n">Salud</span><h3>Cómo acompañar a un familiar durante un tratamiento</h3><div class="body"><p>Una enfermedad cambia la vida de toda la familia. Estos consejos hacen el camino más llevadero.</p><ul><li>Guarda en una carpeta recetas, resultados y citas.</li><li>Si tienes SIS, consulta qué medicamentos y exámenes están cubiertos.</li><li>Cuida también de ti: comparte las tareas y pide ayuda.</li></ul></div></article>
    <article class="row"><span class="n">Niñez</span><h3>Anemia infantil: señales y cómo prevenirla</h3><div class="body"><p>Casi la mitad de niñas y niños pequeños de Piura tiene anemia. Se puede prevenir.</p><ul><li>Controla la hemoglobina en el centro de salud desde los 6 meses.</li><li>Incluye sangrecita, hígado, bazo o pescado en sus comidas.</li><li>Pide los suplementos gratuitos de hierro en tu establecimiento de salud.</li></ul></div></article>
  </div>
</div></section>

<section class="sec bg-white" id="segunda-actividad"><div class="wrap">
  {shead("02","Novedades",'Nuestra segunda <span class="ital">campaña médica.</span>',"Gran Campaña Médica: atención gratuita para toda la familia, con juegos, animación y bolsitas de regalo para niñas y niños.")}
  <div class="act">
    <dl>
      <div><dt>Cuándo</dt><dd>Domingo 8 de noviembre de 2026, desde las 9:00 a. m.</dd></div>
      <div><dt>Dónde</dt><dd>UPIS Salital de los Pinos, Mz. E 13 y 12, en toda la avenida El Tallán.</dd></div>
      <div><dt>Para quién</dt><dd>Toda la familia, con atención gratuita.</dd></div>
      <div><dt>Qué ofrecimos</dt><dd>Medicina general, odontología, psicología, obstetricia, fisioterapia, farmacia, otras especialidades y corte de cabello, todo gratuito.</dd></div>
      <div><dt>Y además</dt><dd>Animación y juegos para niñas y niños, y bolsitas de regalo.</dd></div>
    </dl>
    <div class="gal">
      <figure class="wide"><img src="assets/img/jornada-8nov/equipo-grupo.jpg" srcset="assets/img/jornada-8nov/equipo-grupo-800.jpg 800w, assets/img/jornada-8nov/equipo-grupo.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Equipo de voluntariado, profesionales y organizadores de la Fundación Atenea posando junto a los banners bajo una carpa anaranjada" width="1600" height="900" loading="lazy" decoding="async"><figcaption>El equipo que hizo posible la jornada.</figcaption></figure>
      <figure><img src="assets/img/jornada-8nov/montaje-carpas.jpg" srcset="assets/img/jornada-8nov/montaje-carpas-800.jpg 800w, assets/img/jornada-8nov/montaje-carpas.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Montaje de las carpas anaranjadas desde la mañana, con la estructura metálica extendida sobre el arenal" width="1600" height="900" loading="lazy" decoding="async"><figcaption>Desde temprano: levantando las carpas.</figcaption></figure>
      <figure><img src="assets/img/jornada-8nov/preparando-regalos.jpg" srcset="assets/img/jornada-8nov/preparando-regalos-800.jpg 800w, assets/img/jornada-8nov/preparando-regalos.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Voluntarias y voluntarios alistando cajas y bolsitas de regalo sobre una mesa bajo la carpa" width="1600" height="900" loading="lazy" decoding="async"><figcaption>Alistando las bolsitas de regalo.</figcaption></figure>
      <figure><img src="assets/img/jornada-8nov/atencion-banner.jpg" srcset="assets/img/jornada-8nov/atencion-banner-800.jpg 800w, assets/img/jornada-8nov/atencion-banner.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Mesas de atención bajo la carpa, con familias sentadas y el banner Juntos por un mejor mañana" width="1600" height="900" loading="lazy" decoding="async"><figcaption>Puntos de atención bajo las carpas.</figcaption></figure>
      <figure><img src="assets/img/jornada-8nov/juegos-animadoras.jpg" srcset="assets/img/jornada-8nov/juegos-animadoras-800.jpg 800w, assets/img/jornada-8nov/juegos-animadoras.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Animadoras vestidas de colores jugando con niñas y niños en el arenal" width="1600" height="900" loading="lazy" decoding="async"><figcaption>Una mañana de juego y animación.</figcaption></figure>
      <figure><img src="assets/img/jornada-8nov/bolsitas-banner.jpg" srcset="assets/img/jornada-8nov/bolsitas-banner-800.jpg 800w, assets/img/jornada-8nov/bolsitas-banner.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Niñas y niños junto a la mesa de bolsitas de regalo y el banner de la fundación" width="1600" height="900" loading="lazy" decoding="async"><figcaption>Cada niña y niño recibió su bolsita.</figcaption></figure>
      <figure><img src="assets/img/jornada-8nov/mesa-entrega.jpg" srcset="assets/img/jornada-8nov/mesa-entrega-800.jpg 800w, assets/img/jornada-8nov/mesa-entrega.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Voluntarias y voluntarios organizando la mesa de la jornada bajo la carpa" width="1600" height="900" loading="lazy" decoding="async"><figcaption>Organizando la mesa de la jornada.</figcaption></figure>
      <figure class="wide"><img src="assets/img/jornada-8nov/animacion-general.jpg" srcset="assets/img/jornada-8nov/animacion-general-800.jpg 800w, assets/img/jornada-8nov/animacion-general.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Animadoras y decenas de niñas y niños bailando y jugando bajo el sol, con las carpas y el banner de la fundación al fondo" width="1600" height="900" loading="lazy" decoding="async"><figcaption>8 de noviembre de 2026: animación y juegos.</figcaption></figure>
      <figure><img src="assets/img/jornada-8nov/descarga-viveres.jpg" srcset="assets/img/jornada-8nov/descarga-viveres-800.jpg 800w, assets/img/jornada-8nov/descarga-viveres.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Voluntarios descargando cajas de una camioneta junto al banner de la Fundación Atenea" width="1600" height="900" loading="lazy" decoding="async"><figcaption>8 de noviembre de 2026: descargando las cajas.</figcaption></figure>
      <figure><img src="assets/img/jornada-8nov/reparto-viveres.jpg" srcset="assets/img/jornada-8nov/reparto-viveres-800.jpg 800w, assets/img/jornada-8nov/reparto-viveres.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Voluntarios entregando una caja con bolsas a familias sentadas en sillas blancas" width="1600" height="900" loading="lazy" decoding="async"><figcaption>8 de noviembre de 2026: entrega a las familias.</figcaption></figure>
      <figure><img src="assets/img/jornada-8nov/entrega-familias.jpg" srcset="assets/img/jornada-8nov/entrega-familias-800.jpg 800w, assets/img/jornada-8nov/entrega-familias.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Voluntario con la camiseta de Atenea sosteniendo una caja verde frente a familias sentadas" width="1600" height="900" loading="lazy" decoding="async"><figcaption>8 de noviembre de 2026: reparto en el sector.</figcaption></figure>
      <figure><img src="assets/img/jornada-8nov/mascotas-bolsitas.jpg" srcset="assets/img/jornada-8nov/mascotas-bolsitas-800.jpg 800w, assets/img/jornada-8nov/mascotas-bolsitas.jpg 1600w" sizes="(max-width:900px) 100vw, 600px" alt="Mascotas, niñas y niños bajo la carpa anaranjada junto a la mesa con bolsitas de regalo" width="1600" height="900" loading="lazy" decoding="async"><figcaption>8 de noviembre de 2026: bolsitas de regalo y mascotas.</figcaption></figure>
    </div>
  </div>
  <p class="muted" style="margin-top:28px;font-size:14px">Las imágenes de niñas y niños se publican con la autorización de sus madres, padres o tutores; no mostramos a personas recibiendo atención médica.</p>
</div></section>

<section class="sec" id="primera-actividad"><div class="wrap">
  {shead("03","Novedades",'Nuestra primera <span class="ital">actividad.</span>',"Campaña médica gratuita en Villa El Salvador, Castilla (Piura): salud y prevención para quienes más lo necesitan.")}
  <div class="act">
    <dl>
      <div><dt>Cuándo</dt><dd>Domingo 25 de octubre de 2026, desde las 9:00 a. m.</dd></div>
      <div><dt>Dónde</dt><dd>Asentamiento humano Villa El Salvador, UPIS Villa El Salvador, Castilla (Piura)</dd></div>
      <div><dt>Para quién</dt><dd>Personas en situación de vulnerabilidad del sector.</dd></div>
      <div><dt>Para qué</dt><dd>Prevenir enfermedades y promover la salud en la comunidad.</dd></div>
      <div><dt>Qué ofrecimos</dt><dd>Medicina general, psicología, obstetricia, odontología y corte de cabello, todo gratuito.</dd></div>
    </dl>
    <div class="gal">
      <figure class="wide"><img src="assets/img/jornada/equipo-1.jpg" alt="Equipo de voluntariado y profesionales de la Fundación Atenea junto a los banners de la fundación" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>El equipo que hizo posible la jornada.</figcaption></figure>
      <figure class="tall"><img src="assets/img/jornada/primera-banner-v2.jpg" alt="Banner de la Fundación Atenea bajo la carpa de atención, con el lema Juntos por un mejor mañana" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Nuestro punto de atención en la UPIS.</figcaption></figure>
      <figure class="tall"><img src="assets/img/jornada/primera-bolsitas-v2.jpg" alt="Voluntarios armando bolsitas con el sello de Atenea antes de la jornada" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Preparando las bolsitas de regalo.</figcaption></figure>
      <figure><img src="assets/img/jornada/jornada-general.jpg" alt="Vista general de la jornada bajo carpas anaranjadas, con módulos de atención" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Carpas, módulos y vecinos.</figcaption></figure>
      <figure><img src="assets/img/jornada/medicamentos-1.jpg" alt="Voluntarios entregando medicamentos en la mesa de la jornada" width="1600" height="1066" loading="lazy" decoding="async"><figcaption>Entrega de medicamentos.</figcaption></figure>
    </div>
  </div>
  <p class="muted" style="margin-top:28px;font-size:14px">Las imágenes de niñas y niños se publican con la autorización de sus madres, padres o tutores; no mostramos a personas recibiendo atención médica. Más actividades se publicarán aquí con fecha y resultados verificables.</p>
</div></section>

{{NEWS}}
""")

NEWS = """<section class="sec bg-ink"><div class="wrap split">
  <div class="l"><p class="eyebrow"><b>·</b> Boletín</p><h2 class="h2-s" style="margin-top:28px">Buenas noticias <span class="ital cor">desde Piura.</span></h2><p class="lead" style="margin-top:24px">Una vez al mes: historias, avances y formas concretas de ayudar. Sin spam.</p></div>
  <div class="r"><form class="form inline-form" name="boletin" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-mail="Suscripción al boletín" novalidate>
    <input type="hidden" name="form-name" value="boletin"><p hidden><label>No llenar: <input name="bot-field"></label></p>
    <div class="f"><label for="bn">Nombre</label><input id="bn" name="nombre" autocomplete="name" required></div>
    <div class="f"><label for="be">Correo</label><input id="be" name="correo" type="email" autocomplete="email" required></div>
    <button class="btn btn-main" type="submit">Suscribirme</button>
    <small role="status" class="muted" style="grid-column:1/-1;font-size:13px"></small>
  </form></div>
</div></section>
"""

# ---------------- GUÍAS ----------------
def guide_page(g):
    secs = "".join(f'<h2>{h}</h2>{body}' for h, body in g["sections"])
    rel = "".join(f'<li><a href="{p[0]}">{p[1]}</a></li>' for p in PROGRAMS if p[0] in g["related"])
    others = "".join(f'<a class="row" href="{o["file"]}"><span class="n">{o["tag"]}</span><h3>{o["short"]}</h3><span class="go">Leer guía →</span></a>' for o in GUIDES if o is not g)
    PAGES[g["file"]] = (g["title"], g["desc"], "historias.html",
    phero([("historias.html","Guías"), g["tag"]], g["h1"], g["lead"],
      '<a class="btn btn-main" href="contacto.html">Pedir orientación gratuita →</a><small>Actualizado: 12 de noviembre de 2026</small>', **({"img": "manos-mosaico.jpg", "cap": "Cada aporte es una faceta del mosaico.", "alt": "Manos de distintas tonalidades unidas en el centro sobre un mosaico de colores", "cls": "pimg-mosaico", "srcset": "assets/img/manos-mosaico-800.jpg 800w, assets/img/manos-mosaico.jpg 1600w"} if g["file"] == "guia-como-donar-en-piura.html" else {})) + f"""
<section class="sec bg-white"><div class="wrap">
  <article class="guide">
    {EMERGENCIA}
    {secs}
    <h2>Preguntas frecuentes</h2>
    {faq(g["faqs"])}
    <p class="muted guide-note">Esta guía es informativa y no reemplaza la asesoría de un profesional. Los servicios públicos pueden cambiar sus horarios o requisitos: confirma antes de ir.</p>
    {f'<h2>Programas relacionados</h2><ul class="list">{rel}</ul>' if rel else ""}
  </article>
</div></section>
<section class="sec"><div class="wrap">
  {shead("·","Más guías",'Sigue <span class="ital">leyendo.</span>')}
  <div class="rows">{others}</div>
</div></section>
""" + cta())

for _g in GUIDES:
    guide_page(_g)

_hub = "".join(f'<a class="row" href="{g["file"]}"><span class="n">{g["tag"]}</span><h3>{g["short"]}</h3><p class="body">{g["desc"]}</p><span class="go">Leer guía →</span></a>' for g in GUIDES)
_t, _d, _c, _b = PAGES["historias.html"]
PAGES["historias.html"] = (_t, _d, _c, _b.replace('<section class="sec" id="guias"><div class="wrap">', f"""<section class="sec bg-white" id="guias-completas"><div class="wrap">
  {shead("·","Guías completas",'Respuestas <span class="ital">paso a paso.</span>',"Guías prácticas para Piura: asesoría legal gratuita, violencia, pensión de alimentos, SIS, cómo donar y cómo elegir una fundación.")}
  <div class="rows">{_hub}</div>
</div></section>
<section class="sec" id="guias"><div class="wrap">""", 1))

# ---------------- VIDEOS ----------------
import json as _json
from datetime import datetime as _dt
VIDEO_META = _json.load(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "videos-meta.json")))   # duración y peso reales de cada MP4
_MES = "enero febrero marzo abril mayo junio julio agosto septiembre octubre noviembre diciembre".split()
def fecha_es(iso):
    d = _dt.fromisoformat(iso)
    return f"{d.day} de {_MES[d.month-1]} de {d.year}"
def dur_txt(slug):
    n = round(VIDEO_META[slug]["dur"]); return f"{n//60}:{n%60:02d}"

def vcard(v, tag="h3"):
    return (f'<a class="vcard" href="{v["file"]}"><span class="vthumb"><img src="assets/img/videos/{v["slug"]}-400.jpg" alt="{v["alt"]}" width="400" height="711" loading="lazy" decoding="async">'
            f'<i aria-hidden="true"></i><b>{dur_txt(v["slug"])}</b></span><small>{v["tag"]} · {v["place"].split(",")[0]}</small><{tag}>{v["short"]}</{tag}></a>')
def vgrid(items):
    return '<div class="vgrid">' + "".join(vcard(v) for v in items) + '</div>'

def video_page(v):
    secs = a_html(ARTICULOS[v["slug"]])
    mins = max(1, round(len(__import__("re").sub("<.*?>", " ", secs).split()) / 200))
    rel = "".join(f'<li><a href="{p[0]}">{p[1]}</a></li>' for p in PROGRAMS if p[0] in v["related"])
    PAGES[v["file"]] = (v["seo"], v["desc"], "historias.html", f"""<section class="vpage"><div class="wrap">
  {crumb(("historias.html","Historias"), ("videos.html","Videos"), v["tag"])}
  <div class="vtop">
    <div class="vhead">
      <h1>{v["h1"]}</h1>
      <p class="lead">{v["lead"]}</p>
      <p class="vmeta"><span>{v["place"]}</span><span>Publicado el <time datetime="{v["date"][:10]}">{fecha_es(v["date"])}</time></span><span>{mins} min de lectura</span><span>Video de {dur_txt(v["slug"])}</span></p>
      <div class="btns"><a class="btn btn-main" href="voluntariado.html">Quiero ser voluntaria/o →</a><a class="btn btn-line" href="involucrate.html#donar">Donar</a></div>
    </div>
    <figure class="vplayer"><video controls playsinline preload="metadata" poster="assets/img/videos/{v["slug"]}.jpg" width="720" height="1280" aria-label="{v["short"]}"><source src="assets/video/{v["slug"]}.mp4" type="video/mp4">Tu navegador no puede reproducir el video. <a href="{IG}{v["ig"]}/">Míralo en Instagram</a>.</video>
    <figcaption><a href="{IG}{v["ig"]}/" target="_blank" rel="noopener">Ver y compartir en Instagram</a></figcaption></figure>
  </div>
</div></section>
<section class="sec bg-white"><div class="wrap">
  <article class="guide vtext vart">
    {secs}
    {f'<h2>Programas relacionados</h2><ul class="list">{rel}</ul>' if rel else ""}
    <p class="muted guide-note">Las imágenes de niñas y niños se publican con la autorización de sus madres, padres o tutores.</p>
  </article>
</div></section>
<section class="sec"><div class="wrap">
  {shead("·","Más videos",'Sigue <span class="ital">mirando.</span>')}
  {vgrid([BY_SLUG[s] for s in v["more"]]).replace("vgrid","vgrid v3",1)}
  <p style="margin-top:40px"><a class="btn btn-line" href="videos.html">Ver todos los videos →</a></p>
</div></section>
""" + cta())

for _v in VIDEOS:
    video_page(_v)

PAGES["videos.html"] = ("Videos de ayuda social en Piura · Fundación Atenea", "Videos de las jornadas de la Fundación Atenea: ayuda por inundaciones, agua, canastas navideñas y Navidad para niñas y niños de Piura y Lambayeque.", "historias.html",
phero([("historias.html","Historias"), "Videos"], 'Videos y crónicas de ayuda social <span class="ital mag">en Piura.</span>',
  "Así se ve la ayuda cuando llega: inundaciones, agua, canastas y Navidad en Piura y en Kongacha, Lambayeque. Mira el video y lee la crónica de cada jornada.",
  '<a class="btn btn-main" href="voluntariado.html">Ser voluntaria/o →</a><a class="btn btn-line" href="https://www.instagram.com/fundacionateneapiura/" target="_blank" rel="noopener">Síguenos en Instagram</a>') + f"""
<section class="sec bg-white" id="emergencias"><div class="wrap">
  {shead("01","Emergencias",'Lluvias, inundaciones <span class="ital mag">y agua en Piura.</span>',"Ayuda para familias afectadas por las lluvias en Piura, Catacaos y el Medio Piura.")}
  {vgrid([v for v in VIDEOS if v["group"]=="emergencia"])}
</div></section>
<section class="sec" id="navidad"><div class="wrap">
  {shead("02","Navidad 2026",'Navidad solidaria: <span class="ital mag">juguetes, chocolate y canastas.</span>',"Jornadas de diciembre con niñas, niños y familias de Las Lomas, Tambo Grande, Kongacha y otras comunidades.")}
  {vgrid([v for v in VIDEOS if v["group"]=="navidad"])}
</div></section>
""" + cta())

# Accesos a los videos desde Historias y portada
_t, _d, _c, _b = PAGES["historias.html"]
PAGES["historias.html"] = (_t, _d, _c, _b.replace('<section class="sec bg-white" id="segunda-actividad">', f"""<section class="sec bg-sand" id="videos"><div class="wrap">
  {shead("·","Videos",'La ayuda, <span class="ital mag">en video.</span>',"Inundaciones en Piura, agua para el Medio Piura y Navidad en las comunidades.")}
  {vgrid(VIDEOS[:4])}
  <p style="margin-top:40px"><a class="btn btn-main" href="videos.html">Ver todos los videos →</a></p>
</div></section>
<section class="sec bg-white" id="segunda-actividad">""", 1))
assert 'id="videos"' in PAGES["historias.html"][3]
_t, _d, _c, _b = PAGES["index.html"]
_n = _b.replace('<section class="band">', f"""<section class="sec bg-white" id="videos"><div class="wrap">
  {shead("·","En terreno",'Nuestras jornadas, <span class="ital mag">en video.</span>',"Ayuda por las inundaciones, agua y Navidad con las comunidades.")}
  {vgrid([BY_SLUG[s] for s in ("alimentos-inundaciones-piura","inundaciones-catacaos","agua-medio-piura","navidad-kongacha")])}
  <p style="margin-top:40px"><a class="btn btn-main" href="videos.html">Ver todos los videos →</a></p>
</div></section>
<section class="band">""", 1)
assert _n != _b
PAGES["index.html"] = (_t, _d, _c, _n)

# ---------------- INVOLÚCRATE ----------------
PAGES["involucrate.html"] = ("Involúcrate · Fundación Atenea", "Dona, ofrece tu tiempo o súmate como aliado de la Fundación Atenea.", "involucrate.html",
phero(["Involúcrate"], 'Suma tu color <span class="ital mag">al mosaico.</span>',
 "Dona, ofrece tu tiempo o súmate como aliado. Cada aporte se convierte en ayuda concreta, desde Piura y en todo el Perú.",
 '<a class="btn btn-mag" href="#donar">Donar ahora →</a><a class="btn btn-line" href="#voluntariado">Ser voluntaria/o</a>', "manos-mosaico.jpg", cap="Cada aporte es una faceta del mosaico.", alt="Manos de distintas tonalidades unidas en el centro sobre un mosaico de colores", cls="pimg-mosaico", srcset="assets/img/manos-mosaico-800.jpg 800w, assets/img/manos-mosaico.jpg 1600w") + f"""
<section class="sec bg-white" id="donar"><div class="wrap">
  {shead("01","Dona",'Tu aporte, <span class="ital">en ayuda concreta.</span>',"Aún no hemos habilitado los canales oficiales de donación: se publicarán aquí al concluir la inscripción de la fundación.")}
  <div class="cols">
    <div class="col"><span class="k">Cuentas oficiales</span><h3>Muy pronto</h3><p>Cuenta bancaria, Yape y Plin a nombre de la Fundación Atenea. Nunca recibiremos donaciones en cuentas personales.</p></div>
    <div class="col"><span class="k">En línea</span><h3>Pago con Mercado Pago</h3><p>Cuando se active, podrás donar con tarjeta de forma segura desde esta página. La fundación nunca ve los datos de tu tarjeta.</p></div>
    <div class="col"><span class="k">Constancia</span><h3>Cada aporte, documentado</h3><p>Emitiremos una constancia por cada donación y publicaremos cómo se usó.</p></div>
  </div>
  <div class="donate" id="donar-tarjeta">
    <div><p class="eyebrow"><b>En línea</b> Tarjeta</p><h3 class="h2-s" style="margin-top:16px">Dona en un minuto, <span class="ital">de forma segura.</span></h3>
    <p class="muted" style="margin-top:16px">El pago se procesa en Mercado Pago. Si todavía no está habilitado, te lo diremos al intentar donar.</p></div>
    <form class="form donate-form" novalidate>
      <div class="f full"><span class="flabel" id="monto-l">Monto (S/)</span><div class="chips" role="radiogroup" aria-labelledby="monto-l">
        <input type="radio" name="monto" id="d30" value="30"><label for="d30">S/ 30</label>
        <input type="radio" name="monto" id="d60" value="60" checked><label for="d60">S/ 60</label>
        <input type="radio" name="monto" id="d120" value="120"><label for="d120">S/ 120</label>
        <input type="radio" name="monto" id="d250" value="250"><label for="d250">S/ 250</label>
        <input type="radio" name="monto" id="dotro" value="otro"><label for="dotro">Otro</label></div></div>
      <div class="f full otro" hidden><label for="dmonto">Otro monto (S/)</label><input id="dmonto" name="otro" type="number" min="5" max="20000" step="1" inputmode="numeric"></div>
      <div class="f"><label for="dnombre">Nombre (opcional)</label><input id="dnombre" name="nombre" autocomplete="name"></div>
      <div class="f"><label for="demail">Correo para tu constancia</label><input id="demail" name="email" type="email" autocomplete="email"></div>
      <div class="send"><button class="btn btn-main" type="submit">Donar ahora →</button><small role="status"></small></div>
    </form>
  </div>
  <p class="callout"><strong>Aviso:</strong> no pedimos donaciones por llamadas ni a cuentas personales. Solo valen los canales publicados en esta página.</p>
</div></section>

<section class="sec"><div class="wrap">
  {shead("02","En qué se usará tu aporte",'Cada sol <span class="ital">tiene destino.</span>',"Estas son las áreas a las que irán los recursos, de acuerdo con el estatuto. Publicaremos los montos reales cuando existan.")}
  <div class="cols c4">
    <div class="col"><span class="k">Salud</span><h3>Medicamentos y traslados</h3><p>Apoyo a personas enfermas sin recursos para que no abandonen su tratamiento.</p></div>
    <div class="col"><span class="k">Orientación</span><h3>Atención profesional</h3><p>Asesoría legal, psicológica y social gratuita, a mujeres y varones.</p></div>
    <div class="col"><span class="k">Niñez y familia</span><h3>Nutrición y cuidado</h3><p>Prevención de anemia, refuerzo escolar y espacios seguros.</p></div>
    <div class="col"><span class="k">Emergencias</span><h3>Ayuda humanitaria</h3><p>Kits de alimentos, higiene y abrigo para familias afectadas.</p></div>
  </div>
</div></section>

<section class="sec bg-ink" id="voluntariado"><div class="wrap split">
  <div class="l"><p class="eyebrow"><b>03</b> Voluntariado</p><h2 class="h2" style="margin-top:28px">Dona tu tiempo <span class="ital cor">y tu talento.</span></h2></div>
  <div class="r"><p class="lead">Profesionales y estudiantes de salud, derecho, psicología, educación y comunicación pueden sumarse a campañas, acompañamiento hospitalario, refuerzo escolar y asesorías gratuitas.</p>
  <div class="btns" style="margin-top:36px"><a class="btn btn-main" href="voluntariado.html">Quiero ser voluntaria/o →</a></div></div>
</div></section>

<section class="sec bg-white" id="alianzas"><div class="wrap split">
  <div class="l"><p class="eyebrow"><b>04</b> Alianzas</p><h2 class="h2" style="margin-top:28px">Empresas <span class="ital">con propósito.</span></h2></div>
  <div class="r"><p class="lead">Construyamos programas de responsabilidad social con impacto real y medible en Piura y en todo el país, o contrata nuestras consultorías: lo recaudado se destina íntegramente a los programas.</p>
  <div class="btns" style="margin-top:36px"><a class="btn btn-main" href="contacto.html">Ser aliado</a><a class="btn btn-line" href="consultorias.html">Ver consultorías</a></div></div>
</div></section>

<section class="sec"><div class="wrap">
  {shead("05","Preguntas frecuentes",'Resolvemos <span class="ital">tus dudas.</span>')}
  {faq(FAQ)}
</div></section>
{{NEWS}}
""")

# ---------------- TRANSPARENCIA + ESTATUTO ----------------
ARTS = [
 ("Art. 1","Denominación y naturaleza","<p>La fundación se denomina «Fundación Atenea». Se constituye con fines exclusivos de beneficencia y asistencia social, sin fines de lucro, conforme al artículo 100 del Código Civil, y se rige por su estatuto y las normas aplicables.</p>"),
 ("Art. 2","Duración y domicilio","<p>Tiene duración indefinida y domicilio en el distrito, provincia y departamento de Piura. Puede establecer oficinas o representaciones en cualquier lugar del Perú o en el extranjero, si es necesario para sus fines.</p>"),
 ("Art. 3","Sin fines de lucro","<p>No distribuye, directa ni indirectamente, sus recursos, rentas, donaciones o patrimonio entre la fundadora, los administradores, los miembros de sus órganos, personas vinculadas o terceros. Todo recurso se destina a sus fines. No tiene filiación política ni religiosa.</p>"),
 ("Art. 4","Fines y objetivos","<p>Apoyar a personas y familias en situación de pobreza, vulnerabilidad, necesidad o desamparo, priorizando a personas enfermas y a mujeres en situación de vulnerabilidad, así como a otros grupos que requieran apoyo social. Entre sus objetivos:</p><ol><li>Ayuda social y humanitaria a personas de escasos recursos.</li><li>Apoyo a personas enfermas: medicamentos, exámenes, traslados y acompañamiento.</li><li>Programas de asistencia social para mujeres en situación de vulnerabilidad.</li><li>Apoyo a niñas, niños, adolescentes, personas adultas mayores y personas con discapacidad.</li><li>Campañas de entrega gratuita de alimentos, medicamentos, ropa y otros bienes de primera necesidad.</li><li>Orientación, acompañamiento y derivación a servicios de salud y asistencia social.</li><li>Prevención y sensibilización sobre salud, violencia y discriminación.</li><li>Apoyo a familias afectadas por emergencias y desastres naturales.</li></ol>"),
 ("Art. 5","Patrimonio","<p>Lo constituyen el aporte de la fundadora, las contribuciones y donaciones de personas naturales o jurídicas, nacionales o extranjeras, los bienes que adquiera y los frutos de sus bienes, siempre que se destinen íntegramente a sus fines.</p>"),
 ("Art. 9","Contabilidad","<p>Está obligada a llevar contabilidad y los libros que señalen las leyes y los que una buena administración demande.</p>"),
 ("Art. 10","Órganos de administración","<p>El Consejo de Administración y la Gerencia General. Los cargos del Consejo los designa la fundadora; la Gerencia General la designa el Consejo.</p>"),
 ("Art. 11","Consejo de Administración","<p>Lo integran tres miembros: presidencia, secretaría y tesorería, con cargos de seis años. Se reúne en sesión ordinaria cada trimestre y una vez al año, dentro de los tres meses del cierre del ejercicio, para aprobar los estados financieros que presenta la Gerencia General.</p>"),
 ("Art. 14","Cargos sin lucro","<p>Los miembros del Consejo ejercen su cargo sin fines de lucro: solo pueden reembolsarse gastos necesarios, razonables y debidamente sustentados. De sus resoluciones se deja constancia en un libro de actas.</p>"),
 ("Art. 17","Gerencia General","<p>Tiene la representación legal y las facultades de gestión necesarias para administrar la fundación dentro de su objeto, conforme a las instrucciones del Consejo: dirigir las actividades, cuidar la contabilidad, presentar estados financieros y memoria anual, y contratar al personal.</p>"),
 ("Art. 18","Disolución","<p>El Consejo puede decidir la disolución y la liquidación conforme a la ley. Pagadas las obligaciones, el patrimonio remanente no se distribuye entre la fundadora, los administradores o terceros: se destina a otra entidad sin fines de lucro de beneficencia o asistencia social en el Perú.</p>"),
]
arts = "".join(f'<div class="art"><h3><small>{n}</small>{t}</h3>{b}</div>' for n,t,b in ARTS)

PAGES["transparencia.html"] = ("Transparencia y estatuto · Fundación Atenea", "Estatuto, órganos de gobierno, estados financieros y memoria anual de la Fundación Atenea.", "transparencia.html",
phero(["Transparencia"], 'Cada sol, <span class="ital mag">a la vista.</span>',
 "Publicamos nuestro estatuto y nuestra información institucional y financiera para que sepas cómo usamos cada aporte.",
 '<a class="btn btn-main" href="#estatuto">Leer el estatuto</a><a class="btn btn-line" href="#documentos">Documentos</a>') + f"""
<section class="sec bg-white" id="documentos"><div class="wrap">
  {shead("01","Documentos",'Cuentas claras, <span class="ital">confianza que crece.</span>')}
  <div class="rows">
    <a class="row" href="#estatuto"><span class="n">01</span><h3>Estatuto</h3><p class="body">Resumen del texto fundacional: fines, gobierno, patrimonio y disolución.</p><span class="go">Leer →</span></a>
    <a class="row" href="nosotros.html#consejo"><span class="n">02</span><h3>Consejo de Administración</h3><p class="body">Quiénes dirigen la fundación y cómo se eligen.</p><span class="go">Ver →</span></a>
    <div class="row"><span class="n">03</span><h3>Estados financieros</h3><p class="body">Ingresos y gastos, presentados al Consejo de Supervigilancia de Fundaciones.</p><span class="go muted">Al cierre 2026</span></div>
    <div class="row"><span class="n">04</span><h3>Memoria anual</h3><p class="body">Actividades, personas atendidas y resultados del año.</p><span class="go muted">Al cierre 2026</span></div>
  </div>
</div></section>

<section class="sec bg-sand" id="estatuto"><div class="wrap split">
  <div class="l sticky">
    <p class="eyebrow"><b>02</b> Estatuto</p>
    <h2 class="h2" style="margin-top:28px">Las reglas <span class="ital">que nos damos.</span></h2>
    <p class="lead" style="margin-top:28px;font-size:18px">Resumen del estatuto de la Fundación Atenea, que se rige por el Código Civil peruano y estará sujeta al Consejo de Supervigilancia de Fundaciones.</p>
    <p class="callout"><strong>Resumen informativo.</strong> El texto vinculante es el de la escritura pública inscrita en SUNARP (partida N.º 11345692).</p>
    <div class="btns" style="margin-top:28px"><a class="btn btn-line" href="contacto.html">Solicitar texto completo</a></div>
  </div>
  <div class="r"><div class="arts">{arts}</div></div>
</div></section>

<section class="sec"><div class="wrap">
  {shead("03","Preguntas frecuentes",'Resolvemos <span class="ital">tus dudas.</span>')}
  {faq(FAQ)}
</div></section>
""" + cta())

# ---------------- CONSULTORÍAS ----------------
SERV = [("Prevención del hostigamiento sexual","Capacitaciones para empresas e instituciones conforme a la Ley N.º 27942."),
        ("Igualdad de género","Talleres y asesoría para entornos laborales más justos y seguros."),
        ("Inclusión laboral","Acompañamiento a empresas en la inclusión de personas con discapacidad."),
        ("Diagnósticos y estudios sociales","Líneas de base, investigación e indicadores sociales para Piura."),
        ("Proyectos y responsabilidad social","Diseño, ejecución y evaluación de programas para poblaciones vulnerables."),
        ("Asistencia técnica a gobiernos locales","Apoyo técnico, no partidario, en programas sociales municipales y regionales.")]
PAGES["consultorias.html"] = ("Consultorías · Fundación Atenea", "Consultorías y capacitaciones sociales para empresas e instituciones; lo recaudado financia los programas de la fundación.", "",
phero(["Consultorías"], 'Tu organización también <span class="ital mag">transforma el Perú.</span>',
 "Consultorías y capacitaciones especializadas en temas sociales. Todo lo que recibimos por estos servicios se destina íntegramente a nuestros programas.",
 '<a class="btn btn-main" href="contacto.html">Solicitar propuesta →</a>') + f"""
<section class="sec bg-white"><div class="wrap">
  {shead("01","Servicios",'Seis líneas <span class="ital">de trabajo.</span>')}
  <div class="rows">""" + "".join(f'<div class="row"><span class="n">0{i+1}</span><h3>{t}</h3><p class="body">{d}</p></div>' for i,(t,d) in enumerate(SERV)) + f"""</div>
</div></section>
<section class="sec"><div class="wrap split">
  <div class="l"><p class="eyebrow"><b>02</b> Para quién</p><h2 class="h2-s" style="margin:28px 0 40px">Organizaciones <span class="ital">que quieren hacerlo bien.</span></h2>
  <ul class="list"><li>Empresas que deben cumplir la Ley N.º 27942 de prevención del hostigamiento sexual y capacitar a su personal.</li><li>Municipalidades y gobiernos regionales que necesitan apoyo técnico en programas sociales.</li><li>Instituciones educativas, colegios profesionales y gremios de Piura.</li><li>Empresas que quieren diseñar o medir sus programas de responsabilidad social.</li></ul></div>
  <div class="r"><p class="eyebrow"><b>03</b> Cómo trabajamos</p><h2 class="h2-s" style="margin:28px 0 40px">Cuatro <span class="ital">pasos.</span></h2>
  <ul class="list amber"><li style="margin-bottom:10px"><strong>Diagnóstico:</strong> una reunión gratuita para entender tu necesidad.</li><li><strong>Propuesta:</strong> alcance, cronograma y costo por escrito.</li><li><strong>Ejecución:</strong> talleres presenciales en Piura o virtuales, con materiales y certificados de participación.</li><li><strong>Informe:</strong> resultados y recomendaciones al cierre.</li></ul>
  <p class="callout">Todo lo que recibimos por estos servicios se destina íntegramente a los programas de la fundación. Trabajamos de forma técnica y no partidaria.</p></div>
</div></section>
<section class="sec bg-ink"><div class="wrap">
  {shead("04","Agenda 2030",'Alineados con los <span class="ital cor">ODS.</span>')}
  <div class="facts">
    <div><strong>ODS 1</strong><span>Fin de la pobreza</span></div>
    <div><strong>ODS 3</strong><span>Salud y bienestar</span></div>
    <div><strong>ODS 5</strong><span>Igualdad de género</span></div>
    <div><strong>ODS 10</strong><span>Reducción de las desigualdades</span></div>
  </div>
</div></section>
""" + cta())


# ---------------- VOLUNTARIADO ----------------
VOL_FORM = """<form class="form" name="voluntariado" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-mail="Postulación de voluntariado" data-ok="¡Gracias por postular! Revisamos cada postulación y te escribiremos por WhatsApp o correo si tu perfil coincide con lo que necesitamos." novalidate>
  <input type="hidden" name="form-name" value="voluntariado"><p hidden><label>No llenar: <input name="bot-field"></label></p>
  <h2 class="h2-s f full" style="font-size:28px">1. Quién eres</h2>
  <div class="f full"><label for="v-nombre">Nombres y apellidos</label><input id="v-nombre" name="nombre" autocomplete="name" required></div>
  <div class="f"><label for="v-edad">Edad</label><input id="v-edad" name="edad" type="number" min="18" max="90" inputmode="numeric" required></div>
  <div class="f"><label for="v-cel">Celular (WhatsApp)</label><input id="v-cel" name="celular" type="tel" autocomplete="tel" inputmode="tel" required></div>
  <div class="f"><label for="v-correo">Correo electrónico</label><input id="v-correo" name="correo" type="email" autocomplete="email" required></div>
  <div class="f"><label for="v-distrito">Distrito donde vives</label><input id="v-distrito" name="distrito" placeholder="Ej.: Piura, Castilla, Veintiséis de Octubre" required></div>
  <div class="f full"><label for="v-ocup">¿A qué te dedicas o qué estudias?</label><input id="v-ocup" name="ocupacion" placeholder="Ej.: enfermera, estudiante de Derecho en la UDEP, diseñador" required></div>
  <div class="f full"><label for="v-conocio">¿Cómo conociste la fundación?</label><input id="v-conocio" name="conocio" placeholder="Redes sociales, un amigo, la campaña médica…"></div>

  <h2 class="h2-s f full" style="font-size:28px;margin-top:24px">2. Cómo quieres ayudar</h2>
  <div class="f full"><span class="flabel" id="v-areas-l">Áreas que te interesan (puedes marcar varias)</span>
    <div class="chips" role="group" aria-labelledby="v-areas-l">
      __AREAS__
    </div></div>
  <div class="f full"><span class="flabel" id="v-disp-l">¿Cuándo podrías ayudar? (marca todas las que apliquen)</span>
    <div class="chips" role="group" aria-labelledby="v-disp-l">
      __DISP__
    </div></div>
  <div class="f full"><span class="flabel" id="v-horas-l">¿Cuántas horas por semana podrías dedicar?</span>
    <div class="chips" role="radiogroup" aria-labelledby="v-horas-l">
      __HORAS__
    </div></div>
  <div class="f full"><span class="flabel" id="v-ninez-l">¿Has trabajado o convivido con niñas, niños o personas en situación de vulnerabilidad?</span>
    <div class="chips" role="radiogroup" aria-labelledby="v-ninez-l">
      __NINEZ__
    </div></div>

  <h2 class="h2-s f full" style="font-size:28px;margin-top:24px">3. Cuéntanos más</h2>
  <div class="f full"><label for="v-mot">¿Por qué quieres ser voluntaria o voluntario de Atenea?</label><textarea id="v-mot" name="motivacion" maxlength="1500" required></textarea></div>
  <div class="f full"><label for="v-exp">¿Has sido voluntaria/o antes? ¿Dónde y haciendo qué? <small>(opcional)</small></label><textarea id="v-exp" name="experiencia" maxlength="1500" style="min-height:90px"></textarea></div>
  <div class="f full"><label for="v-hab">¿Qué habilidades o recursos podrías aportar? <small>(opcional)</small></label><textarea id="v-hab" name="habilidades" maxlength="1500" placeholder="Idiomas, cámara, movilidad propia, manejo de redes, primeros auxilios, contactos…" style="min-height:90px"></textarea></div>
  <div class="f full"><label for="v-perfil">Enlace a tu LinkedIn, Instagram o CV <small>(opcional)</small></label><input id="v-perfil" name="perfil" type="url" inputmode="url" placeholder="https://"></div>
  <div class="f full"><label for="v-ref">Una persona que pueda dar referencia de ti <small>(opcional: nombre, relación y teléfono)</small></label><input id="v-ref" name="referencia"></div>

  <label class="consent"><input type="checkbox" name="mayor18" value="si" required> Tengo 18 años o más.</label>
  <label class="consent"><input type="checkbox" name="antecedentes" value="si" required> Entiendo que, por trabajar con niñez y personas vulnerables, la fundación puede entrevistarme y pedirme una verificación de antecedentes antes de asignarme tareas.</label>
  <label class="consent"><input type="checkbox" name="autorizo" value="si" required> Autorizo el tratamiento de mis datos conforme a la Ley N.º 29733, solo para evaluar mi postulación al voluntariado.</label>
  <div class="send"><button class="btn btn-main" type="submit">Enviar postulación →</button><small role="status">Revisamos cada postulación y te escribimos si tu perfil coincide.</small></div>
</form>"""
VOL_FORM = (VOL_FORM.replace("__AREAS__", """<input type="checkbox" name="areas" id="va1" value="Campañas médicas y salud"><label for="va1">Campañas médicas y salud</label>
      <input type="checkbox" name="areas" id="va2" value="Orientación legal o psicológica"><label for="va2">Orientación legal o psicológica</label>
      <input type="checkbox" name="areas" id="va3" value="Niñez y refuerzo escolar"><label for="va3">Niñez y refuerzo escolar</label>
      <input type="checkbox" name="areas" id="va4" value="Ayuda humanitaria y logística"><label for="va4">Ayuda humanitaria y logística</label>
      <input type="checkbox" name="areas" id="va5" value="Comunicación, diseño y redes"><label for="va5">Comunicación, diseño y redes</label>
      <input type="checkbox" name="areas" id="va6" value="Alianzas y recaudación"><label for="va6">Alianzas y recaudación</label>
      <input type="checkbox" name="areas" id="va7" value="Otra (la cuento abajo)"><label for="va7">Otra (la cuento abajo)</label>""").replace("__DISP__", """<input type="checkbox" name="disponibilidad" id="vd1" value="Entre semana (mañana)"><label for="vd1">Entre semana (mañana)</label>
      <input type="checkbox" name="disponibilidad" id="vd2" value="Entre semana (tarde)"><label for="vd2">Entre semana (tarde)</label>
      <input type="checkbox" name="disponibilidad" id="vd3" value="Sábados"><label for="vd3">Sábados</label>
      <input type="checkbox" name="disponibilidad" id="vd4" value="Domingos"><label for="vd4">Domingos</label>
      <input type="checkbox" name="disponibilidad" id="vd5" value="Solo campañas puntuales"><label for="vd5">Solo campañas puntuales</label>""").replace("__HORAS__", """<input type="radio" name="horas" id="vh1" value="1 a 2 horas" required><label for="vh1">1 a 2 horas</label>
      <input type="radio" name="horas" id="vh2" value="3 a 5 horas"><label for="vh2">3 a 5 horas</label>
      <input type="radio" name="horas" id="vh3" value="6 horas o más"><label for="vh3">6 horas o más</label>
      <input type="radio" name="horas" id="vh4" value="Solo en campañas"><label for="vh4">Solo en campañas</label>""").replace("__NINEZ__", """<input type="radio" name="ninez" id="vn1" value="Sí, con experiencia" required><label for="vn1">Sí, con experiencia</label>
      <input type="radio" name="ninez" id="vn2" value="Algo"><label for="vn2">Algo</label>
      <input type="radio" name="ninez" id="vn3" value="No todavía"><label for="vn3">No todavía</label>"""))

PAGES["voluntariado.html"] = ("Postula como voluntaria/o · Fundación Atenea", "Completa el formulario para sumarte como voluntaria o voluntario de la Fundación Atenea en Piura.", "voluntariado.html",
phero([("involucrate.html","Involúcrate"), "Voluntariado"], 'Dona tu tiempo <span class="ital mag">y tu talento.</span>',
 "Cuéntanos quién eres y cómo quieres ayudar. Revisamos cada postulación y te escribimos si tu perfil coincide con lo que necesitamos.",
 f'<a class="btn btn-line" href="{WA_URL}" target="_blank" rel="noopener">Escribir por WhatsApp</a><small>Solo para personas de 18 años o más.</small>') + f"""
<section class="sec bg-white"><div class="wrap split">
  <div class="l">
    <p class="eyebrow"><b>01</b> Cómo funciona</p>
    <ol style="display:block;margin-top:32px;padding-left:22px;line-height:1.7">
      <li style="margin-bottom:10px"><strong>Llenas el formulario</strong> (toma unos 3 minutos).</li>
      <li style="margin-bottom:10px"><strong>Revisamos tu postulación</strong> según las áreas y el tiempo que necesitamos cubrir.</li>
      <li style="margin-bottom:10px"><strong>Te escribimos</strong> por WhatsApp o correo para una breve entrevista.</li>
      <li style="margin-bottom:10px"><strong>Te asignamos tareas</strong> acordes a tu perfil, con acompañamiento del equipo.</li>
    </ol>
    <p class="callout" style="margin-top:28px">Trabajamos con niñez y personas en situación de vulnerabilidad: por eso hacemos entrevista y verificación antes de asignar tareas.</p>
  </div>
  <div class="r">{{FORM}}</div>
</div></section>
""")

# ---------------- CONTACTO ----------------
CONTACT_FAQ = [
 ("¿Dónde está la Fundación Atenea?","Nuestra sede está en " + ADDR + ", Piura, Perú. También orientamos a distancia a personas de todo el país."),
 ("¿En qué horario atienden?", HOURS + ". Los mensajes que llegan fuera de ese horario se responden el siguiente día hábil."),
 ("¿Tiene costo la atención?","No. La orientación y el apoyo de la fundación son gratuitos y confidenciales."),
 ("¿Qué hago si es una emergencia?","No esperes nuestra respuesta: llama a la Policía al 105 o a la Línea 100, gratuita y disponible las 24 horas."),
 ("¿Puedo ser voluntaria, voluntario o aliado?","Sí. Escríbenos a voluntariado@ateneapiuraperu.org o alianzas@ateneapiuraperu.org contándonos tu profesión o la de tu organización."),
]
PAGES["contacto.html"] = ("Contacto · Fundación Atenea", "Escríbenos, llámanos o visítanos en Piura.", "contacto.html",
phero(["Contacto"], 'Escríbenos. <span class="ital mag">Respondemos.</span>',
 "Estamos para escucharte. Respondemos en un plazo máximo de 48 horas hábiles y tus datos son confidenciales.",
 f'<a class="btn btn-main" href="{WA_URL}" target="_blank" rel="noopener">Escribir por WhatsApp →</a><a class="btn btn-line" href="mailto:ayuda@ateneapiuraperu.org">Escribir a ayuda@</a><small>En emergencias: Línea 100 · Policía 105</small>') + f"""
<section class="sec bg-white"><div class="wrap split">
  <div class="l">
    <p class="eyebrow"><b>01</b> Datos de contacto</p>
    <dl class="kv" style="margin-top:32px">
      <div><dt>WhatsApp</dt><dd><a href="{WA_URL}" target="_blank" rel="noopener">{WA_TXT}</a></dd></div>
      <!--email_off--><div><dt>Correo general</dt><dd><a href="mailto:{MAIL}">{MAIL}</a></dd></div>
      <div><dt>Necesito ayuda</dt><dd><a href="mailto:ayuda@ateneapiuraperu.org">ayuda@ateneapiuraperu.org</a></dd></div>
      <div><dt>Voluntariado</dt><dd><a href="mailto:voluntariado@ateneapiuraperu.org">voluntariado@ateneapiuraperu.org</a></dd></div>
      <div><dt>Alianzas y consultoría</dt><dd><a href="mailto:alianzas@ateneapiuraperu.org">alianzas@ateneapiuraperu.org</a></dd></div>
      <div><dt>Datos personales y reclamos</dt><dd><a href="mailto:privacidad@ateneapiuraperu.org">privacidad@ateneapiuraperu.org</a></dd></div>
      <div><dt>Presidencia y Gerencia General</dt><dd><a href="mailto:ceo@ateneapiuraperu.org">ceo@ateneapiuraperu.org</a></dd></div><!--/email_off-->
      <div><dt>Sede</dt><dd>{ADDR} · Perú</dd></div>
      <div><dt>Atención</dt><dd>{HOURS}</dd></div>
    </dl>
  </div>
  <div class="r"><p class="eyebrow" style="margin-bottom:32px"><b>02</b> Formulario</p>{{FORM}}</div>
</div></section>
<section class="sec bg-ink"><div class="wrap">
  {shead("03","Después de escribirnos",'Qué pasa <span class="ital cor">con tu mensaje.</span>')}
  {STEPS}
</div></section>
<section class="sec bg-white"><div class="wrap">
  {shead("04","Preguntas frecuentes",'Antes de <span class="ital">escribirnos.</span>')}
  {faq(CONTACT_FAQ)}
  <p style="margin-top:32px">¿Buscas información ahora? Lee nuestras guías: <a href="guia-asesoria-legal-gratuita-piura.html">asesoría legal gratuita en Piura</a>, <a href="guia-violencia-familiar-piura.html">qué hacer si sufres violencia</a> y <a href="guia-pension-de-alimentos-piura.html">pensión de alimentos</a>.</p>
</div></section>
""")

# ---------------- LEGALES ----------------
def legal(file, title, h1, lead, sections, extra=""):
    body = "".join(f'<div class="art"><h3>{t}</h3>{b}</div>' for t,b in sections)
    PAGES[file] = (f"{title} · Fundación Atenea", lead, "",
    phero([title], h1, lead, '<small>Última actualización: octubre de 2026.</small>') + f"""
<section class="sec bg-white"><div class="wrap split">
  <div class="l"><p class="eyebrow"><b>·</b> {title}</p></div>
  <div class="r">{extra}<div class="arts legal-arts">{body}</div></div>
</div></section>
""")

legal("privacidad.html","Política de privacidad",'Política de <span class="ital mag">privacidad.</span>',"Cómo protegemos tus datos personales conforme a la Ley N.º 29733.",[
 ("Responsable",f"<p>La Fundación Atenea, con domicilio en {ADDR}, Perú, es responsable del tratamiento de los datos personales que nos proporcionas, conforme a la Ley N.º 29733 y su Reglamento.</p>"),
 ("Datos que recopilamos","<ul><li>Identificación y contacto: nombre, correo, teléfono.</li><li>Información que compartes al solicitar ayuda o escribirnos.</li><li>Datos de donaciones para emitir constancias.</li></ul>"),
 ("Finalidad","<p>Atender consultas y solicitudes de apoyo, gestionar donaciones y voluntariado, y enviarte el boletín si te suscribes.</p>"),
 ("Confidencialidad","<p>La información sobre salud o violencia se trata con estricta reserva y solo la conoce el personal que te atiende. No vendemos ni cedemos tus datos.</p>"),
 ("Tus derechos","<p>Puedes ejercer tus derechos de acceso, rectificación, cancelación y oposición escribiendo a <a href=\"mailto:privacidad@ateneapiuraperu.org\">privacidad@ateneapiuraperu.org</a> o en nuestra sede. Responderemos dentro de los plazos que establece la ley.</p>"),
 ("Proveedores que nos ayudan","<p>Para operar este sitio usamos proveedores que tratan datos en nuestro nombre y que pueden almacenarlos o procesarlos fuera del Perú: <strong>Cloudflare</strong> (alojamiento del sitio y base de datos de mensajes), <strong>Resend</strong> (envío de correos de aviso y constancias), <strong>Google Workspace</strong> (correo institucional) y <strong>Mercado Pago</strong> (pagos con tarjeta; nosotros no vemos ni guardamos los datos de tu tarjeta). El asistente virtual del sitio usa un servicio de inteligencia artificial: no escribas en él datos personales ni de salud.</p>"),
 ("Conservación","<p>Conservamos tus datos solo el tiempo necesario para la finalidad indicada y según las obligaciones legales aplicables.</p>")])
legal("terminos.html","Términos de uso",'Términos <span class="ital mag">de uso.</span>',"Condiciones de uso del sitio web de la Fundación Atenea.",[
 ("Uso del sitio","<p>Este sitio tiene fines informativos sobre la labor de la Fundación Atenea. Al usarlo, aceptas estos términos.</p>"),
 ("Contenido","<p>Los textos, logotipos e imágenes pertenecen a la fundación o se usan con autorización. No pueden reproducirse con fines comerciales sin permiso.</p>"),
 ("Información orientativa","<p>Las guías son orientativas y no reemplazan la atención profesional, médica o legal. En emergencias, llama a la Línea 100 o a la Policía (105).</p>"),
 ("Donaciones","<p>La fundación solo recibe donaciones por los canales publicados en este sitio y no responde por aportes hechos a terceros que usen su nombre.</p>"),
 ("Contacto",f'<p>Para consultas sobre estos términos, escríbenos a <a class="tlink" href="mailto:{MAIL}">{MAIL}</a>.</p>')])

PAGES["reclamaciones.html"] = ("Libro de Reclamaciones · Fundación Atenea", "Registra tu reclamo o queja. Respondemos en un plazo máximo de 15 días hábiles.", "",
phero(["Libro de Reclamaciones"], 'Libro de <span class="ital mag">Reclamaciones.</span>',
 "Conforme al Código de Protección y Defensa del Consumidor (Ley N.º 29571). Responderemos en un plazo máximo de 15 días hábiles.",
 f'<small>Fundación Atenea<br>{ADDR}, Perú</small>') + """
<section class="sec bg-white"><div class="wrap split">
  <div class="l"><p class="eyebrow"><b>·</b> Hoja de reclamación virtual</p><p class="lead" style="margin-top:28px;font-size:18px">Reclamo: disconformidad con el servicio. Queja: malestar con la atención recibida.</p></div>
  <div class="r"><form class="form" name="reclamaciones" method="POST" data-netlify="true" netlify-honeypot="bot-field" data-mail="Libro de Reclamaciones" novalidate>
    <input type="hidden" name="form-name" value="reclamaciones"><p hidden><label>No llenar: <input name="bot-field"></label></p>
    <h2 class="h2-s f full" style="font-size:28px">1. Identificación</h2>
    <div class="f full"><label for="rn">Nombre completo</label><input id="rn" name="nombre" autocomplete="name" required></div>
    <div class="f"><label for="rd">DNI / CE</label><input id="rd" name="documento" required></div>
    <div class="f"><label for="rt">Teléfono</label><input id="rt" name="telefono" autocomplete="tel" required></div>
    <div class="f full"><label for="rdo">Domicilio</label><input id="rdo" name="domicilio" autocomplete="street-address" required></div>
    <div class="f full"><label for="re">Correo electrónico</label><input id="re" name="correo" type="email" autocomplete="email" required></div>
    <h2 class="h2-s f full" style="font-size:28px;margin-top:24px">2. Detalle</h2>
    <div class="f full"><span class="flabel" id="tipo-l">Tipo</span><div class="chips" role="radiogroup" aria-labelledby="tipo-l">
      <input type="radio" name="tipo" id="t1" value="Reclamo" checked><label for="t1">Reclamo</label>
      <input type="radio" name="tipo" id="t2" value="Queja"><label for="t2">Queja</label></div></div>
    <div class="f full"><label for="rdesc">Descripción</label><textarea id="rdesc" name="descripcion" required></textarea></div>
    <div class="f full"><label for="rp">Pedido</label><textarea id="rp" name="pedido" required style="min-height:80px"></textarea></div>
    <label class="consent"><input type="checkbox" name="autorizo" value="si" required> Declaro que la información es verdadera y autorizo el tratamiento de mis datos.</label>
    <div class="send"><button class="btn btn-main" type="submit">Enviar reclamo →</button><small role="status"></small></div>
  </form></div>
</div></section>
""")

PAGES["gracias.html"] = ("Gracias · Fundación Atenea", "Gracias por tu donación.", "",
"""<section class="phero" style="padding-bottom:128px"><div class="wrap">
  <p class="eyebrow"><b>Donación</b> Fundación Atenea</p>
  <h1 style="margin-top:32px">Gracias por <span class="ital">sumar tu color.</span></h1>
  <div class="meta"><p class="lead" id="gracias-msg">Tu donación fue recibida. Te enviaremos la constancia al correo que indicaste. Con tu aporte, una mujer, un varón, una niña o un paciente en Piura no enfrenta solo su situación.</p>
  <div class="side"><a class="btn btn-main" href="index.html">Volver al inicio →</a><a class="btn btn-line" href="transparencia.html">Ver cómo usamos los fondos</a></div></div>
</div></section>
<script src="assets/gracias-v2.js"></script>
""")

PAGES["404.html"] = ("Página no encontrada · Fundación Atenea", "La página que buscas no existe o fue movida.", "",
"""<section class="phero" style="padding-bottom:128px"><div class="wrap">
  <p class="eyebrow"><b>404</b> Página no encontrada</p>
  <h1 style="margin-top:32px">Esta pieza <span class="ital mag">no está en el mosaico.</span></h1>
  <div class="meta"><p class="lead">La página que buscas no existe o fue movida.</p><div class="side"><a class="btn btn-main" href="index.html">Volver al inicio →</a><a class="btn btn-line" href="contacto.html">Contacto</a></div></div>
</div></section>
""")

def con_captcha(html):
    """Inserta el widget de Turnstile antes del botón de envío de cada formulario (solo si hay clave)."""
    if not TURNSTILE_SITEKEY:
        return html
    w = f'<div class="cf-turnstile" data-sitekey="{TURNSTILE_SITEKEY}" data-language="es" style="grid-column:1/-1"></div>'
    html = html.replace('<div class="send">', w + '<div class="send">')
    html = html.replace('    <button class="btn btn-main" type="submit">Suscribirme</button>', '    ' + w + '\n    <button class="btn btn-main" type="submit">Suscribirme</button>')
    return html.replace("</head>", '<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>\n</head>', 1) if "cf-turnstile" in html else html


# ---------------- SEO ----------------
import json, datetime
SITE = "https://ateneapiuraperu.org"
TODAY = datetime.date.today().isoformat()
SEO_META = {
 "index.html": ("Fundación Atenea · Ayuda gratuita en Piura, Perú", None),
 "nosotros.html": ("Quiénes somos · Fundación Atenea Piura", "Conoce la Fundación Atenea: fundación sin fines de lucro en Piura que acompaña a mujeres, varones, niñas, niños y familias en situación de vulnerabilidad."),
 "programas.html": ("Programas sociales gratuitos en Piura · Fundación Atenea", "Seis programas gratuitos de la Fundación Atenea en Piura: apoyo a mujeres, varones y familias, niñez, salud, orientación legal y psicológica, y ayuda humanitaria."),
 "historias.html": ("Guías de ayuda y novedades en Piura · Fundación Atenea", "Guías prácticas para Piura: asesoría legal gratuita, violencia familiar, pensión de alimentos, SIS gratuito y cómo donar. Además, nuestra primera campaña médica gratuita."),
 "involucrate.html": ("Dona o sé voluntaria/o en Piura · Fundación Atenea", "Dona, ofrece tu tiempo como voluntaria o voluntario o súmate como aliado de la Fundación Atenea, fundación sin fines de lucro con sede en Piura."),
 "voluntariado.html": ("Sé voluntaria o voluntario en Piura · Fundación Atenea", "Postula como voluntaria o voluntario de la Fundación Atenea en Piura: campañas médicas, orientación, niñez, ayuda humanitaria y comunicación."),
 "transparencia.html": (None, "Estatuto, órganos de gobierno, estados financieros y memoria anual de la Fundación Atenea, fundación sin fines de lucro en Piura. Cuentas claras y verificables."),
 "contacto.html": ("Contacto y ubicación en Piura · Fundación Atenea", "Escríbenos, llámanos o visítanos en Piura: " + ADDR + ". Atención " + HOURS.lower() + "."),
 "privacidad.html": (None, "Política de privacidad de la Fundación Atenea (Piura, Perú): qué datos personales recogemos, para qué los usamos, cuánto tiempo los conservamos y cómo ejercer tus derechos."),
 "terminos.html": (None, "Términos y condiciones de uso del sitio web de la Fundación Atenea, fundación sin fines de lucro en Piura, Perú: alcance de los servicios, donaciones y responsabilidades."),
 "reclamaciones.html": (None, "Libro de reclamaciones de la Fundación Atenea en Piura: registra una queja o reclamo sobre nuestros servicios y te responderemos dentro de los plazos legales."),
 "programa-mujeres.html": ("Apoyo a mujeres víctimas de violencia en Piura · Atenea", None),
 "programa-varones.html": ("Ayuda a varones que sufren violencia en Piura · Atenea", None),
 "programa-ninez.html": ("Niñez protegida y prevención de anemia en Piura · Atenea", None),
 "programa-salud.html": ("Ayuda para pacientes sin recursos en Piura · Atenea", None),
 "programa-orientacion.html": ("Orientación legal y psicológica gratuita en Piura · Atenea", None),
 "programa-ayuda.html": ("Ayuda humanitaria por lluvias en Piura · Fundación Atenea", None),
 "consultorias.html": ("Consultorías y capacitaciones sociales en Piura · Fundación Atenea", "Capacitaciones en prevención del hostigamiento sexual (Ley 27942), igualdad de género, inclusión laboral, estudios sociales y asistencia técnica para empresas e instituciones de Piura."),
}
NOINDEX = {"gracias.html", "404.html"}
PROG = {"programa-mujeres.html","programa-varones.html","programa-ninez.html","programa-salud.html","programa-orientacion.html","programa-ayuda.html"}

def jld(obj):
    return '\n<script type="application/ld+json">' + json.dumps(obj, ensure_ascii=False, separators=(",", ":")) + '</script>'

def video_ld(v):
    m = VIDEO_META[v["slug"]]
    return {"@type":"VideoObject","name":v["short"],"description":v["desc"],"inLanguage":"es-PE","uploadDate":v["date"],
      "duration":f"PT{round(m['dur'])//60}M{round(m['dur'])%60}S","thumbnailUrl":[SITE+f"/assets/img/videos/{v['slug']}.jpg",SITE+f"/assets/img/videos/{v['slug']}-og.jpg"],
      "contentUrl":SITE+f"/assets/video/{v['slug']}.mp4","url":SITE+"/"+v["file"][:-5],"sameAs":IG+v["ig"]+"/","isFamilyFriendly":True,
      "contentLocation":{"@type":"Place","name":v["place"]},
      "publisher":{"@type":"NGO","name":"Fundación Atenea","url":SITE+"/","logo":{"@type":"ImageObject","url":SITE+"/assets/logo-atenea-transparente.png"}}}

def video_sitemap(f):
    from html import escape
    v = next((x for x in VIDEOS if x["file"] == f), None)
    if not v: return ""
    return (f'<video:video><video:thumbnail_loc>{SITE}/assets/img/videos/{v["slug"]}.jpg</video:thumbnail_loc><video:title>{escape(v["short"])}</video:title><video:description>{escape(v["desc"])}</video:description>'
            f'<video:content_loc>{SITE}/assets/video/{v["slug"]}.mp4</video:content_loc><video:duration>{round(VIDEO_META[v["slug"]]["dur"])}</video:duration><video:publication_date>{v["date"]}</video:publication_date></video:video>')

def seo_extra(f, title):
    out = ""
    if f == "index.html":
        out += jld({"@context":"https://schema.org","@type":"WebSite","name":"Fundación Atenea","url":SITE+"/","inLanguage":"es-PE","publisher":{"@type":"NGO","name":"Fundación Atenea"}})
        out += '\n<link rel="preload" as="image" href="assets/img/portada-v5.jpg" fetchpriority="high">'
    elif f not in NOINDEX:
        crumbs = [("Inicio", SITE + "/")]
        if f in PROG:
            crumbs.append(("Programas", SITE + "/programas"))
        if f in GUIDE_FILES:
            crumbs.append(("Guías", SITE + "/historias"))
        if f in VIDEO_FILES:
            crumbs += [("Historias", SITE + "/historias"), ("Videos", SITE + "/videos")]
        crumbs.append((title.split(" · ")[0].split(" | ")[0], SITE + "/" + f[:-5]))
        out += jld({"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":i+1,"name":n,"item":u} for i,(n,u) in enumerate(crumbs)]})
    if f in GUIDE_FILES:
        g = next(x for x in GUIDES if x["file"] == f)
        url = SITE + "/" + f[:-5]
        org = {"@type":"NGO","name":"Fundación Atenea","url":SITE+"/","logo":{"@type":"ImageObject","url":SITE+"/assets/logo-atenea-transparente.png"}}
        out += jld({"@context":"https://schema.org","@type":"Article","headline":g["short"],"description":g["desc"],"inLanguage":"es-PE",
          "datePublished":GUIDES_UPDATED,"dateModified":GUIDES_UPDATED,"mainEntityOfPage":url,"image":SITE+"/assets/og-atenea-v4.jpg",
          "author":org,"publisher":org,"about":g["tag"],"spatialCoverage":{"@type":"Place","name":"Piura, Perú"}})
        out += jld({"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in g["faqs"]]})
    if f in VIDEO_FILES:
        out += jld({"@context":"https://schema.org", **video_ld(next(v for v in VIDEOS if v["file"] == f))})
    if f in VIDEO_FILES:
        v = next(x for x in VIDEOS if x["file"] == f)
        org = {"@type":"NGO","name":"Fundación Atenea","url":SITE+"/","logo":{"@type":"ImageObject","url":SITE+"/assets/logo-atenea-transparente.png"}}
        out += jld({"@context":"https://schema.org","@type":"Article","headline":v["short"],"description":v["desc"],"inLanguage":"es-PE","datePublished":v["date"],"dateModified":"2026-12-28T15:00:00-05:00",
          "mainEntityOfPage":SITE+"/"+f[:-5],"image":[SITE+f"/assets/img/videos/{v['slug']}.jpg"],"author":org,"publisher":org})
    if f == "videos.html":
        out += jld({"@context":"https://schema.org","@type":"ItemList","name":"Videos de la Fundación Atenea","itemListElement":[{"@type":"ListItem","position":i+1,"url":SITE+"/"+v["file"][:-5],"name":v["short"]} for i,v in enumerate(VIDEOS)]})
    if f == "historias.html":
        out += jld({"@context":"https://schema.org","@type":"Event","name":"Campaña médica gratuita de la Fundación Atenea",
          "description":"Primera actividad de la Fundación Atenea: campaña médica gratuita con medicina general, psicología, obstetricia, odontología y corte de cabello para personas vulnerables, para prevenir enfermedades y promover la salud.",
          "startDate":"2026-10-25T09:00:00-05:00","eventStatus":"https://schema.org/EventScheduled","eventAttendanceMode":"https://schema.org/OfflineEventAttendanceMode","isAccessibleForFree":True,"inLanguage":"es-PE",
          "location":{"@type":"Place","name":"UPIS Villa El Salvador","address":{"@type":"PostalAddress","streetAddress":"UPIS Villa El Salvador","addressLocality":"Castilla","addressRegion":"Piura","addressCountry":"PE"}},
          "image":[SITE+"/assets/img/jornada/equipo-1.jpg",SITE+"/assets/img/jornada/jornada-general.jpg"],
          "organizer":{"@type":"NGO","name":"Fundación Atenea","url":SITE}})
    return out

def sitemap():
    pages = [f for f in PAGES if f not in NOINDEX]
    pages.sort(key=lambda f: (f != "index.html", f))
    rows = "".join(f'  <url><loc>{SITE}/{"" if f=="index.html" else f[:-5]}</loc><lastmod>{TODAY}</lastmod><changefreq>{"weekly" if f in ("index.html","historias.html") else "monthly"}</changefreq><priority>{"1.0" if f=="index.html" else ("0.8" if f in ("nosotros.html","programas.html","historias.html","involucrate.html") or f in GUIDE_FILES or f in VIDEO_FILES or f == "videos.html" else "0.6")}</priority>{video_sitemap(f)}</url>\n' for f in pages)
    return '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" xmlns:video="http://www.google.com/schemas/sitemap-video/1.1">\n' + rows + '</urlset>\n'

for f,(title,desc,cur,body) in PAGES.items():
    body = body.replace("{FORM}", VOL_FORM if f == "voluntariado.html" else CONTACT_FORM).replace("{NEWS}", NEWS)
    if f in SEO_META:
        t, d = SEO_META[f]; title = t or title; desc = d or desc
    h = head(title, desc, "" if f=="index.html" else f[:-5])
    if f in VIDEO_FILES:
        h = h.replace("assets/og-atenea-v4.jpg", f"assets/img/videos/{f[6:-5]}-og.jpg").replace('property="og:type" content="website"', 'property="og:type" content="video.other"')
        h = h.replace("</head>", f'<meta property="og:video" content="{SITE}/assets/video/{f[6:-5]}.mp4">\n<meta property="og:video:type" content="video/mp4">\n<meta property="og:video:width" content="720">\n<meta property="og:video:height" content="1280">\n</head>', 1)
    if f in NOINDEX:
        import re as _re
        h = _re.sub(r'<link rel="canonical"[^>]*>\n|<meta property="og:url"[^>]*>\n', "", h)
        h = h.replace("</head>", '<meta name="robots" content="noindex, follow">\n</head>', 1)
    h = h.replace("</head>", '<link rel="alternate" hreflang="es-PE" href="' + SITE + '/' + ("" if f=="index.html" else f[:-5]) + '">' + seo_extra(f, title) + "\n</head>", 1) if f not in NOINDEX else h
    with open(os.path.join(OUT,f),"w") as fh:
        fh.write(con_captcha(h + header(cur) + body + FOOT))
with open(os.path.join(OUT,"sitemap.xml"),"w") as fh:
    fh.write(sitemap())
print(len(PAGES),"páginas")
