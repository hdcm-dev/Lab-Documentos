#!/usr/bin/env python3
"""Compositor de los slices (AR-Snn): lee cada definición y escribe el SVG maestro y el PNG.

Uso, desde Slices/:
    python3 Generadores/slices.py                 # todas las definiciones de Capitulo-1/Laminas/
    python3 Generadores/slices.py AR-S04 AR-S05   # sólo esas
    python3 Generadores/slices.py --png           # además exporta el PNG de 1920 x 1080

La definición fija el contenido y la posición de cada elemento; el compositor fija el estilo (LEEME, §3) y falla si un
texto no entra en su caja. El SVG nunca se edita a mano: toda corrección va a la definición.

Elementos de la definición (coordenadas en unidades del lienzo, 320 x 180; una unidad son 6 px):
- caja:   x, y, w, h, titulo, texto, zona, marca (tachada | resaltada | a-trazos), alinear (arriba | centro), n, fuente,
          pad (margen interior; por defecto 2,6), ejemplo (en gris, debajo del texto), w_texto (ancho máximo del texto);
          capa «fondo» para un contenedor, que se pinta antes que las flechas
- texto:  x, y, texto, tam, anchor, negrita, color, w (si se da, el texto se parte en ese ancho)
- flecha: desde, hasta (ids de caja), trazo, rotulo, lados [salida, llegada], puntos (recorrido a mano)
- tabla:  id, x, y, anchos, alto, filas, encabezado, columna_encabezado, resaltar_fila, resaltar_columna
- bloque: x, y, w, h, zona, texto (un rectángulo simple, por ejemplo un tramo en un eje de tiempo)
- linea:  puntos, trazo, flecha (true para punta al final)
Un texto entre asteriscos va en cursiva, como en el documento.
"""
import hashlib
import json
import re
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

AQUI = Path(__file__).resolve().parent
SLICES = AQUI.parent
CARPETA = SLICES / "Capitulo-1" / "Laminas"

FAMILIA = "DejaVu Sans"
FUENTES = {
    False: "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    True: "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}

W, H = 320.0, 180.0
PX_W, PX_H = 1920, 1080
MARGEN = 10.0
CUERPO = (34.0, 158.0)          # franja vertical del cuerpo

T_TITULO, T_PREGUNTA = 9.0, 5.2
T_CAJA_TIT, T_CAJA = 5.0, 4.6
T_TABLA, T_ROTULO, T_PIE, T_NUM = 4.0, 3.8, 2.8, 3.0
T_EJEMPLO = 4.0
INTERLINEA = 1.3
PAD = 2.6

GRISES = {"Z1": "#ecece8", "Z2": "#f2f2ee", "Z3": "#e8e8e3", "Z4": "#f6f6f3", "Z5": "#e3e3de",
          "Z6": "#c9c9c2", "blanco": "#ffffff",
          # apartamiento A6: los cuatro colores de las tarjetas de Example Mapping
          "amarillo": "#f6e7a6", "azul": "#cfe0f1", "verde": "#d5ead0", "rojo": "#f2cfc9"}
TINTA = "#2b2b2b"
GRIS_TEXTO = "#5a5a5a"
COLORES = {"tinta": TINTA, "gris": GRIS_TEXTO, "azul": "#236c9c", "ocre": "#8a6418"}
TRAZOS = {
    "continuo": ("#2b2b2b", None),
    "trazos": ("#236c9c", "2.4 1.2"),
    "punteado": ("#8a6418", "0.6 1.0"),
}

_cache = {}


def ancho(texto, tam, negrita=False):
    """Ancho de un texto de tamaño `tam` en unidades del lienzo (métrica real de la fuente)."""
    from PIL import ImageFont
    if negrita not in _cache:
        _cache[negrita] = ImageFont.truetype(FUENTES[negrita], 100)
    return _cache[negrita].getlength(texto.replace("*", "")) * tam / 100.0


def palabras_con_estilo(texto):
    """Parte un texto en palabras; cada palabra es una lista de tramos (texto, cursiva). Los asteriscos marcan la
    cursiva, como en el Markdown del documento, aunque vayan pegados a un signo: «(*questions*)»."""
    out, cursiva = [], False
    for bruto in texto.split():
        tramos, actual = [], ""
        for ch in bruto:
            if ch == "*":
                if actual:
                    tramos.append((actual, cursiva))
                    actual = ""
                cursiva = not cursiva
            else:
                actual += ch
        if actual:
            tramos.append((actual, cursiva))
        if tramos:
            # una cifra con separador de miles («50 000») no se corta entre líneas
            if out and re.fullmatch(r"\d{3}\W*", palabra_plana(tramos)) and re.search(r"(^|\D)\d{1,3}$", palabra_plana(out[-1])):
                out[-1] = out[-1] + [(" ", tramos[0][1])] + tramos
            else:
                out.append(tramos)
    return out


