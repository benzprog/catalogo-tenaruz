"""Piezas compartidas del playbook: fuentes embebidas, logo y render a PDF.

El HTML queda autocontenido (fuentes y logo en base64) para que Chromium no
dependa de nada externo y la A4 salga vectorial con Archivo adentro.
"""
import base64
import json
import pathlib
import subprocess

BASE = pathlib.Path(__file__).parent
RAIZ = BASE.parent
FONTS = RAIZ / "flyers" / "fonts"
LOGOS = RAIZ / "flyers" / "logos"

# Los tres colores de la marca, medidos de la propuesta de dirección visual.
CARBON = "#131313"
BLANCO = "#F4F3F1"
AMARILLO = "#FFCE1F"


def _b64(ruta):
    return base64.b64encode(pathlib.Path(ruta).read_bytes()).decode()


def cara(archivo, peso):
    return (f"@font-face{{font-family:'Archivo';font-style:normal;font-weight:{peso};"
            f"src:url(data:font/ttf;base64,{_b64(FONTS / archivo)}) format('truetype');}}")


# Tres pesos: son los que admite el sistema. El Bold queda fuera a propósito.
CARAS = "".join([
    cara("Archivo-Regular.ttf", 400),
    cara("Archivo-Medium.ttf", 500),
    cara("Archivo-SemiBold.ttf", 600),
])


def logo(archivo="pana_claro.png"):
    return f"data:image/png;base64,{_b64(LOGOS / archivo)}"


def render(html, salida):
    """Escribe <salida>.pdf en esta carpeta a partir del HTML."""
    fuente = BASE / f"_{salida}.html"
    fuente.write_text(html, encoding="utf-8")
    guion = BASE / "_render.js"
    guion.write_text("""
const { chromium } = require('playwright');
(async () => {
  const [entrada, salida] = process.argv.slice(2);
  const b = await chromium.launch();
  const pg = await b.newPage();
  await pg.goto('file://' + entrada, { waitUntil: 'load' });
  await pg.evaluate(() => document.fonts.ready);
  await pg.pdf({ path: salida, width: '210mm', height: '297mm',
                 printBackground: true,
                 margin: { top: '0', bottom: '0', left: '0', right: '0' } });
  await b.close();
})();
""", encoding="utf-8")
    destino = BASE / f"{salida}.pdf"
    subprocess.run(["node", str(guion), str(fuente), str(destino)],
                   check=True, cwd=str(RAIZ))
    guion.unlink()
    print(f"{destino.name}: listo")
    return destino
