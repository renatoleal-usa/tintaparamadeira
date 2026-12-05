#!/usr/bin/env python3
"""Gera os arquivos publicados do site Tinta para Madeira.

Uso:  python3 tools/build.py
Entrada:  src/style.css, src/script.js, tools/cores.json, tools/conteudo.py
Saída:    index.html, politica-de-privacidade.html, termos-de-uso.html, 404.html,
          css/style.min.css, js/script.min.js, sitemap.xml, robots.txt, _headers,
          favicon.svg, CNAME, .nojekyll

Minificação: usa o esbuild se estiver disponível (variável ESBUILD ou `npx esbuild`);
caso contrário, aplica um minificador simples embutido.
"""
import base64
import datetime
import hashlib
import html
import json
import os
import re
import shutil
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import conteudo as C  # noqa: E402

DOMAIN = "https://tintaparamadeira.com.br/"
SHOPEE = "https://s.shopee.com.br/8KrPfD5N2F"
ML = "https://meli.la/1nosRVy"
HOJE = datetime.date.today().isoformat()
CORES = json.load(open(os.path.join(ROOT, "tools", "cores.json"), encoding="utf-8"))
SITE_DESC = ("TINTA PARA MADEIRA à base de água, acabamento fosco e 31 cores. Renove móveis, portas e MDF "
             "com facilidade. Compre 1L e ganhe um rolinho de 5cm.")
TITLE = "TINTA PARA MADEIRA 1L | 31 Cores + Rolinho Grátis"
E = html.escape


# --------------------------------------------------------------------------- minificação
def esbuild_from_text(text, loader):
    exe = os.environ.get("ESBUILD")
    cmd = [exe] if exe else (["npx", "--no-install", "esbuild"] if shutil.which("npx") else None)
    if not cmd:
        return None
    try:
        r = subprocess.run(cmd + ["--minify", f"--loader={loader}", "--target=es2018,chrome80,safari13"],
                           input=text, capture_output=True, text=True, timeout=60)
        return r.stdout.strip() if r.returncode == 0 and r.stdout.strip() else None
    except Exception:
        return None


def min_css(src):
    out = esbuild_from_text(src, "css")
    if out:
        return out
    s = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    s = re.sub(r"\s+", " ", s)
    s = re.sub(r"\s*([{};,>])\s*", r"\1", s)
    s = re.sub(r":\s+", ":", s)
    return s.replace(";}", "}").strip()


def min_js(src):
    out = esbuild_from_text(src, "js")
    if out:
        return out
    s = re.sub(r"/\*.*?\*/", "", src, flags=re.S)
    s = re.sub(r"(?m)^\s*//.*$", "", s)
    return "\n".join(l.strip() for l in s.splitlines() if l.strip())


def min_html(s):
    """Remove indentação e quebras de linha sem alterar espaços significativos do texto."""
    linhas = [l.strip() for l in s.splitlines()]
    out = ""
    for l in linhas:
        if not l:
            continue
        if out and not (out.endswith(">") and l.startswith("<")):
            out += " "
        out += l
    return out


# --------------------------------------------------------------------------- componentes
def icon(name, label=None):
    a = f' role="img" aria-label="{E(label)}"' if label else ' aria-hidden="true"'
    return f'<svg class="i"{a}><use href="#i-{name}"/></svg>'


def btn(mkt, sec, texto=None, extra=""):
    if mkt == "shopee":
        t = texto or "Comprar na Shopee"
        return (f'<a class="btn btn--shopee{extra}" href="{SHOPEE}" target="_blank" rel="sponsored noopener noreferrer" '
                f'data-mkt="shopee">{icon("bag")}{t}</a>')
    t = texto or "Comprar no Mercado Livre"
    return (f'<a class="btn btn--ml{extra}" href="{ML}" target="_blank" rel="sponsored noopener noreferrer" '
            f'data-mkt="mercado_livre">{icon("cart")}{t}</a>')


def btns(sec, ts=None, tm=None, extra="", cls="btns"):
    return f'<div class="{cls}" data-sec="{sec}">{btn("shopee", sec, ts, extra)}{btn("ml", sec, tm, extra)}</div>'


