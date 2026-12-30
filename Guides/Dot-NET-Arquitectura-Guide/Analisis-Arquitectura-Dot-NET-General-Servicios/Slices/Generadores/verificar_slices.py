#!/usr/bin/env python3
"""Verificador de los slices (AR-Snn). Sale con código 1 si algo falla.

Chequea lo que pide el LEEME de los slices (§2 y §5), sobre cada definición de Capitulo-1/Laminas/:
- tamaño 16:9: el SVG en 1920 x 1080 con viewBox 320 x 180, y el PNG en 1920 x 1080;
- una sola familia tipográfica;
- la sección de origen existe en el documento;
- toda cita entre «» está textual en el documento (los asteriscos de la cursiva no cuentan);
- todo fragmento «fuente» de un elemento está textual dentro de la sección de origen, o de la que el elemento declara
  en «fuente_seccion» (si está en otra, es aviso);
- ninguna caja supera las 25 palabras ni el slice las 40, sin contar las citas, el título, la pregunta ni el pie (una
  pieza puede tener otro tope sólo si la definición dice en «tope_motivo» quién lo decidió);
- toda flecha une cajas que existen;
- los textos no se solapan y los de cada caja o celda quedan dentro de ella;
- el rótulo trae el hash actual del documento.
Las líneas que cruzan un texto se informan como aviso.
"""
import json
import re
import sys
import xml.etree.ElementTree as ET
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from slices import ancho, sha_documento, definiciones  # noqa: E402

NS = "{http://www.w3.org/2000/svg}"


def palabras(t):
    t = re.sub(r"«[^»]*»", " ", t)
    return len(re.findall(r"[A-Za-zÁÉÍÓÚÜÑáéíóúüñ0-9]+", t))


def plano(t):
    return t.replace("*", "")


def tramo_de_seccion(sec, lineas):
    """Devuelve (desde, hasta) en líneas del documento para «§X.Y» o «cap. N», o None."""
    c = re.fullmatch(r"cap\. (\d)", sec)
    if c:
        for i, l in enumerate(lineas):
            if re.match(rf"^## Capítulo {c.group(1)}\.", l):
                fin = next((j for j in range(i + 1, len(lineas)) if lineas[j].startswith("## ")), len(lineas))
                return i, fin
        return None
    m = re.fullmatch(r"§([0-9IVX]+(?:\.[0-9]+)*)", sec)
    if not m:
        return None
    for i, l in enumerate(lineas):
        h = re.match(r"^(#{2,6}) " + re.escape(m.group(1)) + r"[ .]", l)
        if h:
            nivel = len(h.group(1))
            for j in range(i + 1, len(lineas)):
                g = re.match(r"^(#{2,6}) ", lineas[j])
                if g and len(g.group(1)) <= nivel:
                    return i, j
            return i, len(lineas)
    return None


def caja_texto(t):
    x, y = float(t.get("x")), float(t.get("y"))
    tam = float(t.get("font-size"))
    txt = "".join(t.itertext())
    w = ancho(txt, tam, t.get("font-weight") == "bold")
    a = t.get("text-anchor", "start")
    x0 = x - w / 2 if a == "middle" else (x - w if a == "end" else x)
    return (x0, y - 0.74 * tam, x0 + w, y + 0.22 * tam)


def se_tocan(a, b, m=0.05):
    return a[0] < b[2] - m and b[0] < a[2] - m and a[1] < b[3] - m and b[1] < a[3] - m


def textos_de(d):
    """(dónde, texto, cuenta_para_el_total) de todo lo que se ve en el cuerpo."""
    out = []
    for e in d["elementos"]:
        t = e["tipo"]
        if t == "caja":
            out.append((f"caja {e['id']}", " ".join(x for x in (e.get("titulo"), e.get("texto"), e.get("ejemplo")) if x), True))
        elif t in ("texto", "bloque") and e.get("texto"):
            out.append((f"{t} «{e['texto'][:20]}»", e["texto"], not e.get("no_cuenta")))
        elif t == "tabla":
            for fila in e["filas"]:
                for c in fila:
                    out.append((f"tabla {e['id']}", c, True))
        elif t == "flecha" and e.get("rotulo"):
            out.append((f"flecha {e.get('desde')}→{e.get('hasta')}", e["rotulo"], True))
    return out


