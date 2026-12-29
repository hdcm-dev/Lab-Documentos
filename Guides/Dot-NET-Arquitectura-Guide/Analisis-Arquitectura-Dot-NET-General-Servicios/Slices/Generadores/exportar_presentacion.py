#!/usr/bin/env python3
"""Arma el PDF y el PowerPoint de la presentación.

Uso: exportar_presentacion.py <carpeta-project> <salida.pdf> [<carpeta-de-capturas> <salida.pptx>]
- El PDF sale de las páginas HTML con chromium: texto seleccionable, una lámina por página de 1920 x 1080 px.
- El PowerPoint sale de las capturas (NN-<id>.png): una imagen por lámina, idéntica a la captura, con LibreOffice
  (soffice). No se convierte el PDF porque LibreOffice no tiene las fuentes de la presentación y los textos se pisan.
  La versión con texto editable sale de la herramienta de presentaciones, desde Compartir › Exportar.
- Cada llamada usa perfiles propios de chromium y de LibreOffice, así que varias exportaciones pueden correr a la vez.
"""
import json
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

from fuentes_locales import cabecera_de_fuentes


def pdf(proyecto, salida):
    deck = json.loads((proyecto / "deck.json").read_text(encoding="utf-8"))
    css = (proyecto / "deck.css").read_text(encoding="utf-8")
    enlaces = cabecera_de_fuentes(deck)
    cuerpo = "".join((proyecto / "slides" / f"{i}.html").read_text(encoding="utf-8") for i in deck["order"])
    pagina = ("<!doctype html><html lang=\"es\"><head><meta charset=\"utf-8\"><title>" + deck["title"] + "</title>" + enlaces +
              "<style>" + css + "\n@page{size:1920px 1080px;margin:0}html,body{margin:0;padding:0}"
              "section{width:1920px;height:1080px;overflow:hidden;break-after:page;page-break-after:always}"
              "aside{display:none}</style></head><body>" + cuerpo + "</body></html>")
    with tempfile.TemporaryDirectory() as tmp:
        html = Path(tmp) / "presentacion.html"
        html.write_text(pagina, encoding="utf-8")
        subprocess.run(["chromium", "--headless=new", "--disable-gpu", "--no-pdf-header-footer", "--virtual-time-budget=15000",
                        f"--user-data-dir={Path(tmp) / 'perfil-chromium'}", f"--print-to-pdf={salida}", html.as_uri()],
                       check=True, capture_output=True, timeout=300)
    print(salida)


def pptx(proyecto, capturas, salida):
    from PIL import Image
    deck = json.loads((proyecto / "deck.json").read_text(encoding="utf-8"))
    pngs = [capturas / f"{n:02d}-{i}.png" for n, i in enumerate(deck["order"], 1)]
    with tempfile.TemporaryDirectory() as tmp:
        intermedio = Path(tmp) / (salida.stem + ".pdf")
        imgs = [Image.open(p).convert("RGB") for p in pngs]
        imgs[0].save(intermedio, save_all=True, append_images=imgs[1:], resolution=96)
        subprocess.run(["soffice", f"-env:UserInstallation={(Path(tmp) / 'perfil-lo').as_uri()}", "--headless",
                        "--infilter=impress_pdf_import", "--convert-to", "pptx", "--outdir", tmp, str(intermedio)],
                       check=True, capture_output=True, timeout=300)
        shutil.copyfile(Path(tmp) / (salida.stem + ".pptx"), salida)
    print(salida)


def main():
    proyecto = Path(sys.argv[1])
    pdf(proyecto, Path(sys.argv[2]).resolve())
    if len(sys.argv) > 4:
        pptx(proyecto, Path(sys.argv[3]), Path(sys.argv[4]).resolve())


if __name__ == "__main__":
    main()