def img(src, w, h, alt, srcset=None, sizes=None, lazy=True, extra=""):
    s = f'<img src="{src}" width="{w}" height="{h}" alt="{E(alt)}"'
    if srcset:
        s += f' srcset="{srcset}" sizes="{sizes}"'
    s += ' loading="lazy" decoding="async"' if lazy else ' fetchpriority="high" decoding="async"'
    return s + extra + ">"


def banner(nome, alt, sizes="(min-width: 960px) 540px, calc(100vw - 40px)", pasta="banners"):
    b = f"assets/images/{pasta}/{nome}"
    return img(f"{b}-800.webp", 800, 800, alt, f"{b}-480.webp 480w, {b}-800.webp 800w", sizes)


def cor(nome):
    return next(c for c in CORES if c["nome"] == nome)


def sw_class(c):
    return f"c{c['n']}"


SPRITE = """<svg class="sr-only" width="0" height="0" aria-hidden="true" focusable="false"><defs>
<symbol id="i-drop" viewBox="0 0 24 24"><path d="M12 3s6 6.5 6 11a6 6 0 0 1-12 0c0-4.5 6-11 6-11z"/></symbol>
<symbol id="i-palette" viewBox="0 0 24 24"><path d="M12 3a9 9 0 1 0 0 18c1.1 0 1.6-.8 1.6-1.6 0-1.1-.9-1.4-.9-2.4 0-.9.7-1.5 1.6-1.5H17a4 4 0 0 0 4-4c0-4.7-4-8.5-9-8.5z"/><circle cx="7.5" cy="11" r="1.2"/><circle cx="10.5" cy="7" r="1.2"/><circle cx="15" cy="7.5" r="1.2"/></symbol>
<symbol id="i-matte" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8"/><path d="M12 4a8 8 0 0 0 0 16z" fill="currentColor"/></symbol>
<symbol id="i-layers" viewBox="0 0 24 24"><path d="M12 3l9 5-9 5-9-5 9-5z"/><path d="M3 12.5l9 5 9-5M3 17l9 5 9-5"/></symbol>
<symbol id="i-roller" viewBox="0 0 24 24"><rect x="3" y="3" width="15" height="6" rx="1.5"/><path d="M18 6h2.5v5H11v3"/><rect x="9.5" y="14" width="3" height="7" rx="1"/></symbol>
<symbol id="i-gift" viewBox="0 0 24 24"><rect x="3" y="8" width="18" height="4" rx="1"/><path d="M5 12v9h14v-9M12 8v13M12 8S10.5 3 8 3.5 7 8 12 8zm0 0s1.5-5 4-4.5S17 8 12 8z"/></symbol>
<symbol id="i-shield" viewBox="0 0 24 24"><path d="M12 3l7 3v5c0 4.5-3 8.5-7 10-4-1.5-7-5.5-7-10V6l7-3z"/><path d="M9 12l2 2 4-4"/></symbol>
<symbol id="i-leaf" viewBox="0 0 24 24"><path d="M5 19c0-8 5-14 15-15-1 10-7 15-15 15z"/><path d="M5 19c3-4 6-7 10-9"/></symbol>
<symbol id="i-spark" viewBox="0 0 24 24"><path d="M12 3v4M12 17v4M3 12h4M17 12h4M6 6l2.5 2.5M15.5 15.5L18 18M6 18l2.5-2.5M15.5 8.5L18 6"/></symbol>
<symbol id="i-coin" viewBox="0 0 24 24"><circle cx="12" cy="12" r="8.5"/><path d="M14.5 9.5c-.5-1-1.5-1.5-2.5-1.5-1.4 0-2.5.8-2.5 2s1.2 1.6 2.5 2 2.5.8 2.5 2-1.1 2-2.5 2c-1 0-2-.5-2.5-1.5M12 6.5V8M12 16v1.5"/></symbol>
<symbol id="i-door" viewBox="0 0 24 24"><rect x="6" y="3" width="12" height="18" rx="1"/><path d="M3 21h18"/><rect x="8.5" y="5.5" width="7" height="6" rx=".5"/><rect x="8.5" y="13.5" width="7" height="5" rx=".5"/></symbol>
<symbol id="i-wardrobe" viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="16" rx="1"/><path d="M12 3v16M10 9v3M14 9v3M6 19v2M18 19v2"/></symbol>
<symbol id="i-cabinet" viewBox="0 0 24 24"><rect x="3" y="4" width="18" height="7" rx="1"/><rect x="3" y="13" width="18" height="7" rx="1"/><path d="M12 4v7M9 16.5h6M10.5 7.5h0M13.5 7.5h0"/></symbol>
<symbol id="i-table" viewBox="0 0 24 24"><path d="M3 8h18M5 8v12M19 8v12M5 13h14"/></symbol>
<symbol id="i-chair" viewBox="0 0 24 24"><path d="M7 3h10v10H7zM5 13h14M7 13v8M17 13v8M7 17h10"/></symbol>
<symbol id="i-drawers" viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="14" rx="1"/><path d="M4 8.7h16M4 13.3h16M11 6.3h2M11 11h2M11 15.6h2M6 18v2M18 18v2"/></symbol>
<symbol id="i-night" viewBox="0 0 24 24"><rect x="5" y="9" width="14" height="10" rx="1"/><path d="M5 14h14M11 11.5h2M11 16.5h2M7 19v2M17 19v2M10 9V7h4v2M9 4h6l-1 3h-4z"/></symbol>
<symbol id="i-shelf" viewBox="0 0 24 24"><rect x="4" y="3" width="16" height="18" rx="1"/><path d="M4 9h16M4 15h16M7 4v5M9 4v5M14 10v5M16.5 16v5"/></symbol>
<symbol id="i-wall" viewBox="0 0 24 24"><path d="M3 9h18M3 16h18M6 9v3M18 9v3M6 16v3M18 16v3M7 9V5h2.5v4M14 16v-5h2.5v5"/></symbol>
<symbol id="i-side" viewBox="0 0 24 24"><rect x="3" y="7" width="18" height="9" rx="1"/><path d="M9 7v9M15 7v9M5 16v4M19 16v4"/></symbol>
<symbol id="i-bed" viewBox="0 0 24 24"><path d="M3 20v-8h18v8M3 17h18M5 12V5h14v7M8 12v-2h3v2M13 12v-2h3v2"/></symbol>
<symbol id="i-mdf" viewBox="0 0 24 24"><path d="M3 8l9-4 9 4-9 4-9-4z"/><path d="M3 8v4l9 4 9-4V8M12 12v4"/></symbol>
<symbol id="i-frame" viewBox="0 0 24 24"><rect x="4" y="4" width="16" height="16" rx="1"/><path d="M7 17l4-5 3 3 2-2 2 4"/><circle cx="15.5" cy="8.5" r="1.3"/></symbol>
<symbol id="i-bag" viewBox="0 0 24 24"><path d="M5 8h14l-1 13H6L5 8z"/><path d="M9 8V6a3 3 0 0 1 6 0v2"/></symbol>
<symbol id="i-cart" viewBox="0 0 24 24"><path d="M3 4h2l2.4 11h10.2L20 8H6.2"/><circle cx="9" cy="19.5" r="1.4"/><circle cx="17" cy="19.5" r="1.4"/></symbol>
<symbol id="i-zoom" viewBox="0 0 24 24"><circle cx="11" cy="11" r="6.5"/><path d="M16 16l4.5 4.5M11 8v6M8 11h6"/></symbol>
<symbol id="i-menu" viewBox="0 0 24 24"><path d="M4 7h16M4 12h16M4 17h16"/></symbol>
<symbol id="i-x" viewBox="0 0 24 24"><path d="M6 6l12 12M18 6L6 18"/></symbol>
<symbol id="i-arrows" viewBox="0 0 24 24"><path d="M9 7l-5 5 5 5M15 7l5 5-5 5"/></symbol>
<symbol id="i-recycle" viewBox="0 0 24 24"><path d="M4 12a8 8 0 0 1 14-5.3M20 12a8 8 0 0 1-14 5.3"/><path d="M18 3v4h-4M6 21v-4h4"/></symbol>
</defs></svg>"""