def palabra_plana(p):
    return "".join(s for s, _ in p)


def partir(texto, tam, maximo, negrita=False):
    """Devuelve líneas; cada línea es una lista de palabras con sus tramos."""
    lineas, actual = [], []
    for pal in palabras_con_estilo(texto):
        prueba = " ".join(palabra_plana(w) for w in actual + [pal])
        if not actual or ancho(prueba, tam, negrita) <= maximo:
            actual.append(pal)
        else:
            lineas.append(actual)
            actual = [pal]
    if actual:
        lineas.append(actual)
    return lineas


def base_de_linea(tam):
    """Distancia del borde superior de una línea a su base, para que las mayúsculas queden centradas en la línea."""
    return tam * INTERLINEA / 2 + 0.36 * tam


def sha_documento(d, base):
    return hashlib.sha256((base / d["documento"]).read_bytes()).hexdigest()[:12]


class Lienzo:
    def __init__(self):
        self.partes = []

    def add(self, s):
        self.partes.append(s)

    def linea_texto(self, x, y, linea, tam, negrita=False, anchor="start", color=TINTA, extra=""):
        peso = ' font-weight="bold"' if negrita else ""
        tramos = []
        for i, palabra in enumerate(linea):
            for j, (seg, cur) in enumerate(palabra):
                seg = (" " if i and not j else "") + seg
                if tramos and tramos[-1][1] == cur:
                    tramos[-1][0] += seg
                else:
                    tramos.append([seg, cur])
        cuerpo = "".join(('<tspan font-style="italic">' if cur else "<tspan>") + escape(seg) + "</tspan>"
                         for seg, cur in tramos)
        self.add(f'<text xml:space="preserve" x="{x:.2f}" y="{y:.2f}" font-size="{tam}"{peso} text-anchor="{anchor}" '
                 f'fill="{color}" {extra}>{cuerpo}</text>')

    def texto(self, x, y, texto, tam, negrita=False, anchor="start", color=TINTA, extra=""):
        self.linea_texto(x, y, palabras_con_estilo(texto), tam, negrita, anchor, color, extra)

    def svg(self):
        return (f'<svg xmlns="http://www.w3.org/2000/svg" width="{PX_W}" height="{PX_H}" '
                f'viewBox="0 0 {W:g} {H:g}" font-family="{FAMILIA}">\n'
                + "\n".join(self.partes) + "\n</svg>\n")


def marcadores(s):
    s.add("<defs>")
    for nombre, (color, _) in TRAZOS.items():
        s.add(f'<marker id="p-{nombre}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="5" markerHeight="5" '
              f'orient="auto-start-reverse"><path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker>')
    s.add("</defs>")


def bloque_de_texto(titulo, texto, w, tam_tit, tam, ejemplo=None, tam_ej=None):
    """Líneas de una caja: [(linea, tam, negrita, clase)] y su alto total. La clase es «tit», «txt» o «ej»; entre
    un grupo y el siguiente van 0,8 unidades."""
    filas = []
    if titulo:
        filas += [(l, tam_tit, True, "tit") for l in partir(titulo, tam_tit, w, True)]
    if texto:
        for parrafo in texto.split("\n"):
            filas += [(l, tam, False, "txt") for l in partir(parrafo, tam, w)]
    if ejemplo:
        filas += [(l, tam_ej or tam, False, "ej") for l in partir(ejemplo, tam_ej or tam, w)]
    alto = sum(t * INTERLINEA for _, t, _, _ in filas)
    alto += 0.8 * sum(1 for a, b in zip(filas, filas[1:]) if a[3] != b[3])
    return filas, alto


