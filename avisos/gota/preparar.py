"""Saca las fotos de la GOTA del PDF de Canva y las deja listas para la pieza nueva."""
import sys, pathlib
import numpy as np
from PIL import Image, ImageFilter

ORIG, SALIDA = pathlib.Path(sys.argv[1]), pathlib.Path(sys.argv[2])
SALIDA.mkdir(parents=True, exist_ok=True)

par = Image.open(ORIG / "pg2-000.png").convert("RGB")      # las dos fotos de ambiente, pegadas
rgb = Image.open(ORIG / "pg2-001.png").convert("RGB")      # el producto recortado
alfa = Image.open(ORIG / "pg2-002.png").convert("L")

# ── dónde termina la marca de agua ajena de la foto derecha ────────────────────
a = np.array(par.convert("L"))
franja = a[:40, 850:996]
oscuro = (franja < 110).sum(axis=1)
ultima = max([y for y in range(40) if oscuro[y] > 0], default=-1)
print("marca de agua: última fila oscura y =", ultima, "| por fila:", oscuro[:14].tolist())

CORTE = ultima + 4
izq = par.crop((0, 0, par.width // 2, par.height))
der = par.crop((par.width // 2, CORTE, par.width, par.height))
izq.save(SALIDA / "ambiente_izq.png")
der.save(SALIDA / "ambiente_der.png")
par.crop((0, CORTE, par.width, par.height)).save(SALIDA / "ambiente_par.png")
print("izq", izq.size, "| der", der.size)

# ── el producto: recorte ajustado al objeto, sin aire de más ──────────────────
m = np.array(alfa)
ys, xs = np.nonzero(m > 20)
caja = (xs.min(), ys.min(), xs.max() + 1, ys.max() + 1)
prod = rgb.copy(); prod.putalpha(alfa)
prod = prod.crop(caja)
prod.save(SALIDA / "producto.png")
print("producto recortado", prod.size, "caja", caja)