def verificar(ruta):
    fallas, avisos = [], []
    d = json.loads(ruta.read_text(encoding="utf-8"))
    base = ruta.parent
    doc = (base / d["documento"]).read_text(encoding="utf-8")
    lineas = doc.splitlines()
    doc_plano = plano(doc)
    svg = ruta.with_name(ruta.name.replace(".def.json", ".svg"))
    png = svg.with_suffix(".png")
    raiz = ET.parse(svg).getroot()

    if raiz.get("width") != "1920" or raiz.get("height") != "1080" or raiz.get("viewBox") != "0 0 320 180":
        fallas.append("el SVG no es 16:9 en 1920 x 1080")
    if png.exists():
        from PIL import Image
        if Image.open(png).size != (1920, 1080):
            fallas.append(f"el PNG mide {Image.open(png).size}")
    else:
        avisos.append("no hay PNG todavía (correr slices.py --png)")

    familias = {el.get("font-family") for el in raiz.iter() if el.get("font-family")}
    if len(familias) != 1:
        fallas.append(f"más de una familia tipográfica: {familias}")

    tramo = tramo_de_seccion(d["seccion"], lineas)
    if not tramo:
        fallas.append(f"la sección {d['seccion']} no existe en el documento")
        texto_seccion = ""
    else:
        texto_seccion = plano("\n".join(lineas[tramo[0]:tramo[1]]))

    todos = [("título", d["titulo"]), ("pregunta", d.get("pregunta", ""))] + [(q, t) for q, t, _ in textos_de(d)]
    for quien, t in todos:
        for cita in re.findall(r"«([^»]+)»", t):
            c = plano(cita)
            if c not in doc_plano:
                fallas.append(f"{quien}: la cita «{cita}» no está textual en el documento")
            elif texto_seccion and c not in texto_seccion:
                avisos.append(f"{quien}: la cita «{cita}» está en el documento, pero fuera de {d['seccion']}")
    for e in d["elementos"]:
        sec, texto_sec = d["seccion"], texto_seccion
        if e.get("fuente_seccion"):
            sec = e["fuente_seccion"]
            tr = tramo_de_seccion(sec, lineas)
            if not tr:
                fallas.append(f"{e.get('id', e['tipo'])}: la sección {sec} no existe en el documento")
            texto_sec = plano("\n".join(lineas[tr[0]:tr[1]])) if tr else ""
        for f in ([e["fuente"]] if isinstance(e.get("fuente"), str) else e.get("fuente", [])):
            if plano(f) not in doc_plano:
                fallas.append(f"{e.get('id', e['tipo'])}: la fuente «{f[:60]}» no está textual en el documento")
            elif texto_sec and plano(f) not in texto_sec:
                avisos.append(f"{e.get('id', e['tipo'])}: la fuente «{f[:60]}» está fuera de {sec}")

    total = 0
    for quien, t, cuenta in textos_de(d):
        n = palabras(t)
        if quien.startswith("caja") and n > 25:
            fallas.append(f"{quien} tiene {n} palabras (máximo 25)")
        if cuenta:
            total += n
    tope = d.get("tope_palabras", 40)
    if tope != 40 and not d.get("tope_motivo"):
        fallas.append(f"el tope de {tope} palabras no dice quién lo decidió («tope_motivo»)")
    if total > tope:
        fallas.append(f"el slice tiene {total} palabras sin contar las citas (máximo {tope})")

    cajas_def = {e["id"] for e in d["elementos"] if e["tipo"] == "caja"}
    for e in d["elementos"]:
        if e["tipo"] == "flecha" and "puntos" not in e:
            for k in ("desde", "hasta"):
                if e[k] not in cajas_def:
                    fallas.append(f"una flecha apunta a la caja «{e[k]}», que no existe")

    sha = sha_documento(d, base)
    rot = " ".join("".join(el.itertext()) for el in raiz.iter(NS + "text") if el.get("data-rotulo"))
    if sha not in rot:
        fallas.append(f"el rótulo no trae el hash actual del documento ({sha})")

    textos = list(raiz.iter(NS + "text"))
    cajas = [(el, caja_texto(el)) for el in textos]
    for i in range(len(cajas)):
        for j in range(i + 1, len(cajas)):
            a, ra = cajas[i]
            b, rb = cajas[j]
            if se_tocan(ra, rb):
                fallas.append(f"se solapan «{''.join(a.itertext())[:30]}» y «{''.join(b.itertext())[:30]}»")
    rects = {el.get("data-caja"): el for el in raiz.iter(NS + "rect") if el.get("data-caja")}
    for el, r in cajas:
        n = el.get("data-en")
        if not n:
            if not (0 <= r[0] and r[2] <= 320 and 0 <= r[1] and r[3] <= 180):
                fallas.append(f"el texto «{''.join(el.itertext())[:30]}» se sale del lienzo")
            continue
        b = rects[n]
        bx, by = float(b.get("x")), float(b.get("y"))
        bw, bh = float(b.get("width")), float(b.get("height"))
        if r[0] < bx - 0.01 or r[2] > bx + bw + 0.01 or r[1] < by - 0.01 or r[3] > by + bh + 0.01:
            fallas.append(f"el texto «{''.join(el.itertext())[:30]}» se sale de su caja {n}")

    for pl in raiz.iter(NS + "polyline"):
        pts = [tuple(map(float, p.split(","))) for p in pl.get("points").split()]
        for el, r in cajas:
            if el.get("data-insignia") == pl.get("data-con"):
                continue
            for (x1, y1), (x2, y2) in zip(pts, pts[1:]):
                horiz = abs(y1 - y2) < 1e-6 and r[1] < y1 < r[3] and min(x1, x2) < r[2] and max(x1, x2) > r[0]
                vert = abs(x1 - x2) < 1e-6 and r[0] < x1 < r[2] and min(y1, y2) < r[3] and max(y1, y2) > r[1]
                if horiz or vert:
                    avisos.append(f"la línea {pl.get('data-con')} cruza «{''.join(el.itertext())[:30]}»")
                    break
    return d["pieza"], total, fallas, avisos


def main():
    filtro = [a for a in sys.argv[1:] if not a.startswith("--")]
    nf = na = 0
    for ruta in definiciones(filtro):
        pieza, total, fallas, avisos = verificar(ruta)
        for a in avisos:
            print(f"{pieza} AVISO: {a}")
        for f in fallas:
            print(f"{pieza} FALLA: {f}")
        print(f"{pieza}: {total} palabras, {len(fallas)} fallas, {len(avisos)} avisos")
        nf += len(fallas)
        na += len(avisos)
    print(f"total: {nf} fallas, {na} avisos")
    sys.exit(1 if nf else 0)


if __name__ == "__main__":
    main()
