#!/usr/bin/env python3
"""Captura cada lámina de una presentación (deck.json, deck.css y slides/*.html) en un PNG o un JPG.

Uso: capturar_presentacion.py <carpeta-project> <carpeta-de-salida> [id ...] [--escala=F] [--jpg]
- Cada archivo se llama NN-<id>.png, con NN el lugar de la lámina en el orden del índice.
- El tamaño sale de "size" en deck.json (por ejemplo "99:140"; sin "size", 16:9): el lado corto mide 1080.
- --escala multiplica la resolución (un póster A3 a 300 dpi: 99:140 con --escala=3.24857 da 3508 x 4961).
- --jpg guarda JPG de calidad 95 en lugar de PNG.
Necesita chromium en el PATH (y Pillow para --jpg). Cada llamada usa un perfil de chromium propio, así que varias
capturas pueden correr a la vez; una lámina que tarda más de 3 minutos corta la captura con un error.
"""
import json
import subprocess
import sys
import tempfile
from pathlib import Path

from fuentes_locales import cabecera_de_fuentes


def medidas(deck):
    w, h = (int(x) for x in deck.get("size", "16:9").split(":"))
    return (round(1080 * w / h), 1080) if w >= h else (1080, round(1080 * h / w))


def pagina(deck, css, seccion, ancho, alto):
    enlaces = cabecera_de_fuentes(deck)
    return ("<!doctype html><html lang=\"es\"><head><meta charset=\"utf-8\">" + enlaces +
            "<style>" + css + f"\nhtml,body{{margin:0;padding:0;width:{ancho}px;height:{alto}px;overflow:hidden}}"
            f"section{{width:{ancho}px;height:{alto}px;overflow:hidden}}aside{{display:none}}</style></head><body>" +
            seccion + "</body></html>")


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    opciones = dict(a[2:].split("=", 1) if "=" in a else (a[2:], "1") for a in sys.argv[1:] if a.startswith("--"))
    proyecto, salida = Path(args[0]), Path(args[1])
    pedidos = set(args[2:])
    escala = float(opciones.get("escala", "1"))
    deck = json.loads((proyecto / "deck.json").read_text(encoding="utf-8"))
    css = (proyecto / "deck.css").read_text(encoding="utf-8")
    ancho, alto = medidas(deck)
    salida.mkdir(parents=True, exist_ok=True)
    with tempfile.TemporaryDirectory() as tmp:
        for n, ident in enumerate(deck["order"], 1):
            if pedidos and ident not in pedidos:
                continue
            html = Path(tmp) / f"{ident}.html"
            html.write_text(pagina(deck, css, (proyecto / "slides" / f"{ident}.html").read_text(encoding="utf-8"), ancho, alto),
                            encoding="utf-8")
            png = Path(tmp) / f"{ident}.png" if "jpg" in opciones else salida / f"{n:02d}-{ident}.png"
            subprocess.run(["chromium", "--headless=new", "--disable-gpu", "--hide-scrollbars",
                            f"--force-device-scale-factor={escala}", f"--window-size={ancho},{alto}",
                            "--virtual-time-budget=8000", f"--user-data-dir={Path(tmp) / 'perfil-chromium'}",
                            f"--screenshot={png}", html.as_uri()],
                           check=True, capture_output=True, timeout=180)
            if "jpg" in opciones:
                from PIL import Image
                destino = salida / f"{n:02d}-{ident}.jpg"
                Image.open(png).convert("RGB").save(destino, quality=95)
                print(destino.name)
            else:
                print(png.name)


if __name__ == "__main__":
    main()