LOGO_SVG = ('<svg viewBox="0 0 64 64" aria-hidden="true"><rect width="64" height="64" rx="16" fill="#2a2724"/>'
            '<rect x="12" y="14" width="32" height="13" rx="4" fill="#f3eee6"/><path d="M44 20.5h6v12H30v7" '
            'fill="none" stroke="#f3eee6" stroke-width="3.5" stroke-linejoin="round"/><rect x="26.5" y="38" width="7" '
            'height="14" rx="2.5" fill="#c9a54b"/><circle cx="18" cy="20.5" r="2.6" fill="#a8472a"/><circle cx="26" '
            'cy="20.5" r="2.6" fill="#6f8a6b"/><circle cx="34" cy="20.5" r="2.6" fill="#feb701"/></svg>')

FAVICON = LOGO_SVG.replace('<svg viewBox', '<svg xmlns="http://www.w3.org/2000/svg" viewBox').replace(' aria-hidden="true"', "")

NAV = [("#inicio", "Início"), ("#beneficios", "Benefícios"), ("#onde-aplicar", "Onde aplicar"), ("#cores", "Cores"),
       ("#antes-e-depois", "Antes e depois"), ("#como-aplicar", "Como aplicar"), ("#duvidas", "Dúvidas")]


def header(home=True):
    pre = "" if home else "/"
    links = "".join(f'<li><a href="{pre}{h}">{t}</a></li>' for h, t in NAV)
    return f"""<a class="skip" href="#conteudo">Pular para o conteúdo</a>
<header class="hdr">
<div class="wrap hdr__in">
<a class="logo" href="{pre or './'}"><img class="logo__cc" src="{pre}assets/images/produto/criando-cores-logo-168.webp" srcset="{pre}assets/images/produto/criando-cores-logo-168.webp 1x, {pre}assets/images/produto/criando-cores-logo-336.webp 2x" width="168" height="36" alt="Criando Cores" decoding="async"><span class="logo__txt">Tinta para Madeira<small>Site oficial · 31 cores</small></span></a>
<button class="nav-tg" type="button" aria-expanded="false" aria-controls="menu" aria-label="Abrir menu">{icon("menu")}</button>
<nav class="nav" id="menu" aria-label="Navegação principal">
<ul>{links}<li><a class="nav__buy" href="{pre}#comprar">Comprar</a></li></ul>
</nav>
</div>
</header>"""