def dibujar_caja(s, e, pieza):
    x, y, w, h = e["x"], e["y"], e["w"], e["h"]
    zona = e.get("zona", "Z1")
    marca = e.get("marca")
    trazo = 'stroke="#236c9c" stroke-width="0.6" stroke-dasharray="2.4 1.2"' if marca == "a-trazos" else (
        f'stroke="{TINTA}" stroke-width="{0.9 if marca == "resaltada" else 0.35}"')
    if e.get("sin_borde"):
        trazo = 'stroke="none"'
    s.add(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="1.6" fill="{GRISES[zona]}" {trazo} '
          f'data-caja="{e["id"]}"/>')
    tam_tit = e.get("tam_titulo", T_CAJA_TIT)
    tam = e.get("tam", T_CAJA)
    pad = e.get("pad", PAD)
    izq = pad + (3.4 if e.get("n") else 0)
    util = min(w - izq - pad, e.get("w_texto", w))
    filas, alto = bloque_de_texto(e.get("titulo"), e.get("texto"), util, tam_tit, tam,
                                  e.get("ejemplo"), e.get("tam_ejemplo", T_EJEMPLO))
    off = e.get("margen_sup", 0)
    if e.get("icono") == "persona":
        cx = x + w / 2
        s.add(f'<circle cx="{cx:.2f}" cy="{y + 7.5:.2f}" r="3.4" fill="{GRIS_TEXTO}"/>')
        s.add(f'<path d="M{cx - 6.5:.2f},{y + 19:.2f} Q{cx:.2f},{y + 8.5:.2f} {cx + 6.5:.2f},{y + 19:.2f} Z" '
              f'fill="{GRIS_TEXTO}"/>')
        off = max(off, 19)
    if alto > h - 2 * pad - off + 0.01:
        sys.exit(f"{pieza}: el texto de la caja «{e['id']}» no entra ({alto:.1f} de {h - 2 * pad - off:.1f})")
    if e.get("alinear", "centro") == "centro":
        cy = y + off + (h - off - alto) / 2
    else:
        cy = y + pad + off
    anchor = e.get("anchor", "start")
    tx = x + izq if anchor == "start" else x + w / 2
    color = GRIS_TEXTO if marca == "tachada" else TINTA
    previa = None
    for linea, t, neg, clase in filas:
        if previa is not None and clase != previa:
            cy += 0.8
        col = GRIS_TEXTO if clase == "ej" else color
        s.linea_texto(tx, cy + base_de_linea(t), linea, t, neg, anchor, col, f'data-en="{e["id"]}"')
        cy += t * INTERLINEA
        previa = clase
    if e.get("n"):
        s.texto(x + 1.6, y + 1.6 + T_NUM, str(e["n"]), T_NUM, True, "start", GRIS_TEXTO, f'data-en="{e["id"]}"')
    if marca == "tachada":
        s.add(f'<line x1="{x + 2}" y1="{y + h - 2}" x2="{x + w - 2}" y2="{y + 2}" stroke="{TINTA}" '
              f'stroke-width="0.7"/>')


def lado(r, cual):
    x, y, w, h = r
    return {"derecha": (x + w, y + h / 2), "izquierda": (x, y + h / 2),
            "arriba": (x + w / 2, y), "abajo": (x + w / 2, y + h)}[cual]


def recorrido(a, b, lados=None):
    ax, ay, aw, ah = a
    bx, by, bw, bh = b
    if lados:
        p, q = lado(a, lados[0]), lado(b, lados[1])
        horiz = lambda l: l in ("derecha", "izquierda")
        if p[0] == q[0] or p[1] == q[1]:
            return [p, q]
        if horiz(lados[0]) and horiz(lados[1]):
            mx = (p[0] + q[0]) / 2
            return [p, (mx, p[1]), (mx, q[1]), q]
        if not horiz(lados[0]) and not horiz(lados[1]):
            my = (p[1] + q[1]) / 2
            return [p, (p[0], my), (q[0], my), q]
        if horiz(lados[0]):
            return [p, (q[0], p[1]), q]
        return [p, (p[0], q[1]), q]
    y0, y1 = max(ay, by), min(ay + ah, by + bh)
    if y1 - y0 > 2:
        yy = (y0 + y1) / 2
        return [(ax + aw, yy), (bx, yy)] if bx >= ax + aw else [(ax, yy), (bx + bw, yy)]
    x0, x1 = max(ax, bx), min(ax + aw, bx + bw)
    if x1 - x0 > 2:
        xx = (x0 + x1) / 2
        return [(xx, ay + ah), (xx, by)] if by >= ay + ah else [(xx, ay), (xx, by + bh)]
    p = (ax + aw, ay + ah / 2) if bx > ax else (ax, ay + ah / 2)
    q = (bx + bw / 2, by) if by > ay else (bx + bw / 2, by + bh)
    return [p, (q[0], p[1]), q]


