#!/usr/bin/env python3
"""Generador estático mínimo. Cada src/*.html empieza con <!--META {json} --> y luego el cuerpo.
Uso: python3 build.py  -> genera docs/ (servido por GitHub Pages desde /docs)."""
import json, re, shutil, datetime, pathlib, html

BASE = "https://gyldenn.github.io/cuentas-claras/"  # cambiar al comprar dominio
SITE = "Cuentas Claras"
# URL del producto pago (Gumroad). Vacío = no publicado: oculta /planilla/ (draft), el link del menú y los banners.
PRODUCT_URL = ""
ROOT = pathlib.Path(__file__).parent
OUT = ROOT / "docs"
NAV = [("dolar-hoy/", "Dólar hoy"), ("aguinaldo/", "Aguinaldo"), ("sueldo-neto/", "Sueldo neto"), ("horas-extras/", "Horas extras"), ("monotributo/", "Monotributo"),
       ("inflacion/", "Inflación"), ("alquiler/", "Alquiler"), ("cuotas-o-contado/", "Cuotas"), ("plazo-fijo/", "Plazo fijo"), ("interes-compuesto/", "Interés compuesto"), ("credito-hipotecario-uva/", "Hipotecario UVA"), ("vacaciones/", "Vacaciones"), ("indemnizacion-por-despido/", "Indemnización")]

TPL = """<!doctype html><html lang="es-AR"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title><meta name="description" content="{desc}">
<link rel="canonical" href="{canon}"><meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}"><meta property="og:type" content="website"><meta property="og:url" content="{canon}">
<link rel="stylesheet" href="{p}assets/style.css"><script src="{p}assets/common.js"></script>
{ld}</head><body>
<header class="top"><div class="in"><a class="brand" href="{p}">{site}</a><nav>{nav}</nav></div></header>
<main>{body}{faq}
<p class="note">Actualizado: {upd}. Los resultados son estimativos y no constituyen asesoramiento contable, legal ni financiero.</p></main>
<footer>{site} — calculadoras gratuitas para Argentina. Datos en vivo: <a href="https://dolarapi.com" rel="nofollow">DolarApi</a> y <a href="https://argentinadatos.com" rel="nofollow">ArgentinaDatos</a> (INDEC, BCRA). · <a href="{p}acerca/">Acerca de</a></footer>
</body></html>"""


def build(hoy=None):
    if OUT.exists():
        shutil.rmtree(OUT)
    (OUT / "assets").mkdir(parents=True)
    for f in (ROOT / "assets").iterdir():
        shutil.copy(f, OUT / "assets" / f.name)
    for f in (ROOT / "static").glob("*"):  # archivos sueltos a la raíz (verificaciones, etc.)
        shutil.copy(f, OUT / f.name)
    hoy = hoy or datetime.datetime.now(datetime.timezone(datetime.timedelta(hours=-3))).date()  # hora argentina
    today = hoy.isoformat()
    # Marcadores de fecha: el cron horario los renueva solo. NO usarlos en páginas con valores fijos (monotributo, indemnización).
    fechas = {"{{ANIO}}": str(hoy.year), "{{SAC_MES}}": "junio" if hoy.month <= 6 else "diciembre"}
    urls = []
    nav_items = NAV + ([("planilla/", "Planilla")] if PRODUCT_URL else [])
    for src in sorted((ROOT / "src").glob("*.html")):
        raw = src.read_text(encoding="utf-8")
        for k, v in fechas.items():
            raw = raw.replace(k, v)
        m = re.match(r"<!--META\s*(\{.*?\})\s*-->\s*", raw, re.S)
        meta, body = json.loads(m.group(1)), raw[m.end():]
        if meta.get("draft") and not PRODUCT_URL:
            continue
        body = body.replace("{{PRODUCT_URL}}", PRODUCT_URL)
        path = meta["path"]  # "" para index, "slug/" para el resto
        p = "../" * path.count("/")
        canon = BASE + path
        ld = [{"@context": "https://schema.org", "@type": "WebApplication", "name": meta["title"],
               "url": canon, "applicationCategory": "FinanceApplication", "operatingSystem": "Web",
               "inLanguage": "es-AR", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "ARS"}}]
        faq_html = ""
        if meta.get("faq"):
            ld.append({"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
                {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in meta["faq"]]})
            faq_html = "<h2>Preguntas frecuentes</h2>" + "".join(
                f"<details><summary>{html.escape(q)}</summary><p>{a}</p></details>" for q, a in meta["faq"])
        ld_html = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
        nav = "".join(f'<a href="{p}{u}">{t}</a>' for u, t in nav_items)
        if PRODUCT_URL and path not in ("", "planilla/", "acerca/"):
            body += (f'<div class="card promo"><b>¿Llevás tus gastos en pesos y dólares?</b> La <a href="{p}planilla/">Planilla Bimoneda AR</a> '
                     'para Google Sheets convierte cada movimiento con la cotización del día (oficial, blue, MEP, CCL) y ajusta por inflación. '
                     f'<a href="{p}planilla/">Ver la planilla →</a></div>')
        page = TPL.format(title=html.escape(meta["title"]), desc=html.escape(meta["desc"]), canon=canon, p=p,
                          ld=ld_html, site=SITE, nav=nav, body=body, faq=faq_html, upd=today)
        dest = OUT / path / "index.html"
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_text(page, encoding="utf-8")
        urls.append(canon)
    sm = "".join(f"<url><loc>{u}</loc><lastmod>{today}</lastmod></url>" for u in urls)
    (OUT / "sitemap.xml").write_text(
        f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>')
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nSitemap: {BASE}sitemap.xml\n")
    (OUT / ".nojekyll").write_text("")
    print(f"{len(urls)} páginas -> {OUT}")


if __name__ == "__main__":
    build()
