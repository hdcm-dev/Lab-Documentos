#!/usr/bin/env python3
"""Generador determinista del póster AR-P00 (el póster del conjunto).

Lee ../Poster/AR-P00-poster-del-conjunto.def.json y escribe el SVG maestro
(A3 vertical, 297 x 420 mm). Con --jpg exporta además el JPG calidad 95
a 300 dpi (3508 x 4961 px): Inkscape escribe un PNG y Pillow lo pasa a JPG.

Ningún texto del póster está escrito acá: todo sale del .def.json, y el
rótulo lleva el hash del documento fuente. Este archivo sólo fija la
geometría y el estilo. Parte del compositor de la lámina LD-01.

Uso (desde Slices/):
    python3 Generadores/arp00.py [--jpg]
"""
import hashlib
import json
import subprocess
import sys
from pathlib import Path
from xml.sax.saxutils import escape

AQUI = Path(__file__).resolve().parent
SLICES = AQUI.parent
DEF = SLICES / "Poster" / "AR-P00-poster-del-conjunto.def.json"
SVG = SLICES / "Poster" / "AR-P00-poster-del-conjunto.svg"
JPG = SLICES / "Poster" / "AR-P00-poster-del-conjunto.jpg"

FAMILIA = "DejaVu Sans"
FUENTES = {
    False: "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf",
    True: "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",
}

# ---------------------------------------------------------------- medidas
_cache = {}


def ancho(texto, tam, negrita=False):
    """Ancho en mm de un texto de tamaño `tam` mm (métrica real de la fuente)."""
    try:
        from PIL import ImageFont
        if negrita not in _cache:
            _cache[negrita] = ImageFont.truetype(FUENTES[negrita], 100)
        return _cache[negrita].getlength(texto) * tam / 100.0
    except Exception:  # sin Pillow o sin fuente: estimación conservadora
        return len(texto) * tam * (0.66 if negrita else 0.6)


def partir(texto, tam, maximo, negrita=False):
    palabras, lineas, actual = texto.split(), [], ""
    for p in palabras:
        prueba = (actual + " " + p).strip()
        if ancho(prueba, tam, negrita) <= maximo or not actual:
            actual = prueba
        else:
            lineas.append(actual)
            actual = p
    if actual:
        lineas.append(actual)
    return lineas


def sha_documento(d):
    return hashlib.sha256((SLICES / d["documento"]).read_bytes()).hexdigest()[:12]


# ---------------------------------------------------------------- estilo
GRISES = {"Z0": "#f4f4f1", "Z1": "#ecece8", "Z2": "#f2f2ee", "Z3": "#e8e8e3", "Z4": "#f0f0ec", "Z6": "#e5e5e0"}
TINTA = "#2b2b2b"
GRIS_TEXTO = "#4a4a4a"
TRAZOS = {
    "continuo": ("#2b2b2b", None),
    "trazos": ("#236c9c", "2.4 1.2"),
    "punteado": ("#8a6418", "0.5 0.9"),
}

# ---------------------------------------------------------------- geometría
PW, PH = 297.0, 420.0
FRANJA_X0, FRANJA_X1 = 8.0, 28.5          # nombre de la zona
SPINE_X = 30.6                            # canal de lo que gobierna (las ideas)
COL_X0, COL_W, COL_G, NCOL = 33.0, 51.0, 6.0, 3
ZONA_X1 = COL_X0 + NCOL * COL_W + (NCOL - 1) * COL_G + 2.0   # 200
CARRILES_DER = [201.6, 204.2, 206.8, 209.4, 212.0]
IDI_X0, IDI_X1 = 214.5, 235.0             # el idioma
CAR_X0, CAR_X1 = 238.5, 289.0             # la carpeta
Y0, CAJA_H, CANAL_IN, CANAL_ZONA, ZPAD = 30.0, 28.0, 11.5, 15.0, 2.5
SLOTS = [5.0, 11.5, 18.0, 25.5, 33.0, 39.5, 46.0]
T_NOMBRE, T_NOTA, T_SEC = 2.95, 2.4, 1.8
L_NOMBRE, L_NOTA = 3.45, 2.95


def col_x(c):
    return COL_X0 + c * (COL_W + COL_G)