def dibujar_flecha(s, e, rects, pieza):
    if "puntos" in e:
        pts = [tuple(p) for p in e["puntos"]]
    else:
        if e["desde"] not in rects or e["hasta"] not in rects:
            sys.exit(f"{pieza}: la flecha {e['desde']}→{e['hasta']} apunta a una caja que no existe")
        pts = recorrido(rects[e["desde"]], rects[e["hasta"]], e.get("lados"))
    color, guion = TRAZOS[e.get("trazo", "continuo")]
    dash = f' stroke-dasharray="{guion}"' if guion else ""
    punta = "" if e.get("sin_punta") else f' marker-end="url(#p-{e.get("trazo", "continuo")})"'
    ident = e.get("id", f'{e.get("desde", "")}-{e.get("hasta", "")}')
    s.add(f'<polyline points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="none" stroke="{color}" '
          f'stroke-width="0.5"{dash}{punta} data-con="{ident}"/>')
    if e.get("rotulo"):
        segs = list(zip(pts, pts[1:]))
        (x1, y1), (x2, y2) = max(segs, key=lambda sg: abs(sg[0][0] - sg[1][0]) + abs(sg[0][1] - sg[1][1]))
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        lineas = partir(e["rotulo"], T_ROTULO, e.get("ancho_rotulo", 60))
        alto = len(lineas) * T_ROTULO * INTERLINEA
        wmax = max(ancho(" ".join(palabra_plana(w) for w in l), T_ROTULO) for l in lineas)
        ox, oy = e.get("desplazar_rotulo", (0, 0))
        mx, my = mx + ox, my + oy
        s.add(f'<rect x="{mx - wmax / 2 - 1:.2f}" y="{my - alto / 2 - 0.6:.2f}" width="{wmax + 2:.2f}" '
              f'height="{alto + 1.2:.2f}" fill="#ffffff" data-fondo="{ident}"/>')
        yy = my - alto / 2
        for l in lineas:
            s.linea_texto(mx, yy + base_de_linea(T_ROTULO), l, T_ROTULO, False, "middle", color,
                          f'data-insignia="{ident}"')
            yy += T_ROTULO * INTERLINEA


def dibujar_tabla(s, e, pieza):
    x0, y0, anchos, alto = e["x"], e["y"], e["anchos"], e["alto"]
    tam = e.get("tam", T_TABLA)
    filas = e["filas"]
    for i, fila in enumerate(filas):
        x = x0
        h = alto[i] if isinstance(alto, list) else alto
        y = y0 + (sum(alto[:i]) if isinstance(alto, list) else alto * i)
        for j, celda in enumerate(fila):
            w = anchos[j]
            enc = (e.get("encabezado") and i == 0) or (e.get("columna_encabezado") and j == 0)
            res = e.get("resaltar_fila") == i or e.get("resaltar_columna") == j
            fondo = GRISES["Z5"] if enc else (GRISES["Z2"] if res else "#ffffff")
            ident = f'{e["id"]}-{i}-{j}'
            s.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h:.2f}" fill="{fondo}" '
                  f'stroke="{TINTA}" stroke-width="0.25" data-caja="{ident}"/>')
            lineas = partir(celda, tam, w - 2 * 1.6, enc) if celda else []
            alto_txt = len(lineas) * tam * INTERLINEA
            if alto_txt > h - 1.6 + 0.01:
                sys.exit(f"{pieza}: la celda {i},{j} de la tabla «{e['id']}» no entra")
            yy = y + (h - alto_txt) / 2
            for l in lineas:
                s.linea_texto(x + 1.6, yy + base_de_linea(tam), l, tam, enc, "start", TINTA, f'data-en="{ident}"')
                yy += tam * INTERLINEA
            x += w
    if e.get("resaltar_fila") is not None:
        i = e["resaltar_fila"]
        h = alto[i] if isinstance(alto, list) else alto
        y = y0 + (sum(alto[:i]) if isinstance(alto, list) else alto * i)
        s.add(f'<rect x="{x0:.2f}" y="{y:.2f}" width="{sum(anchos):.2f}" height="{h:.2f}" fill="none" '
              f'stroke="{TINTA}" stroke-width="0.9"/>')
    if e.get("resaltar_columna") is not None:
        j = e["resaltar_columna"]
        x = x0 + sum(anchos[:j])
        total = sum(alto) if isinstance(alto, list) else alto * len(filas)
        s.add(f'<rect x="{x:.2f}" y="{y0:.2f}" width="{anchos[j]:.2f}" height="{total:.2f}" fill="none" '
              f'stroke="#236c9c" stroke-width="0.7" stroke-dasharray="2.4 1.2"/>')