def footer(home=True):
    pre = "" if home else "/"
    return f"""<footer class="ftr">
<div class="wrap">
<div class="ftr__grid">
<div>
<p><img class="ftr__logo" src="/assets/images/produto/criando-cores-logo-168.webp" srcset="/assets/images/produto/criando-cores-logo-168.webp 1x, /assets/images/produto/criando-cores-logo-336.webp 2x" width="168" height="36" alt="Criando Cores" loading="lazy" decoding="async"></p>
<p><strong>Tinta para Madeira</strong><br>tintaparamadeira.com.br</p>
<p>Site oficial da Tinta para Madeira Criando Cores: 1 litro, à base de água, acabamento fosco, 31 cores e rolinho de espuma de 5cm de brinde.</p>
</div>
<div>
<p><strong>Navegação</strong></p>
<ul>
<li><a href="{pre}#cores">As 31 cores</a></li>
<li><a href="{pre}#como-aplicar">Como aplicar</a></li>
<li><a href="{pre}#duvidas">Perguntas frequentes</a></li>
<li><a href="{pre}#comprar">Onde comprar</a></li>
</ul>
</div>
<div>
<p><strong>Informações</strong></p>
<ul>
<li><a href="/politica-de-privacidade.html">Política de Privacidade</a></li>
<li><a href="/termos-de-uso.html">Termos de Uso</a></li>
<li><a href="{SHOPEE}" target="_blank" rel="sponsored noopener noreferrer" data-mkt="shopee">Shopee</a></li>
<li><a href="{ML}" target="_blank" rel="sponsored noopener noreferrer" data-mkt="mercado_livre">Mercado Livre</a></li>
</ul>
</div>
</div>
<div class="ftr__disc" data-sec="rodape">
<p><strong>Transparência comercial:</strong> Os botões de compra levam aos anúncios da Tinta para Madeira na Shopee e no Mercado Livre por meio de links comerciais rastreáveis. Preços, estoque, condições de pagamento, entrega e políticas de devolução são definidos por cada marketplace.</p>
<p>Este é o site oficial da Tinta para Madeira da Criando Cores. As compras são concluídas com segurança na Shopee ou no Mercado Livre. As cores exibidas na tela são aproximadas.</p>
<p>© <span id="ano">{datetime.date.today().year}</span> Criando Cores · Tinta para Madeira · tintaparamadeira.com.br. Todos os direitos reservados.</p>
</div>
</div>
</footer>"""


