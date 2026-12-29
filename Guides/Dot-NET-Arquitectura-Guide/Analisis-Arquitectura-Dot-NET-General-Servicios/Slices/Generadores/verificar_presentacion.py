#!/usr/bin/env python3
"""Verifica que el texto de cada lámina de la presentación salga del documento o del Anexo D. Sale con 1 si algo falla.

Uso: verificar_presentacion.py <carpeta-project> <documento.md> [<otro.md> ...] [<carpeta con *.def.json> ...]
- Toda cita entre «» tiene que estar textual en alguno de los documentos (FALLA si no).
- Cada fragmento de texto de contenido (los separados por « · » o «→») tiene que estar textual en los documentos o en
  las definiciones de los slices, que ya pasaron verificar_slices.py (AVISO si no, para revisar a mano: los títulos de
  las láminas nuevas son propios de la pieza).
No cuentan las notas del orador (<aside>), el pie, la leyenda, el ojo, los rótulos ni las marcas de destino de las vueltas.
"""
import html as html_mod
import json
import re
import sys
from html.parser import HTMLParser
from pathlib import Path

FUERA = {"ojo", "pie", "ley", "rot", "vuelta", "flecha", "a", "preg", "portada-ojo", "portada-pie"}
BLOQUES = {"p", "h1", "h2", "h3", "td", "th", "li"}


def normal(t):
    t = t.replace(" ", " ").replace(" ", " ")
    t = re.sub(r"<br\s*/?>", " ", t)
    t = t.replace("*", "").replace("`", "")
    return re.sub(r"\s+", " ", t).strip()


class Textos(HTMLParser):
    def __init__(self):
        super().__init__()
        self.pila, self.salida, self.actual = [], [], None

    def handle_starttag(self, tag, attrs):
        if tag == "br":
            if self.actual is not None:
                self.actual[1].append(" · ")
            return
        clases = set((dict(attrs).get("class") or "").split())
        fuera = bool(clases & FUERA) or tag == "aside" or (bool(self.pila) and self.pila[-1])
        self.pila.append(fuera)
        if tag in BLOQUES and not fuera and self.actual is None:
            self.actual = [tag, []]

    def handle_endtag(self, tag):
        if self.pila:
            self.pila.pop()
        if self.actual is not None and tag == self.actual[0]:
            self.salida.append("".join(self.actual[1]))
            self.actual = None

    def handle_startendtag(self, tag, attrs):
        if tag == "br" and self.actual is not None:
            self.actual[1].append(" · ")

    def handle_data(self, data):
        if self.actual is not None and not (self.pila and self.pila[-1]):
            self.actual[1].append(data)


def textos_def(carpeta):
    """Los textos visibles de las definiciones de los slices (*.def.json), ya verificados contra el documento."""
    out = []
    for ruta in sorted(Path(carpeta).glob("*.def.json")):
        d = json.loads(ruta.read_text(encoding="utf-8"))
        out += [d.get(k, "") for k in ("titulo", "pregunta", "leyenda")]
        for e in d["elementos"]:
            out += [e.get(k) or "" for k in ("titulo", "texto", "ejemplo", "rotulo")]
            out += [c for fila in e.get("filas", []) for c in fila]
    return " ‖ ".join(normal(t) for t in out if t)


def main():
    proyecto = Path(sys.argv[1])
    fuente = " ‖ ".join(normal(Path(p).read_text(encoding="utf-8")) if Path(p).is_file() else textos_def(p) for p in sys.argv[2:])
    deck = json.loads((proyecto / "deck.json").read_text(encoding="utf-8"))
    fallas = avisos = 0
    for ident in deck["order"]:
        html = (proyecto / "slides" / f"{ident}.html").read_text(encoding="utf-8")
        for cita in re.findall(r"«([^»]+)»", re.sub(r"<aside>.*?</aside>", "", html, flags=re.S)):
            c = normal(html_mod.unescape(re.sub(r"<[^>]+>", "", cita)))
            if c not in fuente:
                print(f"{ident} FALLA: la cita «{c}» no está textual")
                fallas += 1
        lector = Textos()
        lector.feed(html)
        for bloque in lector.salida:
            for frag in re.split(r" · |→|↓|↑", normal(bloque)):
                f = frag.strip(" ├└─│.:")
                f = re.sub(r"^(Ej\.: |\d+\. )", "", f)
                if len(f) < 3 or f in fuente or re.sub(r"[«»]", "", f) in fuente:
                    continue
                print(f"{ident} AVISO: «{f}»")
                avisos += 1
    print(f"total: {fallas} fallas, {avisos} avisos")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
