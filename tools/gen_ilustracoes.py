#!/usr/bin/env python3
"""Gera ilustrações vetoriais (SVG) para o comparador de antes e depois.

ATENÇÃO: são ILUSTRAÇÕES digitais, não fotografias de aplicação real.
Substitua por fotos reais e autorizadas (mesmo móvel, mesmo enquadramento)
assim que estiverem disponíveis — ver README, seção "Imagens pendentes".
"""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "assets", "images", "antes-depois")
W, H = 800, 600
WOOD, WOOD_D, WOOD_L = "#9a6236", "#6e4122", "#b37a4c"


def grain(x, y, w, h, n=6):
    """Veios de madeira simples em um retângulo."""
    out = []
    for i in range(1, n + 1):
        yy = y + h * i / (n + 1)
        out.append(
            f'<path d="M{x+6} {yy:.0f}q{w*.25:.0f} -6 {w*.5:.0f} 0t{w*.5-12:.0f} 0" '
            f'stroke="{WOOD_D}" stroke-opacity=".45" stroke-width="2" fill="none"/>'
        )
    return "".join(out)


def room(wall="#efe6d8", floor="#c89a6a"):
    return (f'<rect width="{W}" height="{H}" fill="{wall}"/>'
            f'<rect y="470" width="{W}" height="130" fill="{floor}"/>'
            f'<rect y="462" width="{W}" height="10" fill="#fbf8f3"/>')


def plant(x, y):
    return (f'<rect x="{x-22}" y="{y-40}" width="44" height="40" rx="6" fill="#e9e2d6"/>'
            f'<path d="M{x} {y-40}c-30-20-40-55-20-70 8 20 14 40 20 70zm0 0c25-25 50-40 55-65-25 10-45 35-55 65zm0 0c-5-30 0-60 10-80 10 25 5 55-10 80z" fill="#6f8f6a"/>')


def comoda(fill, aged):
    s = room()
    x, y, w, h = 230, 230, 340, 232
    s += f'<rect x="{x+18}" y="{y+h}" width="18" height="22" fill="{WOOD_D if aged else fill}"/>'
    s += f'<rect x="{x+w-36}" y="{y+h}" width="18" height="22" fill="{WOOD_D if aged else fill}"/>'
    s += f'<rect x="{x-10}" y="{y-14}" width="{w+20}" height="18" rx="3" fill="{WOOD_L if aged else fill}"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'
    for i in range(3):
        dy = y + 14 + i * 72
        s += f'<rect x="{x+16}" y="{dy}" width="{w-32}" height="62" rx="3" fill="{fill}" stroke="#000" stroke-opacity=".18" stroke-width="3"/>'
        if aged:
            s += grain(x + 16, dy, w - 32, 62, 3)
        knob = "#5a3a1e" if aged else "#c9a54b"
        s += f'<circle cx="{x+w/2-50}" cy="{dy+31}" r="7" fill="{knob}"/><circle cx="{x+w/2+50}" cy="{dy+31}" r="7" fill="{knob}"/>'
    if aged:
        s += f'<path d="M{x+40} {y+30}l30 8M{x+260} {y+170}l26-6" stroke="#e0c29c" stroke-width="3" opacity=".7"/>'
    s += plant(x + 60, y - 14)
    return s


def porta(fill, aged):
    s = room(wall="#e8e0d2")
    x, y, w, h = 290, 70, 220, 400
    s += f'<rect x="{x-18}" y="{y-18}" width="{w+36}" height="{h+18}" fill="#fbf8f3" stroke="#000" stroke-opacity=".1"/>'
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}"/>'
    for (py, ph) in ((y + 24, 160), (y + 210, 166)):
        s += f'<rect x="{x+24}" y="{py}" width="{w-48}" height="{ph}" rx="2" fill="{fill}" stroke="#000" stroke-opacity=".2" stroke-width="4"/>'
        if aged:
            s += grain(x + 24, py, w - 48, ph, 7)
    knob = "#6b4a2b" if aged else "#c9a54b"
    s += f'<rect x="{x+w-44}" y="{y+200}" width="26" height="8" rx="4" fill="{knob}"/>'
    s += plant(160, 470)
    return s


def armario(fill, aged):
    s = room(wall="#ece4d6")
    x, y, w, h = 240, 110, 320, 352
    s += f'<rect x="{x}" y="{y}" width="{w}" height="{h}" fill="{fill}" stroke="#000" stroke-opacity=".15" stroke-width="3"/>'
    for dx in (0, w / 2):
        s += f'<rect x="{x+10+dx}" y="{y+10}" width="{w/2-20}" height="{h-20}" rx="2" fill="{fill}" stroke="#000" stroke-opacity=".2" stroke-width="3"/>'
        if aged:
            s += grain(x + 10 + dx, y + 10, w / 2 - 20, h - 20, 9)
    bar = "#5a3a1e" if aged else "#c9a54b"
    s += f'<rect x="{x+w/2-22}" y="{y+150}" width="6" height="56" rx="3" fill="{bar}"/><rect x="{x+w/2+16}" y="{y+150}" width="6" height="56" rx="3" fill="{bar}"/>'
    s += plant(x + w + 90, 470)
    return s


def svg(body, label):
    return (f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 {W} {H}" width="{W}" height="{H}" role="img">'
            f'<title>{label}</title>{body}</svg>')


PECAS = [
    ("tinta-para-madeira-comoda", comoda, "#3e534b", "cômoda", "Verde Oliva"),
    ("tinta-para-porta-de-madeira", porta, "#353638", "porta", "Grafite"),
    ("tinta-para-madeira-branca-armario", armario, "#f1f1f0", "armário", "Branco"),
]

if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    for slug, fn, cor, nome, nome_cor in PECAS:
        for fase, aged, f in (("antes", True, WOOD), ("depois", False, cor)):
            label = f"Ilustração: {nome} {'em madeira desgastada' if aged else 'pintada na cor ' + nome_cor}"
            path = os.path.join(OUT, f"{slug}-{fase}-ilustracao.svg")
            with open(path, "w", encoding="utf-8") as fh:
                fh.write(svg(fn(f, aged), label))
            print(os.path.getsize(path), path)