def head(title, desc, path, css_inline=None, css_href=None, robots="index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1", jsonld=None, og_type="website"):
    url = DOMAIN + path
    og_img = DOMAIN + "assets/images/banners/tinta-para-madeira-og.jpg"
    style = f"<style>{css_inline}</style>" if css_inline else f'<link rel="stylesheet" href="{css_href}">'
    ld = f'<script type="application/ld+json">{jsonld}</script>' if jsonld else ""
    return f"""<!DOCTYPE html>
<html lang="pt-BR">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{robots}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#faf7f2">
<meta name="format-detection" content="telephone=no">
<link rel="icon" href="/favicon.svg" type="image/svg+xml">
<meta property="og:locale" content="pt_BR">
<meta property="og:type" content="{og_type}">
<meta property="og:site_name" content="Tinta para Madeira | Criando Cores">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{og_img}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="Embalagem de 1 litro da Tinta para Madeira Criando Cores com rolinho de espuma em uma sala com piso de madeira">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{E(title)}">
<meta name="twitter:description" content="{E(desc)}">
<meta name="twitter:image" content="{og_img}">
<meta name="twitter:image:alt" content="Tinta para Madeira Criando Cores 1L com rolinho de espuma de 5cm">
{style}
{ld}
</head>"""


# --------------------------------------------------------------------------- JSON-LD
def jsonld():
    main_img = DOMAIN + "assets/images/produto/tinta-para-madeira-1l-com-rolinho-ambiente-1100.webp"
    brand = {"@type": "Brand", "name": "Criando Cores", "logo": DOMAIN + "assets/images/produto/criando-cores-logo.png"}
    desc = ("Tinta para madeira à base de água, com acabamento fosco e alta cobertura, em embalagem de 1 litro. "
            "Indicada para renovar móveis, portas e superfícies de MDF. Disponível em 31 cores e acompanha um "
            "rolinho de espuma de 5cm de brinde.")
    variantes = [{
        "@type": "Product",
        "@id": f"{DOMAIN}#cor-{c['slug']}",
        "name": f"Tinta para Madeira Criando Cores 1L – {c['nome']}",
        "color": c["nome"],
        "image": f"{DOMAIN}assets/images/cores/{c['slug']}.webp",
        "brand": brand,
        "url": f"{DOMAIN}#cores",
    } for c in CORES]
    grafo = [
        {"@type": "Organization", "@id": DOMAIN + "#organizacao", "name": "Criando Cores", "url": DOMAIN,
         "logo": {"@type": "ImageObject", "url": DOMAIN + "assets/images/produto/criando-cores-logo.png",
                  "width": 336, "height": 73}},
        {"@type": "WebSite", "@id": DOMAIN + "#website", "url": DOMAIN, "name": "Tinta para Madeira | Criando Cores",
         "inLanguage": "pt-BR", "publisher": {"@id": DOMAIN + "#organizacao"}},
        {"@type": "WebPage", "@id": DOMAIN + "#webpage", "url": DOMAIN, "name": TITLE, "description": SITE_DESC,
         "inLanguage": "pt-BR", "isPartOf": {"@id": DOMAIN + "#website"}, "publisher": {"@id": DOMAIN + "#organizacao"},
         "primaryImageOfPage": {"@id": DOMAIN + "#imagem-principal"},
         "about": {"@id": DOMAIN + "#produto"}, "dateModified": HOJE},
        {"@type": "ImageObject", "@id": DOMAIN + "#imagem-principal", "url": main_img, "contentUrl": main_img,
         "width": 1100, "height": 1100,
         "caption": "Tinta para Madeira Criando Cores 1L com rolinho de espuma de 5cm"},
        {"@type": "ProductGroup", "@id": DOMAIN + "#produto", "name": "Tinta para Madeira Criando Cores 1L",
         "description": desc, "brand": brand, "url": DOMAIN, "image": [main_img],
         "productGroupID": "tinta-para-madeira-criando-cores-1l", "manufacturer": {"@id": DOMAIN + "#organizacao"}, "variesBy": ["https://schema.org/color"],
         "material": "Tinta à base de água",
         "additionalProperty": [
             {"@type": "PropertyValue", "name": "Volume", "value": "1 litro"},
             {"@type": "PropertyValue", "name": "Acabamento", "value": "Fosco"},
             {"@type": "PropertyValue", "name": "Base", "value": "Água"},
             {"@type": "PropertyValue", "name": "Brinde", "value": "Rolinho de espuma de 5cm"}],
         "hasVariant": variantes},
        {"@type": "FAQPage", "@id": DOMAIN + "#faq", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": strip_tags(a)}}
            for q, a in C.FAQ]},
    ]
    return json.dumps({"@context": "https://schema.org", "@graph": grafo}, ensure_ascii=False, separators=(",", ":"))


