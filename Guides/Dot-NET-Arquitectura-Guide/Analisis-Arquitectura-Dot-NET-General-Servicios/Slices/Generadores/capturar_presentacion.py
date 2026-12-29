#!/usr/bin/env python3
"""Captura cada lámina de la presentación (deck.json, deck.css y slides/*.html) en un PNG de 1920 x 1080.

Uso: capturar_presentacion.py <carpeta-project> <carpeta-de-salida> [id ...]
Cada PNG se llama NN-<id>.png, con NN el lugar de la lámina en el orden del índice. Necesita chromium en el PATH.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path


def pagina(deck, css, seccion):
    enlaces = "".join(f'<link rel="stylesheet" href="{f["href"]}">' for f in deck.get("faces", {}).values() if f.get("href"))
    return ("<!doctype html><html lang=\"es\"><head><meta charset=\"utf-8\">" + enlaces +
            "<style>" + css + "\nhtml,body{margin:0;padding:0;width:1920px;height:1080px;overflow:hidden}"
            "section{width:1920px;height:1080px;overflow:hidden}aside{display:none}</style></head><body>" +
            seccion + "</body></html>")


def main():
    proyecto, salida = Path(sys.argv[1]), Path(sys.argv[2])
    pedidos = set(sys.argv[3:])
    deck = json.loads((proyecto / "deck.json").read_text(encoding="utf-8"))
    css = (proyecto / "deck.css").read_text(encoding="utf-8")
    salida.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for n, ident in enumerate(deck["order"], 1):
            if pedidos and ident not in pedidos:
                continue
            html = Path(tmp) / f"{ident}.html"
            html.write_text(pagina(deck, css, (proyecto / "slides" / f"{ident}.html").read_text(encoding="utf-8")), encoding="utf-8")
            png = salida / f"{n:02d}-{ident}.png"
            subprocess.run(["chromium", "--headless=new", "--disable-gpu", "--hide-scrollbars", "--force-device-scale-factor=1",
                            "--window-size=1920,1080", "--virtual-time-budget=8000", f"--screenshot={png}", html.as_uri()],
                           check=True, capture_output=True)
            print(png.name)


if __name__ == "__main__":
    main()
