"""Gera as imagens prontas do instalador (instalador/assets/). Roda no PC de desenvolvimento (precisa de Pillow); o
Deck so le os PNG (o Tk do SteamOS nao tem Pillow). Tela do Deck: 1280x800.

Desde 2026-12-02 (item 18 do ports-steamdeck) nada aqui leva arte do jogo nem tema de Steam Deck: o fundo e o logo
sao os originais, baixados na hora pelo instalador (instalador/artes_jogo.py). Daqui saem so as sombras que vao por
cima do fundo (sombra-*.png: a arte cobre a tela, o texto fica no escuro da esquerda e de baixo) e os cartoes de
selecao.

    python ferramentas/gerar_assets.py
"""
from pathlib import Path

from PIL import Image, ImageDraw

RAIZ = Path(__file__).resolve().parent.parent
SAIDA = RAIZ / "instalador" / "assets"
W, H = 1280, 800
ESC = (12, 12, 14)
AMARELO = (242, 183, 30, 255)


def sombra(escurece=0.0, esquerda=0.62):
    """Escuro na esquerda (o texto fica ali), em cima (os passos) e embaixo (o rodape)."""
    a = Image.new("L", (W, H), 0)
    px = a.load()
    for y in range(H):
        baixo = max(0.0, (y - H * 0.55) / (H * 0.45)) ** 1.3 * 0.85
        baixo = max(baixo, max(0.0, 1 - y / (H * 0.16)) * 0.75)  # faixa de cima: os passos (JOGO, LOCAL...)
        for x in range(W):
            lado = max(0.0, 1 - x / (W * esquerda)) ** 0.8
            v = max(baixo, lado * 0.94, escurece)
            px[x, y] = int(255 * min(1.0, v))
    img = Image.new("RGBA", (W, H), ESC + (0,))
    img.putalpha(a)
    return img


def card(w, h, sel):
    img = Image.new("RGBA", (w, h), (14, 15, 18, 215 if sel else 170))
    d = ImageDraw.Draw(img)
    if sel:
        d.rectangle([0, 0, w - 1, h - 1], outline=AMARELO, width=2)
        d.rectangle([0, 0, 5, h - 1], fill=AMARELO)
    return img


def main():
    SAIDA.mkdir(parents=True, exist_ok=True)
    for velho in list(SAIDA.glob("fundo-*.png")) + list(SAIDA.glob("logo-*.png")):
        velho.unlink()
    sombra().save(SAIDA / "sombra-inicio.png", optimize=True)
    sombra(0.15).save(SAIDA / "sombra-passos.png", optimize=True)
    sombra(0.3).save(SAIDA / "sombra-instalando.png", optimize=True)
    sombra(0.05, 0.55).save(SAIDA / "sombra-pronto.png", optimize=True)
    for w, h in [(700, 92), (340, 92), (700, 100), (520, 64)]:
        for sel in (False, True):
            card(w, h, sel).save(SAIDA / f"card-{w}x{h}{'-sel' if sel else ''}.png", optimize=True)
    print("assets em", SAIDA)


if __name__ == "__main__":
    main()
