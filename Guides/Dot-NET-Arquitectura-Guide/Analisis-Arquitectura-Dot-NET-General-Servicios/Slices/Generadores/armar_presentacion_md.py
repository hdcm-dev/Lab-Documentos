#!/usr/bin/env python3
"""Escribe Presentacion-Capitulo-N.md: cada lámina capturada, en orden, con su comentario (las notas del orador de la lámina).

Uso: armar_presentacion_md.py <carpeta-project> <carpeta-de-capturas-relativa-al-md> <encabezado.md> <salida.md>
"""
import html
import json
import re
import sys
from pathlib import Path


def texto(fragmento):
    return re.sub(r"\s+", " ", html.unescape(re.sub(r"<[^>]+>", "", fragmento))).strip()


def main():
    proyecto, capturas, encabezado, salida = Path(sys.argv[1]), sys.argv[2], Path(sys.argv[3]), Path(sys.argv[4])
    deck = json.loads((proyecto / "deck.json").read_text(encoding="utf-8"))
    inicio = {v["start"]: v["description"] for v in deck["sections"].values()}
    partes = [encabezado.read_text(encoding="utf-8").rstrip() + "\n"]
    for n, ident in enumerate(deck["order"], 1):
        h = (proyecto / "slides" / f"{ident}.html").read_text(encoding="utf-8")
        if ident in inicio:
            partes.append(f"\n## {inicio[ident]}\n")
        titulo = re.search(r"<h[12][^>]*>(.*?)</h[12]>", h, re.S)
        rotulo = re.search(r'<div class="pie[^"]*"><p>(.*?)</p>', h, re.S)
        nota = re.search(r"<aside>(.*?)</aside>", h, re.S)
        t = texto(titulo.group(1)) if titulo else ident
        r = texto(rotulo.group(1)) if rotulo else ""
        partes.append(f"\n### {n}. {t}\n\n![{r or t}]({capturas}/{n:02d}-{ident}.png)\n")
        if r:
            partes.append(f"\n*{r}*\n")
        if nota:
            partes.append(f"\n{texto(nota.group(1))}\n")
    salida.write_text("".join(partes), encoding="utf-8")
    print(salida)


if __name__ == "__main__":
    main()
