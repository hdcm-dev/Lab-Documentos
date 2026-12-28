#!/usr/bin/env python3
"""Verificador del póster AR-P00. Sale con código 1 si algo falla.

Chequea lo que pide el LEEME de los slices (§5, verificación):
- tamaño A3 vertical del SVG (297 x 420 mm) y del JPG (3508 x 4961 px, 300 dpi);
- una sola familia tipográfica;
- numeración de partes secuencial (1 a N), coincidente con la definición y con las zonas;
- toda conexión apunta a partes que existen;
- ninguna caja supera las 25 palabras;
- toda sección de origen existe en el documento;
- toda cita entre «» está textual en el documento;
- toda hoja de la carpeta aparece en el documento con su número y su fecha;
- los textos no se solapan entre sí y los de cada parte quedan dentro de su caja;
- el rótulo trae el hash actual del documento.
Las líneas que cruzan un texto se informan como aviso.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from arp00 import DEF, SVG, JPG, SLICES, ancho, sha_documento  # noqa: E402

NS = "{http://www.w3.org/2000/svg}"
fallas, avisos = [], []


def palabras(t):
    return len(re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ]+", t))


def caja_texto(t):
    x, y = float(t.get("x")), float(t.get("y"))
    tam = float(t.get("font-size"))
    w = ancho(t.text or "", tam, t.get("font-weight") == "bold")
    a = t.get("text-anchor", "start")
    x0 = x - w / 2 if a == "middle" else (x - w if a == "end" else x)
    return (x0, y - 0.74 * tam, x0 + w, y + 0.22 * tam)


def se_tocan(a, b, m=0.05):
    return a[0] < b[2] - m and b[0] < a[2] - m and a[1] < b[3] - m and b[1] < a[3] - m


def seccion_existe(sec, doc):
    m = re.fullmatch(r"§([0-9IVX]+(?:\.[0-9]+)*)", sec)
    if m:
        return re.search(rf"^#{{2,6}} {re.escape(m.group(1))}[ .]", doc, re.M) is not None
    m = re.fullmatch(r"cap\. (\d)", sec)
    if m:
        return re.search(rf"^## Capítulo {m.group(1)}\.", doc, re.M) is not None
    return False


def main():
    d = json.loads(DEF.read_text(encoding="utf-8"))
    doc = (SLICES / d["documento"]).read_text(encoding="utf-8")
    raiz = ET.parse(SVG).getroot()

    # tamaño
    if raiz.get("width") != "297mm" or raiz.get("height") != "420mm" or raiz.get("viewBox") != "0 0 297 420":
        fallas.append("el SVG no es A3 vertical 297 x 420 mm")
    if JPG.exists():
        from PIL import Image
        im = Image.open(JPG)
        if im.size != (3508, 4961):
            fallas.append(f"el JPG mide {im.size}, no 3508 x 4961")
        dpi = im.info.get("dpi", (0, 0))
        if round(dpi[0]) != 300:
            fallas.append(f"el JPG no está a 300 dpi ({dpi})")
    else:
        avisos.append("no hay JPG todavía (correr arp00.py --jpg)")

    # tipografía
    familias = {raiz.get("font-family")}
    for el in raiz.iter():
        if el.get("font-family"):
            familias.add(el.get("font-family"))
    if len(familias) != 1:
        fallas.append(f"más de una familia tipográfica: {familias}")

    # numeración
    partes = {p["n"]: p for p in d["partes"]}
    nums = sorted(partes)
    if nums != list(range(1, len(nums) + 1)):
        fallas.append(f"la numeración no es secuencial: {nums}")
    en_svg = sorted(int(el.get("data-part")) for el in raiz.iter(NS + "rect") if el.get("data-part"))
    if en_svg != nums:
        fallas.append(f"las cajas del SVG {en_svg} no coinciden con la definición")
    orden = [c[0] for z in d["zonas"] for f in z["filas"] for c in f]
    if orden != sorted(orden):
        fallas.append(f"la numeración no sigue el orden de las zonas: {orden}")
    resto = [d["carpeta"]["parte"]] + d["ideas"]["partes"]
    if sorted(orden + resto) != nums:
        fallas.append("hay partes sin zona o en dos zonas")

    # conexiones
    for c in d["conexiones"]:
        for k in ("desde", "hasta"):
            v = c[k]
            if v not in partes and v not in ("ideas", "todas"):
                fallas.append(f"la conexión {c['id']} apunta a una parte que no existe: {v}")

    # palabras
    for n, p in partes.items():
        txt = " ".join([p["nombre"], p.get("nota", "")] + [f"Cap {a} {b}" for a, b in p.get("tramos", [])])
        if palabras(txt) > 25:
            fallas.append(f"la parte {n} tiene {palabras(txt)} palabras (máximo 25)")
    for nv in d["idioma"]["niveles"]:
        if palabras(nv["texto"]) > 25:
            fallas.append(f"un nivel del idioma supera las 25 palabras: {nv['texto']}")
    for c in d["conexiones"]:
        if c.get("rotulo") and palabras(c["rotulo"]) > 25:
            fallas.append(f"el rótulo de {c['id']} supera las 25 palabras")

    # secciones de origen
    fuentes = [(f"parte {p['n']}", p["seccion"]) for p in d["partes"]]
    fuentes += [("idioma", nv["seccion"]) for nv in d["idioma"]["niveles"]]
    fuentes += [(f"conexión {c['id']}", c["seccion"]) for c in d["conexiones"] if c.get("seccion")]
    fuentes += [("subtítulo", d["subtitulo_fuente"])]
    for quien, sec in fuentes:
        if not seccion_existe(sec, doc):
            fallas.append(f"{quien}: la sección {sec} no existe en el documento")

    # citas textuales
    textos = [d["titulo"], d["subtitulo"]] + [p.get("nota", "") for p in d["partes"]]
    textos += [nv["texto"] for nv in d["idioma"]["niveles"]]
    for t in textos:
        for cita in re.findall(r"«([^»]+)»", t):
            if cita not in doc:
                fallas.append(f"la cita «{cita}» no está textual en el documento")

    # hojas de la carpeta
    for zona, hojas in d["carpeta"]["hojas"].items():
        for num, fecha, _ in hojas:
            pat = rf"Hoja {num} · (?:abierta el )?{re.escape(fecha)}\b|^\s*{num}\s+{re.escape(fecha)}\s"
            if not re.search(pat, doc, re.M):
                fallas.append(f"la hoja {num} del {fecha} ({zona}) no está en el documento")

    # rótulo
    sha = sha_documento(d)
    rot = " ".join(el.text or "" for el in raiz.iter(NS + "text") if el.get("data-rotulo"))
    if sha not in rot:
        fallas.append(f"el rótulo no trae el hash actual del documento ({sha})")

    # solapes de texto
    textos_svg = [el for el in raiz.iter(NS + "text")]
    cajas = [(el, caja_texto(el)) for el in textos_svg]
    for i in range(len(cajas)):
        for j in range(i + 1, len(cajas)):
            a, ra = cajas[i]
            b, rb = cajas[j]
            if a.get("data-insignia") and a.get("data-insignia") == b.get("data-insignia"):
                continue
            if se_tocan(ra, rb):
                fallas.append(f"se solapan «{a.text}» y «{b.text}»")
    rects = {el.get("data-part"): el for el in raiz.iter(NS + "rect") if el.get("data-part")}
    for el, r in cajas:
        n = el.get("data-en")
        if not n:
            continue
        b = rects[n]
        bx, by = float(b.get("x")), float(b.get("y"))
        bw, bh = float(b.get("width")), float(b.get("height"))
        if r[0] < bx or r[2] > bx + bw or r[1] < by or r[3] > by + bh:
            fallas.append(f"el texto «{el.text}» se sale de la caja {n}")

    # líneas que cruzan textos (aviso)
    for pl in raiz.iter(NS + "polyline"):
        pts = [tuple(map(float, p.split(","))) for p in pl.get("points").split()]
        for el, r in cajas:
            if el.get("data-insignia") == pl.get("data-con"):
                continue
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                horiz = y1 == y2 and r[1] < y1 < r[3] and min(x1, x2) < r[2] and max(x1, x2) > r[0]
                vert = x1 == x2 and r[0] < x1 < r[2] and min(y1, y2) < r[3] and max(y1, y2) > r[1]
                if horiz or vert:
                    avisos.append(f"la línea {pl.get('data-con')} cruza «{el.text}»")
                    break

    for a in avisos:
        print("AVISO:", a)
    for f in fallas:
        print("FALLA:", f)
    print(f"{len(fallas)} fallas, {len(avisos)} avisos")
    sys.exit(1 if fallas else 0)


if __name__ == "__main__":
    main()
