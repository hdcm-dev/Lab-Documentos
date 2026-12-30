"""Exporta un documento Markdown del análisis a PDF, como lo muestra GitHub.

Uso, desde Slices/:
    python3 Generadores/exportar_documento_pdf.py ../Analisis-Arquitectura-Dot-NET-General.md ../Analisis-Arquitectura-Dot-NET-General.pdf

- El Markdown pasa a HTML con markdown-it-py (CommonMark, tablas y tachado), con las anclas de los títulos armadas
  como las arma GitHub: el índice y los enlaces internos funcionan dentro del PDF.
- Los bloques ```mermaid se dibujan con Mermaid, de versión fija (MERMAID_VERSION). Se baja una vez con curl -4 a una
  caché local y se comprueba por sha256, como las fuentes de fuentes_locales.py: chromium no sale a la red.
- Los enlaces relativos a otros archivos del repositorio pasan a su dirección en GitHub (rama main), porque fuera del
  repositorio no llevan a ningún lado.
- Los bloques <details> se imprimen abiertos.
- El PDF sale de chromium sin el encabezado ni el pie del navegador, que llevarían la ruta local del archivo.
- Si un diagrama no se puede dibujar, el guion falla y dice cuál: el PDF no sale con un diagrama roto.
"""
import hashlib
import html
import re
import subprocess
import sys
import tempfile
from pathlib import Path

from markdown_it import MarkdownIt

MERMAID_VERSION = "11.4.1"
MERMAID_SHA256 = "a43bc1afd446f9c4cc66ac5dd45d02e8d65e26fc5344ec0ef787f88d6ddb6f9e"
CACHE = Path.home() / ".cache" / "lab-documentos"
REPO_WEB = "https://github.com/hdcm-dev/Lab-Documentos/blob/main/"

CSS = """
@page { size: A4; margin: 16mm 15mm 17mm; }
html { -webkit-print-color-adjust: exact; print-color-adjust: exact; }
body { font-family: "DejaVu Sans", "Liberation Sans", Arial, sans-serif; font-size: 10pt; line-height: 1.45; color: #1f2328; }
h1 { font-size: 19pt; border-bottom: 1px solid #d0d7de; padding-bottom: .2em; margin: 0 0 .5em; }
h2 { font-size: 15pt; border-bottom: 1px solid #d0d7de; padding-bottom: .15em; margin-top: 1.4em; break-before: page; }
h2.sin-salto { break-before: auto; }
h3 { font-size: 12.5pt; margin-top: 1.3em; }
h4 { font-size: 11pt; margin-top: 1.1em; }
h1, h2, h3, h4, h5 { break-after: avoid; line-height: 1.25; }
p, li { orphans: 3; widows: 3; }
a { color: #0969da; text-decoration: none; }
blockquote { margin: .6em 0; padding: 0 1em; color: #4b535c; border-left: .25em solid #d0d7de; }
table { border-collapse: collapse; font-size: 8.6pt; margin: .6em 0; }
th, td { border: 1px solid #d0d7de; padding: 3px 6px; vertical-align: top; }
th { background: #f6f8fa; }
tr { break-inside: avoid; }
code { font-family: "DejaVu Sans Mono", "Liberation Mono", monospace; font-size: 88%; background: #f2f4f6; padding: .1em .3em; border-radius: 3px; }
pre { background: #f6f8fa; padding: 8px 10px; border-radius: 4px; font-size: 8.2pt; line-height: 1.35;
      white-space: pre-wrap; overflow-wrap: anywhere; }
pre code { background: none; padding: 0; font-size: 100%; }
pre.mermaid { background: none; text-align: center; break-inside: avoid; padding: 4px 0; }
pre.mermaid svg { max-width: 100%; height: auto; }
hr { border: 0; border-top: 1px solid #d0d7de; }
"""


def mermaid_js():
    f = CACHE / f"mermaid-{MERMAID_VERSION}.min.js"
    if not f.exists():
        CACHE.mkdir(parents=True, exist_ok=True)
        subprocess.run(["curl", "-4", "-sS", "-f", "-o", str(f),
                        f"https://cdn.jsdelivr.net/npm/mermaid@{MERMAID_VERSION}/dist/mermaid.min.js"], check=True)
    datos = f.read_bytes()
    if hashlib.sha256(datos).hexdigest() != MERMAID_SHA256:
        raise SystemExit(f"{f}: la huella no coincide con MERMAID_SHA256; borralo y volvé a correr")
    return datos.decode("utf-8")


