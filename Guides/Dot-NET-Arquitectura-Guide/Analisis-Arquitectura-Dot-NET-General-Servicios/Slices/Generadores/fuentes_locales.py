"""Las fuentes de la presentación como archivos locales, para que chromium no salga a la red.

Chromium en modo headless con --virtual-time-budget espera a que termine cada pedido de red. Si la red no responde
(por ejemplo, una ruta IPv6 caída), la captura y el PDF se cuelgan sin error. Por eso los generadores no le pasan a
chromium los enlaces de Google Fonts: este módulo baja cada hoja de estilos y sus archivos de fuente con Python,
los guarda en una caché local y devuelve un <style> que apunta a esos archivos.

Si una fuente no se puede bajar, queda el enlace original, que es lo que hacían los generadores antes.
"""
import hashlib
import re
import tempfile
import urllib.request
from pathlib import Path

# Con el agente de un navegador actual, Google Fonts sirve woff2; sin él, sirve formatos más viejos.
AGENTE = "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/130.0 Safari/537.36"
CACHE = Path(tempfile.gettempdir()) / "presentaciones-fuentes"


def _bajar(url):
    destino = CACHE / hashlib.sha256(url.encode("utf-8")).hexdigest()[:32]
    if not destino.exists():
        pedido = urllib.request.Request(url, headers={"User-Agent": AGENTE})
        with urllib.request.urlopen(pedido, timeout=30) as respuesta:
            datos = respuesta.read()
        CACHE.mkdir(parents=True, exist_ok=True)
        temporal = destino.with_suffix(".parcial")
        temporal.write_bytes(datos)
        temporal.replace(destino)
    return destino


def cabecera_de_fuentes(deck):
    """Devuelve el HTML de las fuentes del índice: <style> con archivos locales o, si falla, el <link> original."""
    partes = []
    for cara in deck.get("faces", {}).values():
        href = cara.get("href")
        if not href:
            continue
        try:
            hoja = _bajar(href).read_text(encoding="utf-8")
            hoja = re.sub(r"url\((https://[^)]+)\)", lambda m: f"url({_bajar(m.group(1)).as_uri()})", hoja)
            partes.append(f"<style>{hoja}</style>")
        except OSError:
            partes.append(f'<link rel="stylesheet" href="{href}">')
    return "".join(partes)