class Svg:
    def __init__(self):
        self.out = []

    def add(self, s):
        self.out.append(s)

    def texto(self, x, y, s, tam, negrita=False, ancla="start", color=TINTA, extra=""):
        w = " font-weight=\"bold\"" if negrita else ""
        self.add(f'<text x="{x:.2f}" y="{y:.2f}" font-size="{tam}"{w} text-anchor="{ancla}" '
                 f'fill="{color}" {extra}>{escape(s)}</text>')

    def bloque(self, x, y, lineas, tam, interlinea, negrita=False, color=TINTA, extra=""):
        for i, ln in enumerate(lineas):
            self.texto(x, y + i * interlinea, ln, tam, negrita, color=color, extra=extra)
        return y + len(lineas) * interlinea


def generar():
    d = json.loads(DEF.read_text(encoding="utf-8"))
    sha = sha_documento(d)
    partes = {p["n"]: p for p in d["partes"]}

    # ------------------------------------------------ filas globales
    filas_y, fila_de, zona_rango = [], {}, {}
    y = Y0
    for zi, z in enumerate(d["zonas"]):
        primera = len(filas_y)
        for fi, fila in enumerate(z["filas"]):
            g = len(filas_y)
            filas_y.append(y)
            for celda in fila:
                n, c = celda[0], celda[1]
                span = celda[2] if len(celda) > 2 else 1
                fila_de[n] = (g, c, span)
            y += CAJA_H + (CANAL_IN if fi < len(z["filas"]) - 1 else CANAL_ZONA)
        zona_rango[z["id"]] = (filas_y[primera] - ZPAD, filas_y[-1] + CAJA_H + ZPAD)
    y_ideas = filas_y[-1] + CAJA_H + CANAL_ZONA
    caja = {}
    for n, (g, c, span) in fila_de.items():
        caja[n] = (col_x(c), filas_y[g], COL_W * span + COL_G * (span - 1), CAJA_H)
    # la carpeta (parte 19) va arriba de su columna, a la altura del viaje
    caja[d["carpeta"]["parte"]] = (CAR_X0, filas_y[0], CAR_X1 - CAR_X0, CAJA_H)
    ideas = d["ideas"]["partes"]
    wi = (IDI_X1 - COL_X0 - 3 * 4.0) / 4
    for i, n in enumerate(ideas):
        caja[n] = (COL_X0 + i * (wi + 4.0), y_ideas, wi, 24.0)

    def canal(g):  # (y0, y1) útil del canal debajo de la fila global g
        y_top = filas_y[g] + CAJA_H
        y_bot = filas_y[g + 1] if g + 1 < len(filas_y) else y_ideas
        return y_top + 2.6, y_bot - 2.6

    s = Svg()
    s.add(f'<svg xmlns="http://www.w3.org/2000/svg" width="{PW:g}mm" height="{PH:g}mm" '
          f'viewBox="0 0 {PW:g} {PH:g}" font-family="{FAMILIA}">')
    s.add('<defs>')
    for nombre, (color, _) in TRAZOS.items():
        s.add(f'<marker id="f-{nombre}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="2.6" '
              f'markerHeight="2.6" markerUnits="userSpaceOnUse" orient="auto">'
              f'<path d="M0,0 L10,5 L0,10 z" fill="{color}"/></marker>')
    s.add('</defs>')
    s.add(f'<rect x="0" y="0" width="{PW:g}" height="{PH:g}" fill="#ffffff"/>')
    s.add(f'<rect x="4" y="4" width="{PW-8:g}" height="{PH-8:g}" fill="none" stroke="{TINTA}" stroke-width="0.5"/>')

    # ------------------------------------------------ encabezado
    s.texto(FRANJA_X0, 15.5, d["titulo"], 6.2, True, extra='data-rol="titulo"')
    s.texto(FRANJA_X0, 22.6, d["subtitulo"], 3.0, color=GRIS_TEXTO, extra='data-rol="subtitulo"')

    # ------------------------------------------------ zonas
    for z in d["zonas"]:
        y0, y1 = zona_rango[z["id"]]
        s.add(f'<rect x="{FRANJA_X0}" y="{y0:.2f}" width="{ZONA_X1-FRANJA_X0:.2f}" height="{y1-y0:.2f}" '
              f'fill="{GRISES[z["id"]]}" stroke="#c9c9c4" stroke-width="0.25" data-zona="{z["id"]}"/>')
        lineas = partir(z["nombre"], 2.5, FRANJA_X1 - FRANJA_X0 - 2.0, True)
        if z.get("capitulo"):
            lineas_c = partir(z["capitulo"], 2.0, FRANJA_X1 - FRANJA_X0 - 2.0)
        else:
            lineas_c = []
        alto = len(lineas) * 3.0 + len(lineas_c) * 2.5
        yt = (y0 + y1) / 2 - alto / 2 + 2.0
        yt = s.bloque(FRANJA_X0 + 1.4, yt, lineas, 2.5, 3.0, True, extra=f'data-zona-titulo="{z["id"]}"')
        s.bloque(FRANJA_X0 + 1.4, yt + 0.4, lineas_c, 2.0, 2.5, color=GRIS_TEXTO, extra=f'data-zona-titulo="{z["id"]}"')

    # banda de las ideas
    yi0, yi1 = y_ideas - ZPAD, y_ideas + 24.0 + ZPAD
    s.add(f'<rect x="{FRANJA_X0}" y="{yi0:.2f}" width="{IDI_X1+1.5-FRANJA_X0:.2f}" height="{yi1-yi0:.2f}" '
          f'fill="{GRISES["Z6"]}" stroke="#c9c9c4" stroke-width="0.25" data-zona="Z6"/>')
    lineas = partir(d["ideas"]["nombre"], 2.5, FRANJA_X1 - FRANJA_X0 - 2.0, True)
    s.bloque(FRANJA_X0 + 1.4, (yi0 + yi1) / 2 - len(lineas) * 1.5 + 2.0, lineas, 2.5, 3.0, True,
             extra='data-zona-titulo="Z6"')

    # ------------------------------------------------ cajas de parte
    for n, p in sorted(partes.items()):
        x, y, w, h = caja[n]
        s.add(f'<rect x="{x:.2f}" y="{y:.2f}" width="{w:.2f}" height="{h}" rx="1" fill="#ffffff" '
              f'stroke="{TINTA}" stroke-width="0.35" data-part="{n}"/>')
        s.add(f'<circle cx="{x+3.1:.2f}" cy="{y+3.1:.2f}" r="2.3" fill="{TINTA}"/>')
        s.texto(x + 3.1, y + 3.95, str(n), 2.3, True, "middle", "#ffffff", f'data-num="{n}" data-en="{n}"')
        nl = partir(p["nombre"], T_NOMBRE, w - 8.2, True)
        if len(nl) > 1:
            nl = nl[:1] + partir(" ".join(nl[1:]), T_NOMBRE, w - 3.4, True)
        yy = y + 4.1
        for i, ln in enumerate(nl):
            s.texto(x + (6.6 if i == 0 else 1.6), yy + i * L_NOMBRE, ln, T_NOMBRE, True, extra=f'data-en="{n}"')
        yy += len(nl) * L_NOMBRE + 0.2
        if p.get("nota"):
            s.bloque(x + 1.6, yy, partir(p["nota"], T_NOTA, w - 3.2), T_NOTA, L_NOTA, color="#3a3a3a",
                     extra=f'data-en="{n}"')
        if p.get("tramos"):
            k = len(p["tramos"])
            cw = (w - 3.2 - (k - 1) * 1.4) / k
            for i, (num, txt) in enumerate(p["tramos"]):
                cx = x + 1.6 + i * (cw + 1.4)
                cy = yy - 0.6
                s.add(f'<rect x="{cx:.2f}" y="{cy:.2f}" width="{cw:.2f}" height="{y+h-3.6-cy:.2f}" rx="0.8" '
                      f'fill="{GRISES["Z1"]}" stroke="#b9b9b4" stroke-width="0.2"/>')
                s.texto(cx + 1.0, cy + 3.2, f"Cap. {num}", 2.4, True, extra=f'data-en="{n}"')
                s.bloque(cx + 1.0, cy + 6.5, partir(txt, 2.4, cw - 2.0), 2.4, 2.9, extra=f'data-en="{n}"')
        s.texto(x + w - 1.2, y + h - 1.2, p["seccion"], T_SEC, ancla="end", color="#6a6a6a", extra=f'data-en="{n}" data-sec="{n}"')

    # ------------------------------------------------ la carpeta, por zona
    for z in d["zonas"][1:]:
        hojas = d["carpeta"]["hojas"].get(z["id"], [])
        y0, y1 = zona_rango[z["id"]]
        s.add(f'<rect x="{CAR_X0:.2f}" y="{y0:.2f}" width="{CAR_X1-CAR_X0:.2f}" height="{y1-y0:.2f}" '
              f'fill="{GRISES[z["id"]]}" stroke="#c9c9c4" stroke-width="0.25" data-carpeta="{z["id"]}"/>')
        yy = y0 + 4.0
        for num, fecha, titulo in hojas:
            s.texto(CAR_X0 + 1.4, yy, f"{num} · {fecha}", 1.95, True, extra='data-hoja="1"')
            yy = s.bloque(CAR_X0 + 14.2, yy, partir(titulo, 1.95, CAR_X1 - CAR_X0 - 15.6), 1.95, 2.4,
                          extra='data-hoja="1"') + 0.55
        if yy > y1 + 0.5:
            raise SystemExit(f"la carpeta de {z['id']} no entra en su zona")

    # ------------------------------------------------ el idioma
    idi = d["idioma"]
    ytit = zona_rango["Z1"][0] + 3.0
    s.texto((IDI_X0 + IDI_X1) / 2, ytit, idi["titulo"], 2.4, True, "middle", extra='data-rol="idioma"')
    centros = []
    for k, nv in enumerate(idi["niveles"]):
        z0, z1 = zona_rango[nv["zona"]]
        lineas = partir(nv["texto"], 2.0, IDI_X1 - IDI_X0 - 2.4)
        alto = len(lineas) * 2.5 + 5.2
        yc = (z0 + z1) / 2 if k else ytit + 2.0 + alto / 2
        yb = yc - alto / 2
        s.add(f'<rect x="{IDI_X0:.2f}" y="{yb:.2f}" width="{IDI_X1-IDI_X0:.2f}" height="{alto:.2f}" rx="1" '
              f'fill="#ffffff" stroke="{TINTA}" stroke-width="0.3" data-idioma="{k}"/>')
        s.bloque(IDI_X0 + 1.2, yb + 3.0, lineas, 2.0, 2.5, extra=f'data-idioma-texto="{k}"')
        s.texto(IDI_X1 - 1.0, yb + alto - 1.0, nv["seccion"], T_SEC, ancla="end", color="#6a6a6a",
                extra=f'data-idioma-texto="{k}"')
        centros.append((yb, yb + alto))
    color, _ = TRAZOS["continuo"]
    xm = (IDI_X0 + IDI_X1) / 2
    for (a0, a1), (b0, b1) in zip(centros, centros[1:]):
        s.add(f'<polyline points="{xm:.2f},{a1:.2f} {xm:.2f},{b0:.2f}" fill="none" stroke="{color}" '
              f'stroke-width="0.35" marker-end="url(#f-continuo)" data-con="idioma"/>')

    # ------------------------------------------------ enrutado de conexiones
    usados = {}

    def puerto(n, lado, hacia_x):
        x, y, w, h = caja[n]
        slots = [sl for sl in SLOTS if sl < w - 3.0] + ([w - 5.0] if w > 60 else [])
        libres = [i for i in range(len(slots)) if i not in usados.setdefault((n, lado), set())]
        i = min(libres, key=lambda i: (abs(x + slots[i] - hacia_x), i))
        usados[(n, lado)].add(i)
        return x + slots[i], (y + h if lado == "abajo" else y)

    gutters = [col_x(c) + COL_W + COL_G * f for c in range(NCOL - 1) for f in (0.3, 0.5, 0.7)]
    g_usado = set()

    def gutter(cerca, via):
        lista = CARRILES_DER if via == "derecha" else gutters
        libres = [g for g in lista if g not in g_usado]
        g = libres[0] if via == "derecha" else min(libres, key=lambda g: (abs(g - cerca), g))
        g_usado.add(g)
        return g

    pedidos = {}

    def carril(c, cid):
        pedidos.setdefault(c, []).append(cid)
        return ("carril", c, cid)

    rutas = []
    for c in d["conexiones"]:
        cid, a, t = c["id"], c["desde"], c["hasta"]
        if t == "todas":
            continue
        ga, gt = fila_de[a][0], fila_de[t][0]
        xa, ya, wa, ha = caja[a]
        xt, yt, wt, ht = caja[t]
        via = c.get("via")
        if ga == gt and xt > xa and abs(xt - (xa + wa + COL_G)) < 0.1:
            ym = ya + ha / 2
            rutas.append((c, [(xa + wa, ym), (xt, ym)], (xa + wa, ym), "derecha"))
            continue
        if ga == gt:
            pa = puerto(a, "abajo", xt + wt / 2)
            pt = puerto(t, "abajo", xa + wa / 2)
            rutas.append((c, [pa, carril(ga, cid), ("x", pt[0]), pt], pa, "abajo"))
            continue
        baja = gt > ga
        la, lt = ("abajo", "arriba") if baja else ("arriba", "abajo")
        ca = ga if baja else ga - 1
        ct = gt - 1 if baja else gt
        if via == "derecha":
            pa = puerto(a, la, xa + wa)
            pt = puerto(t, lt, xt + wt / 2)
        else:
            pa = puerto(a, la, xt + wt / 2)
            pt = puerto(t, lt, xa + wa / 2)
        if ca == ct and via != "derecha":
            pts = [pa, carril(ca, cid), ("x", pt[0]), pt]
        else:
            g = gutter((pa[0] + pt[0]) / 2, via)
            pts = [pa, carril(ca, cid), ("x", g), carril(ct, cid + "b"), ("x", pt[0]), pt]
        rutas.append((c, pts, pa, la))

    ycarril = {}
    for cn, ids in pedidos.items():
        y0, y1 = canal(cn)
        for i, cid in enumerate(ids):
            ycarril[(cn, cid)] = y0 + (y1 - y0) * (i + 0.5) / len(ids)

    for c, puntos, pa, lado in rutas:
        pts, cur = [], None
        for p in puntos:
            if isinstance(p, tuple) and p and p[0] == "carril":
                cur = (cur[0], ycarril[(p[1], p[2])])
            elif isinstance(p, tuple) and p and p[0] == "x":
                cur = (p[1], cur[1])
            else:
                cur = p
            pts.append(cur)
        color, dash = TRAZOS[c["trazo"]]
        da = f' stroke-dasharray="{dash}"' if dash else ""
        s.add(f'<polyline points="{" ".join(f"{x:.2f},{y:.2f}" for x, y in pts)}" fill="none" '
              f'stroke="{color}" stroke-width="0.35"{da} marker-end="url(#f-{c["trazo"]})" data-con="{c["id"]}"/>')
        if c.get("rotulo"):
            if lado == "derecha":
                bx, by = pa[0] + 3.0, pa[1]
            else:
                bx, by = pa[0], (pa[1] + 2.3 if lado == "abajo" else pa[1] - 2.3)
            insignia(s, bx, by, c["id"], color)

    # lo que gobierna: las ideas, a todas las zonas
    for c in d["conexiones"]:
        if c["hasta"] != "todas":
            continue
        color, dash = TRAZOS[c["trazo"]]
        da = f' stroke-dasharray="{dash}"' if dash else ""
        ytop = (zona_rango["Z1"][0] + zona_rango["Z1"][1]) / 2
        s.add(f'<polyline points="{FRANJA_X1+2.0:.2f},{y_ideas-ZPAD:.2f} {FRANJA_X1+2.0:.2f},{y_ideas-ZPAD-3.0:.2f} '
              f'{SPINE_X:.2f},{y_ideas-ZPAD-3.0:.2f} {SPINE_X:.2f},{ytop:.2f}" fill="none" stroke="{color}" '
              f'stroke-width="0.35"{da} data-con="{c["id"]}"/>')
        for z in d["zonas"][1:]:
            z0, z1 = zona_rango[z["id"]]
            yb = (z0 + z1) / 2
            s.add(f'<polyline points="{SPINE_X:.2f},{yb:.2f} {FRANJA_X1+0.2:.2f},{yb:.2f}" fill="none" '
                  f'stroke="{color}" stroke-width="0.35"{da} marker-end="url(#f-{c["trazo"]})" data-con="{c["id"]}"/>')
        insignia(s, SPINE_X, y_ideas - ZPAD - 7.0, c["id"], color)

    # ------------------------------------------------ las vueltas y lo que gobierna (lista)
    x0, yv, yv1 = CAR_X0, y_ideas - ZPAD, PH - 7.0
    s.add(f'<rect x="{x0:.2f}" y="{yv:.2f}" width="{CAR_X1-x0:.2f}" height="{yv1-yv:.2f}" fill="#ffffff" '
          f'stroke="#c9c9c4" stroke-width="0.25" data-rol="vueltas"/>')
    yy = yv + 3.4
    s.texto(x0 + 1.4, yy, "Las vueltas y lo que gobierna", 2.2, True, extra='data-rol="vueltas"')
    yy += 3.4
    for c in d["conexiones"]:
        if not c.get("rotulo"):
            continue
        color = TRAZOS[c["trazo"]][0]
        insignia(s, x0 + 3.2, yy - 0.7, c["id"], color)
        yy = s.bloque(x0 + 6.6, yy, partir(c["rotulo"], 1.9, CAR_X1 - x0 - 8.0), 1.9, 2.3,
                      extra='data-rol="vueltas"') + 0.6
    if yy > yv1 + 0.5:
        raise SystemExit("la lista de vueltas no entra")

    # ------------------------------------------------ leyenda y rótulo
    yl = yi1 + 5.0
    s.texto(FRANJA_X0, yl, "Leyenda", 2.6, True, extra='data-rol="leyenda"')
    yl = s.bloque(FRANJA_X0, yl + 3.3, partir(d["leyenda"]["texto"], 2.0, 98.0), 2.0, 2.5,
                  extra='data-leyenda="1"') + 0.8
    for nombre, txt in d["leyenda"]["trazos"].items():
        color, dash = TRAZOS[nombre]
        da = f' stroke-dasharray="{dash}"' if dash else ""
        s.add(f'<polyline points="{FRANJA_X0:.2f},{yl-0.7:.2f} {FRANJA_X0+12:.2f},{yl-0.7:.2f}" fill="none" '
              f'stroke="{color}" stroke-width="0.35"{da} marker-end="url(#f-{nombre})" data-con="L-{nombre}"/>')
        s.texto(FRANJA_X0 + 14.0, yl, f"{nombre}: {txt}", 2.0, extra='data-leyenda="1"')
        yl += 2.8

    r = d["rotulo"]
    filas = [("Pieza", f'{r["pieza"]} · {r["nombre"]} · v{r["version"]} · {r["fecha"]}'),
             ("Fuente", f'{Path(d["documento"]).name}, v{d["version_documento"]} · sha256 {sha}'),
             ("Conocimiento", r["conocimiento"])]
    rx0, rx1 = 112.0, IDI_X1
    lineas = [(k, partir(v, 1.9, rx1 - rx0 - 21.0)) for k, v in filas]
    alto = sum(len(v) for _, v in lineas) * 2.4 + len(lineas) * 0.9 + 2.4
    y0 = PH - 7.0 - alto
    if y0 < yi1 + 2.0 or yl > PH - 6.0:
        raise SystemExit("la leyenda o el rótulo no entran")
    s.add(f'<rect x="{rx0:.2f}" y="{y0:.2f}" width="{rx1-rx0:.2f}" height="{alto:.2f}" fill="#ffffff" '
          f'stroke="{TINTA}" stroke-width="0.4" data-rol="rotulo"/>')
    yy = y0 + 2.9
    for k, v in lineas:
        s.texto(rx0 + 1.0, yy, k, 1.9, True, extra='data-rotulo="1"')
        yy = s.bloque(rx0 + 20.0, yy, v, 1.9, 2.4, extra='data-rotulo="1"') + 0.9

    s.add('</svg>')
    SVG.write_text("\n".join(s.out) + "\n", encoding="utf-8")
    print(f"SVG: {SVG.name} (documento sha256 {sha})")


def insignia(s, x, y, texto, color):
    w = ancho(texto, 1.8, True) + 1.4
    s.add(f'<rect x="{x-w/2:.2f}" y="{y-1.35:.2f}" width="{w:.2f}" height="2.7" rx="0.6" '
          f'fill="#ffffff" stroke="{color}" stroke-width="0.25" data-insignia="{texto}"/>')
    s.texto(x, y + 0.65, texto, 1.8, True, "middle", color, f'data-insignia="{texto}"')


def exportar_jpg():
    from PIL import Image
    png = SLICES / "Poster" / "AR-P00-poster-del-conjunto.tmp.png"
    subprocess.run(["nice", "-n", "10", "inkscape", str(SVG), "--export-type=png",
                    f"--export-filename={png}", "--export-width=3508", "--export-height=4961",
                    "--export-background=#ffffff", "--export-background-opacity=1"],
                   check=True, capture_output=True)
    im = Image.open(png).convert("RGB")
    im.save(JPG, "JPEG", quality=95, dpi=(300, 300))
    png.unlink()
    print(f"JPG: {JPG.name} {im.size}")


if __name__ == "__main__":
    generar()
    if "--jpg" in sys.argv:
        exportar_jpg()