def generar(ruta_def, png=False):
    d = json.loads(ruta_def.read_text(encoding="utf-8"))
    pieza = d["pieza"]
    base = ruta_def.parent
    s = Lienzo()
    marcadores(s)
    s.add(f'<rect x="0" y="0" width="{W:g}" height="{H:g}" fill="#ffffff"/>')
    # encabezado
    s.texto(W - MARGEN, 11.5, pieza, 3.2, True, "end", GRIS_TEXTO, 'data-rotulo="1"')
    s.texto(MARGEN, 18.0, d["titulo"], T_TITULO, True, "start", TINTA, 'data-titulo="1"')
    if d.get("pregunta"):
        s.texto(MARGEN, 26.5, d["pregunta"], T_PREGUNTA, False, "start", GRIS_TEXTO, 'data-titulo="1"')
    s.add(f'<line x1="{MARGEN}" y1="30" x2="{W - MARGEN}" y2="30" stroke="{TINTA}" stroke-width="0.3"/>')
    # cuerpo
    rects = {}
    for e in d["elementos"]:
        if e["tipo"] in ("caja",):
            rects[e["id"]] = (e["x"], e["y"], e["w"], e["h"])
    for e in d["elementos"]:
        t = e["tipo"]
        if t == "bloque":
            s.add(f'<rect x="{e["x"]}" y="{e["y"]}" width="{e["w"]}" height="{e["h"]}" rx="0.8" '
                  f'fill="{GRISES[e.get("zona", "Z3")]}" stroke="{TINTA}" stroke-width="0.3"/>')
        elif t == "linea":
            color, guion = TRAZOS[e.get("trazo", "continuo")]
            dash = f' stroke-dasharray="{guion}"' if guion else ""
            punta = f' marker-end="url(#p-{e.get("trazo", "continuo")})"' if e.get("flecha") else ""
            s.add(f'<polyline points="{" ".join(f"{x},{y}" for x, y in e["puntos"])}" fill="none" '
                  f'stroke="{color}" stroke-width="{e.get("grosor", 0.5)}"{dash}{punta} '
                  f'data-con="{e.get("id", "linea")}"/>')
    for e in d["elementos"]:
        if e["tipo"] == "caja" and e.get("capa") == "fondo":
            dibujar_caja(s, e, pieza)
    for e in d["elementos"]:
        if e["tipo"] == "flecha":
            dibujar_flecha(s, e, rects, pieza)
    for e in d["elementos"]:
        t = e["tipo"]
        if t == "caja" and e.get("capa") != "fondo":
            dibujar_caja(s, e, pieza)
        elif t == "tabla":
            dibujar_tabla(s, e, pieza)
        elif t == "texto":
            tam = e.get("tam", T_CAJA)
            color = COLORES[e.get("color", "tinta")]
            if e.get("w"):
                yy = e["y"]
                for l in partir(e["texto"], tam, e["w"], e.get("negrita", False)):
                    s.linea_texto(e["x"], yy, l, tam, e.get("negrita", False), e.get("anchor", "start"), color,
                                  'data-libre="1"')
                    yy += tam * INTERLINEA
            else:
                s.texto(e["x"], e["y"], e["texto"], tam, e.get("negrita", False), e.get("anchor", "start"),
                        color, 'data-libre="1"')
    # pie
    s.add(f'<line x1="{MARGEN}" y1="163" x2="{W - MARGEN}" y2="163" stroke="{TINTA}" stroke-width="0.2"/>')
    ley = d.get("leyenda", f"Esquemática. Los ejemplos marcados (h) son hipotéticos. Fuente: {d['seccion']} del documento.")
    s.texto(MARGEN, 169.0, ley, T_PIE, False, "start", GRIS_TEXTO, 'data-pie="1"')
    sha = sha_documento(d, base)
    rot = f"{pieza} · {d['nombre_corto']} · documento v{d['version_documento']} · {d['fecha']} · sha256 {sha}"
    s.texto(MARGEN, 174.0, rot, T_PIE, False, "start", GRIS_TEXTO, 'data-rotulo="1"')
    svg = ruta_def.with_name(ruta_def.name.replace(".def.json", ".svg"))
    svg.write_text(s.svg(), encoding="utf-8")
    print(f"SVG: {svg.name}")
    if png:
        destino = svg.with_suffix(".png")
        subprocess.run(["nice", "-n", "10", "inkscape", str(svg), "--export-type=png",
                        f"--export-filename={destino}", f"--export-width={PX_W}", f"--export-height={PX_H}",
                        "--export-background=#ffffff", "--export-background-opacity=1"],
                       check=True, capture_output=True)
        print(f"PNG: {destino.name}")


def definiciones(filtro):
    todas = sorted(CARPETA.glob("AR-S*.def.json"))
    if filtro:
        todas = [p for p in todas if any(p.name.startswith(f + "-") for f in filtro)]
    return todas


if __name__ == "__main__":
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    for ruta in definiciones(args):
        generar(ruta, "--png" in sys.argv)
