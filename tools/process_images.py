#!/usr/bin/env python3
"""Converte as imagens originais (PNG/WebP) em WebP otimizados com nomes de SEO.

Uso:  python3 tools/process_images.py /caminho/para/originais
Requer: Pillow (pip install pillow). Não faz parte do site publicado.

Originais esperados na pasta:
  01-amarelo-gema.png ... 31-vermelho-dark.png  (embalagens das 31 cores)
  1.webp ... 7.webp                              (banners e fotos do produto)
"""
import glob
import json
import os
import sys

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SRC = sys.argv[1] if len(sys.argv) > 1 else os.path.join(ROOT, "..", "tintaparamadeira-originais")
IMG = os.path.join(ROOT, "assets", "images")


def save(im, path, width, q=78):
    im = im.convert("RGB")
    if im.width > width:
        h = round(im.height * width / im.width)
        im = im.resize((width, h), Image.LANCZOS)
    im.save(path, "WEBP", quality=q, method=6)
    return os.path.getsize(path)


def main():
    cores = json.load(open(os.path.join(ROOT, "tools", "cores.json"), encoding="utf-8"))
    report = []
    for c in cores:
        src = glob.glob(os.path.join(SRC, f"{c['n']:02d}-*.png"))[0]
        im = Image.open(src)
        base = os.path.join(IMG, "cores", c["slug"])
        report.append((c["slug"] + ".webp", save(im, base + ".webp", 1000, 76)))     # ampliação
        report.append((c["slug"] + "-560.webp", save(im, base + "-560.webp", 560, 74)))  # vitrine
        report.append((c["slug"] + "-96.webp", save(im, base + "-96.webp", 96, 70)))    # miniatura

    fotos = {
        "7.webp": ("produto", "tinta-para-madeira-1l-com-rolinho-ambiente", [480, 760, 1100], 72),
        "6.webp": ("produto", "tinta-para-madeira-branca-1l-com-rolinho-de-5cm", [480, 800], 76),
        "1.webp": ("banners", "tinta-para-madeira-renove-seus-moveis", [480, 800], 72),
        "2.webp": ("banners", "tinta-para-porta-de-madeira-aplicacao-direta", [480, 800], 72),
        "3.webp": ("banners", "tinta-para-madeira-branca-qualidade-para-renovar", [480, 800], 72),
        "4.webp": ("banners", "tinta-para-madeira-branca-novo-visual", [480, 800], 72),
        "5.webp": ("banners", "como-pintar-madeira-prepare-para-pintar", [480, 800], 72),
    }
    for f, (pasta, nome, larguras, q) in fotos.items():
        im = Image.open(os.path.join(SRC, f))
        for w in larguras:
            p = os.path.join(IMG, pasta, f"{nome}-{w}.webp")
            report.append((os.path.basename(p), save(im, p, w, q)))

    # Imagem de compartilhamento (Open Graph) 1200x630 em JPEG para máxima compatibilidade
    im = Image.open(os.path.join(SRC, "7.webp")).convert("RGB")
    top = int(im.height * 0.20)
    crop = im.crop((0, top, im.width, top + round(im.width * 630 / 1200))).resize((1200, 630), Image.LANCZOS)
    og = os.path.join(IMG, "banners", "tinta-para-madeira-og.jpg")
    crop.save(og, "JPEG", quality=80, optimize=True, progressive=True)
    report.append(("tinta-para-madeira-og.jpg", os.path.getsize(og)))

    # Logotipo da marca (PNG transparente, 760x164) -> 1x e 2x para o cabeçalho
    logo = next((os.path.join(SRC, f) for f in ("criando-cores-logo.png", "9.png", "8.png")
                 if os.path.exists(os.path.join(SRC, f))), None)
    if logo:
        im = Image.open(logo).convert("RGBA")
        for w in (168, 336):
            h = round(im.height * w / im.width)
            p = os.path.join(IMG, "produto", f"criando-cores-logo-{w}.webp")
            im.resize((w, h), Image.LANCZOS).save(p, "WEBP", quality=90, method=6)
            report.append((os.path.basename(p) + f" ({w}x{h})", os.path.getsize(p)))
        p = os.path.join(IMG, "produto", "criando-cores-logo.png")
        im.resize((336, round(im.height * 336 / im.width)), Image.LANCZOS).save(p, optimize=True)
        report.append(("criando-cores-logo.png", os.path.getsize(p)))

    for nome, tam in report:
        print(f"{tam/1024:7.1f} KB  {nome}")


if __name__ == "__main__":
    main()