def strip_tags(s):
    return re.sub(r"\s+", " ", re.sub(r"<[^>]+>", "", s)).strip()


# --------------------------------------------------------------------------- páginas
def index(css):
    ctx = dict(
        btns=btns, img=img, banner=banner, icon=icon, cor=cor, CORES=CORES, sw_class=sw_class, E=E,
    )
    body = C.corpo(ctx)
    return (head(TITLE, SITE_DESC, "", css_inline=css, jsonld=jsonld()) + "\n<body>\n" + SPRITE + header() +
            body + footer() + C.mbar(btn) + '\n<script src="/js/script.min.js?v=@@JSV@@" defer></script>\n</body>\n</html>')


def pagina(path, title, desc, h1, html_body, robots=None):
    kw = {"robots": robots} if robots else {}
    return (head(title, desc, path, css_href="/css/style.min.css?v=@@CSSV@@", **kw) + "\n<body>\n" + SPRITE +
            header(home=False) + f'<main id="conteudo" class="sec"><div class="wrap doc"><h1>{h1}</h1>{html_body}'
            f'</div></main>' + footer(home=False) + '\n<script src="/js/script.min.js?v=@@JSV@@" defer></script>\n</body>\n</html>')


def write(rel, text):
    p = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(p), exist_ok=True)
    with open(p, "w", encoding="utf-8") as fh:
        fh.write(text)
    return len(text.encode())


def sitemap():
    imgs = [("assets/images/produto/tinta-para-madeira-1l-com-rolinho-ambiente-1100.webp"),
            ("assets/images/produto/tinta-para-madeira-branca-1l-com-rolinho-de-5cm-800.webp"),
            ("assets/images/banners/tinta-para-porta-de-madeira-aplicacao-direta-800.webp"),
            ("assets/images/banners/tinta-para-madeira-branca-novo-visual-800.webp")]
    imgs += [f"assets/images/cores/{c['slug']}.webp" for c in CORES]
    im = "".join(f"\n    <image:image><image:loc>{DOMAIN}{i}</image:loc></image:image>" for i in imgs)
    urls = [(DOMAIN, "1.0", im), (DOMAIN + "politica-de-privacidade.html", "0.2", ""),
            (DOMAIN + "termos-de-uso.html", "0.2", "")]
    body = "".join(f"\n  <url>\n    <loc>{u}</loc>\n    <lastmod>{HOJE}</lastmod>\n    <priority>{p}</priority>{x}\n  </url>"
                   for u, p, x in urls)
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9" '
            'xmlns:image="http://www.google.com/schemas/sitemap-image/1.1">' + body + "\n</urlset>\n")


