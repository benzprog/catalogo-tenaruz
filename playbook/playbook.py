# -*- coding: utf-8 -*-
"""Arma PANA_PLAYBOOK.pdf: seis hojas A4.

    python3 playbook.py

Tipografía, color, qué comunicar y las tres reglas duras. El texto vive en
contenido.py y el CSS en estilo.py.
"""
import contenido as C
import estilo
from comun import CARAS, logo, render

SALIDA = "PANA_PLAYBOOK"
_folio = []


def hoja(cuerpo, oscura=False, clase=""):
    _folio.append(1)
    n = len(_folio)
    pie = (f'<div class="folio"><span>Pana Iluminación · Playbook de marca</span>'
           f'<span>{n:02d}</span></div>') if n > 1 else ""
    return (f'<section class="hoja{" oscura" if oscura else ""}{clase}">'
            f'{cuerpo}{pie}</section>')


def cabeza(s):
    return (f'<div class="eyebrow">{s["n"]} — {s["titulo"]}</div>'
            f'<h2>{s["titulo"]}</h2><div class="filete"></div>'
            f'<p class="bajada">{s["bajada"]}</p>')


def reglas(items, clase=""):
    return '<ul class="reglas %s">%s</ul>' % (
        clase, "".join(f"<li>{t}</li>" for t in items))


def rotulo(t):
    return f'<div class="rotulo">{t}</div>'


# ══════════════════════════════════════════════════════════════ 1 · portada
P = C.PORTADA
portada = hoja(f"""
  <div>
    <div class="puntos"><i class="on"></i><i class="on"></i><i class="on"></i>
      <i></i><i></i><i></i></div>
    <img class="logo" src="{logo('pana_claro.png')}" alt="Pana Iluminación">
  </div>
  <div>
    <h1>{P['titulo']}</h1>
    <div class="filete" style="margin-top:8mm"></div>
    <p class="bajada" style="max-width:112mm">{P['bajada']}</p>
    <div style="display:flex;justify-content:space-between;margin-top:22mm"
         class="cierre-dato">
      <span>{P['pie_izq']}</span><span>{P['pie_der']}</span>
    </div>
  </div>""", oscura=True, clase=" portada")

# ══════════════════════════════════════════════════════════ 2 · tipografía
s = C.TIPOGRAFIA
clases = {"Titular": "m-titular", "Subtítulo": "m-sub",
          "Cuerpo": "m-cuerpo", "Dato técnico": "m-dato"}
muestras = "".join(
    f'<div class="muestra"><div class="meta">{rol} · {peso}'
    f'{" · " + tr if tr != "normal" else ""}</div>'
    f'<div class="{clases[rol]}">{txt}</div>'
    f'<div class="nota">{nota}</div></div>'
    for rol, peso, tr, txt, nota in s["escala"])
tipo = hoja(cabeza(s) + reglas(s["reglas"]) + rotulo("Los cuatro tamaños") + muestras +
            rotulo("Lo que no se hace") + reglas(s["nunca"], "nunca"))

# ══════════════════════════════════════════════════════════════ 3 · color
s = C.COLOR
sw = "".join(
    f'<div class="swatch"><div class="caja" style="background:{hx}'
    f'{";border-color:#131313" if hx.upper() == "#131313" else ""}"></div>'
    f'<div class="nom">{nom}</div><div class="hex">{hx} · {rol}</div>'
    f'<div class="uso">{uso}</div></div>'
    for nom, hx, rol, uso in s["paleta"])
combos = "".join(
    f'<div class="combo"><div class="m" style="background:{fondo};color:{tinta}'
    f'{";border-color:#131313" if fondo.upper() == "#131313" else ""}">Aa</div>'
    f'<div class="l"><span>{eti}</span>'
    f'<span class="v {"si" if ok else "no"}">{"Sí" if ok else "No"}</span></div></div>'
    for fondo, tinta, eti, ok in s["combina"])
color = hoja(cabeza(s) + f'<div class="paleta">{sw}</div>' +
             rotulo("Cuánto amarillo entra") +
             '<div class="barra"><i></i><span>10% MÁXIMO</span></div>' +
             reglas(s["reglas"]) +
             rotulo("Qué va sobre qué") + f'<div class="combos">{combos}</div>' + f'<p class="bajada" style="font-size:8.5pt;margin-top:4mm">' + s["nota_combina"] + "</p>")

# ══════════════════════════════════════════════════════════ 4 · qué comunicar
s = C.TONO
pares = ('<div class="par"><div class="eyebrow">Así no</div>'
         '<div class="eyebrow bien" style="font-weight:500">Así sí</div></div>')
pares += "".join(f'<div class="par"><div class="mal">{m}</div>'
                 f'<div class="bien">{b}</div></div>' for m, b in s["antes_despues"])
tono = hoja(cabeza(s) + reglas(s["reglas"]) +
            rotulo("Lo mismo, dicho bien") + pares +
            rotulo("Palabras que no usamos") +
            '<div class="pal">%s</div>' % "".join(
                f"<span>{w}</span>" for w in s["prohibidas"]))

# ══════════════════════════════════════════════════════ 5 · reglas duras
s = C.DURAS
bl = ""
for titulo, cuando, texto, detalle in s["bloques"]:
    bl += (f'<div class="dura"><div class="cab"><span class="t">{titulo}</span>'
           f'<span class="c">{cuando}</span></div>'
           f'<p class="x">{texto}</p>{reglas(detalle)}</div>')
exp = "".join(f'<tr><td style="font-weight:500">{a}</td>'
              f'<td class="dato">{b}</td></tr>' for a, b in s["exports"])
duras = hoja(cabeza(s) + bl + rotulo("En qué medidas se guarda") + f'<table>{exp}</table>')

# ══════════════════════════════════════════════════════════════ 6 · cierre
chk = "".join(f"<li>{t}</li>" for t in C.CHECKLIST)
cierre = hoja(f"""
  <div style="height:100%;padding-bottom:9mm;display:flex;flex-direction:column;
              justify-content:space-between">
    <div>
      <img src="{logo('pana_claro.png')}" style="width:40mm">
      <div class="rotulo" style="margin-top:12mm">Antes de publicar, revisá</div>
      <ul class="check">{chk}</ul>
    </div>
    <div>
      <div class="eyebrow">Todo termina acá</div>
      <div class="contacto" style="font-size:24pt;letter-spacing:-.03em">
        WhatsApp {C.WPP}</div>
      <div class="filete" style="margin-top:5mm"></div>
      <p class="bajada" style="max-width:110mm">{C.MAIL}<br>{C.HORARIO}</p>
    </div>
  </div>""", oscura=True)

HTML = ("<!doctype html><html lang='es'><head><meta charset='utf-8'>"
        "<title>Pana Iluminación · Playbook de marca</title>"
        f"<style>{CARAS}{estilo.CSS}</style></head><body>"
        + portada + tipo + color + tono + duras + cierre +
        "</body></html>")

if __name__ == "__main__":
    render(HTML, SALIDA)
    print(f"{len(_folio)} páginas")