class Anclas:
    """Las anclas de los títulos, como las arma GitHub (github-slugger)."""

    def __init__(self):
        self.vistas = {}

    def __call__(self, texto):
        base = re.sub(r"[^\w\- ]", "", texto.lower()).replace(" ", "-")  # \w es Unicode: conserva acentos y eñes
        ancla = base
        while ancla in self.vistas:
            self.vistas[base] += 1
            ancla = f"{base}-{self.vistas[base]}"
        self.vistas[ancla] = 0
        return ancla


def texto_plano(inline):
    return "".join(c.content for c in (inline.children or []) if c.type in ("text", "code_inline"))


def a_html(md_path):
    texto = md_path.read_text(encoding="utf-8")
    raiz = Path(subprocess.run(["git", "-C", str(md_path.parent), "rev-parse", "--show-toplevel"],
                               capture_output=True, text=True, check=True).stdout.strip())
    md = MarkdownIt("commonmark", {"html": True}).enable(["table", "strikethrough"])
    defecto = md.renderer.rules.get("fence")

    def fence(tokens, idx, options, env):
        t = tokens[idx]
        if t.info.strip() == "mermaid":
            return f'<pre class="mermaid">{html.escape(t.content)}</pre>\n'
        return defecto(tokens, idx, options, env)

    md.renderer.rules["fence"] = fence
    tokens = md.parse(texto)
    anclas, titulo, primer_h2 = Anclas(), None, True
    for i, t in enumerate(tokens):
        if t.type == "heading_open":
            plano = texto_plano(tokens[i + 1])
            t.attrSet("id", anclas(plano))
            if t.tag == "h1" and titulo is None:
                titulo = plano
            if t.tag == "h2" and primer_h2:
                t.attrSet("class", "sin-salto")
                primer_h2 = False
        if t.type == "inline":
            for c in t.children or []:
                if c.type != "link_open":
                    continue
                href = c.attrGet("href") or ""
                if not href or href.startswith("#") or re.match(r"^[a-z][a-z0-9+.-]*:", href, re.I):
                    continue
                camino, _, frag = href.partition("#")
                destino = (md_path.parent / camino).resolve()
                if destino == md_path.resolve():
                    c.attrSet("href", "#" + frag if frag else "#")
                    continue
                try:
                    rel = destino.relative_to(raiz).as_posix()
                except ValueError:
                    continue
                c.attrSet("href", REPO_WEB + rel + ("#" + frag if frag else ""))
    cuerpo = md.renderer.render(tokens, md.options, {})
    return titulo or md_path.stem, cuerpo


def pagina(titulo, cuerpo, js):
    return f"""<!doctype html>
<html lang="es"><head><meta charset="utf-8"><title>{html.escape(titulo)}</title><style>{CSS}</style></head>
<body><main>{cuerpo}</main>
<script>{js}</script>
<script>
document.querySelectorAll('details').forEach(d => d.open = true);
mermaid.initialize({{ startOnLoad: false, theme: 'neutral', securityLevel: 'strict' }});
mermaid.run({{ querySelector: 'pre.mermaid', suppressErrors: true }}).finally(() => {{ document.body.dataset.listo = '1'; }});
</script></body></html>"""


def chromium(html_path, perfil, *opciones):
    return subprocess.run(["chromium", "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
                           "--virtual-time-budget=120000", f"--user-data-dir={perfil}", *opciones, html_path.as_uri()],
                          capture_output=True, text=True, timeout=600)


def main():
    if len(sys.argv) != 3:
        raise SystemExit(__doc__)
    md_path, salida = Path(sys.argv[1]).resolve(), Path(sys.argv[2]).resolve()
    titulo, cuerpo = a_html(md_path)
    diagramas = cuerpo.count('<pre class="mermaid">')
    with tempfile.TemporaryDirectory() as tmp:
        h = Path(tmp) / "documento.html"
        h.write_text(pagina(titulo, cuerpo, mermaid_js()), encoding="utf-8")
        dom = chromium(h, Path(tmp) / "perfil", "--dump-dom").stdout
        principal = dom.split("<script", 1)[0]  # el texto de la biblioteca también dice «Syntax error in text»
        dibujados = len(re.findall(r'<pre class="mermaid"[^>]*data-processed="true"', principal))
        rotos = re.findall(r'aria-roledescription="error"|Syntax error in text', principal)
        if dibujados != diagramas or rotos or 'data-listo="1"' not in dom:
            raise SystemExit(f"Mermaid: {dibujados} de {diagramas} diagramas dibujados, {len(rotos)} con error "
                             f"(listo={'sí' if 'data-listo' in dom else 'no'})")
        chromium(h, Path(tmp) / "perfil", f"--print-to-pdf={salida}")
    print(f"{salida.name}: {salida.stat().st_size // 1024} KB · {diagramas} diagramas Mermaid dibujados")


if __name__ == "__main__":
    main()