def headers(style_hash):
    csp = ("default-src 'self'; img-src 'self' data:; style-src 'self' 'sha256-" + style_hash + "'; "
           "script-src 'self'; connect-src 'self'; font-src 'self'; object-src 'none'; base-uri 'self'; "
           "form-action 'none'; frame-ancestors 'none'; upgrade-insecure-requests")
    return f"""# Cloudflare Pages — cabeçalhos de segurança e cache (gerado por tools/build.py)
/*
  Content-Security-Policy: {csp}
  Strict-Transport-Security: max-age=31536000; includeSubDomains
  X-Content-Type-Options: nosniff
  Referrer-Policy: strict-origin-when-cross-origin
  X-Frame-Options: DENY
  Permissions-Policy: camera=(), microphone=(), geolocation=(), payment=(), usb=(), interest-cohort=()
  Cross-Origin-Opener-Policy: same-origin

/
  Cache-Control: public, max-age=0, must-revalidate

/*.html
  Cache-Control: public, max-age=0, must-revalidate

/css/*
  Cache-Control: public, max-age=31536000, immutable

/js/*
  Cache-Control: public, max-age=31536000, immutable

/assets/*
  Cache-Control: public, max-age=2592000, stale-while-revalidate=86400

/favicon.svg
  Cache-Control: public, max-age=2592000

/sitemap.xml
  Cache-Control: public, max-age=3600

/robots.txt
  Cache-Control: public, max-age=3600
"""


def main():
    raw_css = open(os.path.join(ROOT, "src", "style.css"), encoding="utf-8").read()
    sw = "\n".join(f".c{c['n']}{{--c:{c['hex']}}}" for c in CORES)
    css = min_css(raw_css.replace("@@SWATCHES@@", sw))
    js = min_js(open(os.path.join(ROOT, "src", "script.js"), encoding="utf-8").read())
    cssv = hashlib.sha1(css.encode()).hexdigest()[:8]
    jsv = hashlib.sha1(js.encode()).hexdigest()[:8]
    style_hash = base64.b64encode(hashlib.sha256(css.encode()).digest()).decode()

    def fin(s):
        return min_html(s).replace("@@JSV@@", jsv).replace("@@CSSV@@", cssv)

    tam = {}
    tam["css/style.min.css"] = write("css/style.min.css", css + "\n")
    tam["js/script.min.js"] = write("js/script.min.js", js + "\n")
    tam["index.html"] = write("index.html", fin(index(css)) + "\n")
    tam["politica-de-privacidade.html"] = write("politica-de-privacidade.html", fin(pagina(
        "politica-de-privacidade.html", "Política de Privacidade | Tinta para Madeira",
        "Saiba como o site tintaparamadeira.com.br trata dados de navegação, links comerciais e cookies.",
        "Política de Privacidade", C.PRIVACIDADE.replace("@@DATA@@", datetime.date.today().strftime("%d/%m/%Y")))))
    tam["termos-de-uso.html"] = write("termos-de-uso.html", fin(pagina(
        "termos-de-uso.html", "Termos de Uso | Tinta para Madeira",
        "Condições de uso do site tintaparamadeira.com.br, informações sobre produtos e links comerciais.",
        "Termos de Uso", C.TERMOS.replace("@@DATA@@", datetime.date.today().strftime("%d/%m/%Y")))))
    tam["404.html"] = write("404.html", fin(pagina(
        "404.html", "Página não encontrada | Tinta para Madeira",
        "A página que você procura não existe. Conheça a Tinta para Madeira em 31 cores.",
        "Página não encontrada", C.NAO_ENCONTRADA, robots="noindex, follow")))
    tam["sitemap.xml"] = write("sitemap.xml", sitemap())
    tam["robots.txt"] = write("robots.txt", "User-agent: *\nAllow: /\n\nSitemap: https://tintaparamadeira.com.br/sitemap.xml\n")
    tam["_headers"] = write("_headers", headers(style_hash))
    tam["favicon.svg"] = write("favicon.svg", FAVICON + "\n")
    write("CNAME", "tintaparamadeira.com.br\n")
    write(".nojekyll", "")
    for k, v in tam.items():
        print(f"{v/1024:7.1f} KB  {k}")
    print("CSP style hash: sha256-" + style_hash)


if __name__ == "__main__":
    main()
