"""Artes originais do jogo (logo, capas, fundo e icone), baixadas do SteamGridDB na hora: o repositorio e publico e
nao leva arte de terceiros (regra 17 e item 18 do C:\\Dev\\_docs\\ports-steamdeck.md). Sem internet, o que der sai do
dump da propria pessoa (sce_sys/icon0.png e pic1.png).

Escolhidas e conferidas uma a uma em 2026-12-02 (SteamGridDB, jogo 5246744 "inFAMOUS Second Son"): logo oficial
empilhado e o de uma linha, a capa da caixa sem a faixa de plataforma, a horizontal sem faixa, o fundo do Delsin na
cidade sem logo e o emblema dos passaros do karma.

    python3 artes_jogo.py [pasta do jogo]    baixa pra ~/.local/share/infamous-ss-deck/arte-jogo
"""
from __future__ import annotations

import shutil
import sys
import urllib.request
from pathlib import Path

PASTA = Path.home() / ".local" / "share" / "infamous-ss-deck" / "arte-jogo"
CDN = "https://cdn2.steamgriddb.com/"
ARTES = {
    "logo.png": "logo/ac3870fcad1cfc367825cda0101eee62.png",        # 1106x832, oficial, empilhado
    "logo-linha.png": "logo/7f306704b558d9577d8c9059f208ab6e.png",  # 2200x592, oficial, numa linha
    "capa.png": "grid/aea734127833e3914f8d7cf156880228.png",        # 600x900, capa da caixa
    "horizontal.png": "grid/705e8444ad9c92e9a7589fb97515a9b6.png",  # 920x430
    "fundo.png": "hero/cb40bc0ed14724e6f54a1f4a557807bb.png",       # 3840x1240, sem logo
    "icone.png": "icon/6602386a04c95d8e5a1699fdc175077e.png",       # 1024x1024, emblema
}
# Do dump, quando nao deu pra baixar: o icone (512x512, com o logo) e o fundo do PS4 (1920x1080).
DO_DUMP = {"icone.png": "icon0.png", "capa.png": "icon0.png", "fundo.png": "pic1.png"}


def baixar(pasta: Path = PASTA, jogo: Path | None = None, timeout: float = 20.0) -> dict[str, Path]:
    """Garante as artes em `pasta` (o que ja existe fica). Devolve nome -> caminho das que existem no fim."""
    pasta.mkdir(parents=True, exist_ok=True)
    for nome, caminho in ARTES.items():
        alvo = pasta / nome
        if alvo.exists() and alvo.stat().st_size > 0:
            continue
        try:
            req = urllib.request.Request(CDN + caminho, headers={"User-Agent": "deckport-infamous-ss"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                dados = r.read()
            if dados[:8] != b"\x89PNG\r\n\x1a\n":
                raise ValueError("nao e PNG")
            tmp = alvo.with_suffix(".tmp")
            tmp.write_bytes(dados)
            tmp.replace(alvo)
        except Exception as e:  # sem internet ou link fora do ar: tenta o dump
            origem = jogo / "sce_sys" / DO_DUMP[nome] if jogo and nome in DO_DUMP else None
            if origem and origem.exists():
                shutil.copyfile(origem, alvo)
            else:
                print(f"arte {nome}: {e}", file=sys.stderr)
    return {nome: pasta / nome for nome in ARTES if (pasta / nome).exists()}


if __name__ == "__main__":
    feitas = baixar(jogo=Path(sys.argv[1]) if len(sys.argv) > 1 else None)
    print(f"{len(feitas)} artes em {PASTA}")
