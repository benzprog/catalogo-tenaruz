# -*- coding: utf-8 -*-
"""CSS del playbook y el set de íconos de las destacadas."""

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html,body{background:#fff}
body{font-family:'Archivo',sans-serif;font-weight:400;color:#131313;
     -webkit-font-smoothing:antialiased}
/* El sistema tiene tres pesos: no hay 700. Un <b> suelto cae en bold y Chromium
   lo reemplaza por una fuente del sistema sin avisar. Se ancla en 600. */
b,strong{font-weight:600}
.hoja{width:210mm;height:297mm;position:relative;overflow:hidden;
      background:#F4F3F1;page-break-after:always;padding:20mm 18mm 16mm}
.hoja:last-child{page-break-after:auto}
.hoja.oscura{background:#131313;color:#F4F3F1}

/* ── encabezado y folio ─────────────────────────────────────────── */
.eyebrow{font-size:7pt;font-weight:500;letter-spacing:.16em;text-transform:uppercase;
         color:#8c8a86}
.oscura .eyebrow{color:#7d7a74}
.folio{position:absolute;left:18mm;right:18mm;bottom:10mm;display:flex;
       justify-content:space-between;font-size:6.5pt;letter-spacing:.14em;
       text-transform:uppercase;color:#a3a09b;border-top:.4pt solid #ddd9d2;padding-top:3mm}
.oscura .folio{color:#5f5c57;border-top-color:#2b2b2b}

h1{font-size:30pt;font-weight:600;letter-spacing:-.03em;line-height:1.02}
h2{font-size:23pt;font-weight:600;letter-spacing:-.03em;line-height:1.05;margin:2mm 0 0}
.bajada{font-size:10pt;line-height:1.5;color:#44423e;max-width:150mm;margin-top:4mm}
.oscura .bajada{color:#b8b4ad}
.bajada b{font-weight:600;color:#131313}
.filete{height:2.2pt;width:22mm;background:#FFCE1F;margin:6mm 0 0}
.regla-h{border-top:.6pt solid #131313;margin:7mm 0 0}

/* ── rótulos de bloque ──────────────────────────────────────────── */
.rotulo{font-size:7pt;font-weight:500;letter-spacing:.16em;text-transform:uppercase;
        color:#8c8a86;margin:8mm 0 3mm}
.oscura .rotulo{color:#7d7a74}

/* ── reglas y criterios ─────────────────────────────────────────── */
.chip{display:inline-block;font-size:6pt;font-weight:600;letter-spacing:.12em;
      text-transform:uppercase;padding:1.1mm 2.4mm;background:#131313;color:#F4F3F1;
      vertical-align:2.2mm}
.chip.linea{background:none;color:#131313;border:.6pt solid #131313}
ul.reglas{list-style:none;margin-top:2mm}
ul.reglas li{position:relative;padding-left:7mm;font-size:9.5pt;line-height:1.5;
             margin-bottom:3.4mm}
ul.reglas li:before{content:"";position:absolute;left:0;top:1.9mm;width:3.4mm;
                    height:2.2pt;background:#FFCE1F}
ul.reglas li b{font-weight:600}
ul.nunca li:before{background:#131313}

/* ── tablas ─────────────────────────────────────────────────────── */
table{width:100%;border-collapse:collapse;margin-top:2mm}
th{font-size:6.5pt;font-weight:500;letter-spacing:.14em;text-transform:uppercase;
   color:#8c8a86;text-align:left;padding:0 3mm 2mm 0;border-bottom:.6pt solid #131313}
td{font-size:9pt;line-height:1.4;padding:3mm 3mm 3mm 0;border-bottom:.4pt solid #ddd9d2;
   vertical-align:top}
td.dato{font-weight:500;letter-spacing:.14em;font-size:8pt;white-space:nowrap}
td.chico{font-size:8pt;color:#6b6862}
.oscura th{color:#7d7a74;border-bottom-color:#F4F3F1}
.oscura td{border-bottom-color:#2b2b2b}

/* ── muestras tipográficas ──────────────────────────────────────── */
.muestra{border-bottom:.4pt solid #ddd9d2;padding:4mm 0}
.muestra .meta{font-size:6.5pt;font-weight:500;letter-spacing:.14em;
               text-transform:uppercase;color:#8c8a86;margin-bottom:2mm}
.m-titular{font-size:19pt;font-weight:600;letter-spacing:-.03em}
.m-sub{font-size:11pt;font-weight:400}
.m-cuerpo{font-size:9.5pt;font-weight:400}
.m-dato{font-size:9pt;font-weight:500;letter-spacing:.16em}
.muestra .nota{font-size:8pt;color:#6b6862;margin-top:1.6mm}

/* ── paleta ─────────────────────────────────────────────────────── */
.paleta{display:flex;gap:4mm;margin-top:3mm}
.swatch{flex:1}
.swatch .caja{height:38mm;border:.4pt solid #ddd9d2;position:relative}
.swatch .nom{font-size:9.5pt;font-weight:600;margin-top:2.5mm}
.swatch .hex{font-size:7.5pt;font-weight:500;letter-spacing:.14em;color:#6b6862;
             margin-top:.8mm}
.swatch .uso{font-size:8pt;line-height:1.4;color:#6b6862;margin-top:1.8mm}

/* ── barra de presupuesto de amarillo ───────────────────────────── */
.barra{height:7mm;background:#131313;position:relative;margin-top:3mm}
.barra i{position:absolute;left:0;top:0;bottom:0;width:10%;background:#FFCE1F}
.barra span{position:absolute;right:2.5mm;top:1.6mm;font-size:7pt;font-weight:500;
            letter-spacing:.12em;color:#F4F3F1}

/* ── grilla de dos columnas ─────────────────────────────────────── */
.dos{display:flex;gap:9mm}
.dos > *{flex:1;min-width:0}

/* ── tarjetas ───────────────────────────────────────────────────── */
.tarjeta{border:.4pt solid #ddd9d2;padding:4.5mm;background:#fff}
.tarjeta .t{font-size:10pt;font-weight:600}
.tarjeta .d{font-size:8.5pt;line-height:1.45;color:#56534e;margin-top:1.8mm}
.tarjeta.negra{background:#131313;border-color:#131313;color:#F4F3F1}
.tarjeta.negra .d{color:#a8a49d}
.tarjeta.amarilla{background:#FFCE1F;border-color:#FFCE1F}
.tarjeta.amarilla .d{color:#4a3f08}

/* ── antes / después ────────────────────────────────────────────── */
.par{display:flex;gap:0;border-bottom:.4pt solid #ddd9d2}
.par > div{flex:1;padding:3.4mm 4mm 3.4mm 0;font-size:8.8pt;line-height:1.45}
.par .mal{color:#9a968f;text-decoration:line-through;text-decoration-thickness:.4pt}
.par .bien{font-weight:500;padding-left:5mm;border-left:.4pt solid #ddd9d2}

/* ── destacadas ─────────────────────────────────────────────────── */
.dests{display:flex;flex-wrap:wrap;gap:4mm;margin-top:3mm}
.dest{width:28mm;text-align:center}
.dest .c{width:28mm;height:28mm;border-radius:50%;background:#131313;
         display:flex;align-items:center;justify-content:center}
.dest.am .c{background:#FFCE1F}
.dest .l{font-size:6.5pt;font-weight:500;letter-spacing:.12em;text-transform:uppercase;
         margin-top:2.2mm;color:#56534e}

/* ── checklist ──────────────────────────────────────────────────── */
ul.check{list-style:none;margin-top:3mm}
ul.check li{position:relative;padding-left:9mm;font-size:10pt;line-height:1.45;
            margin-bottom:5.2mm}
ul.check li:before{content:"";position:absolute;left:0;top:.2mm;width:4.6mm;height:4.6mm;
                   border:.7pt solid #131313}

/* ── portada ────────────────────────────────────────────────────── */
.portada{display:flex;flex-direction:column;justify-content:space-between;
         padding:22mm 18mm 16mm}
.portada img.logo{width:52mm;display:block}
.portada h1{font-size:44pt;margin-top:0}
.puntos{display:flex;gap:2.2mm;margin-bottom:9mm}
.puntos i{width:2.6mm;height:2.6mm;border-radius:50%;background:#3a3a3a}
.puntos i.on{background:#FFCE1F}
.cierre-dato{font-size:8pt;letter-spacing:.14em;text-transform:uppercase;color:#7d7a74}
.contacto{font-size:13pt;font-weight:600;margin-top:1.5mm}
/* ── combinaciones de color ─────────────────────────────────────── */
.combos{display:flex;flex-wrap:wrap;gap:3mm;margin-top:3mm}
.combo{width:52mm}
.combo .m{height:17mm;display:flex;align-items:center;justify-content:center;
          font-size:10pt;font-weight:600;border:.4pt solid #ddd9d2}
.combo .l{font-size:7.5pt;color:#56534e;margin-top:1.6mm;display:flex;
          justify-content:space-between;align-items:baseline}
.combo .v{font-size:6.5pt;font-weight:600;letter-spacing:.1em;text-transform:uppercase}
.combo .v.si{color:#131313}
.combo .v.no{color:#b3261e}

/* ── palabras prohibidas ────────────────────────────────────────── */
.pal{display:flex;flex-wrap:wrap;gap:2mm;margin-top:3mm}
.pal span{font-size:8.5pt;padding:1.4mm 3mm;border:.4pt solid #c9c5be;color:#8a867f;
          text-decoration:line-through;text-decoration-thickness:.4pt}

/* ── diagrama de carrusel ───────────────────────────────────────── */
.placas{display:flex;gap:3mm;margin-top:3mm}
.placa{flex:1;aspect-ratio:4/5;border:.4pt solid #ddd9d2;display:flex;
       flex-direction:column;justify-content:space-between;padding:3mm}
.placa.oscura{background:#131313;border-color:#131313;color:#F4F3F1}
.placa.amarilla{background:#FFCE1F;border-color:#FFCE1F}
.placa .n{font-size:7pt;font-weight:500;letter-spacing:.14em;opacity:.65}
.placa .r{font-size:9.5pt;font-weight:600;letter-spacing:-.02em}

/* ── las que más se caen ────────────────────────────────────────── */
.caen{display:flex;gap:4mm;margin-top:3mm}
.caen > div{flex:1;border-top:2.2pt solid #FFCE1F;padding-top:3mm}
.caen .t{font-size:11pt;font-weight:600}
.caen .d{font-size:8.5pt;line-height:1.45;color:#56534e;margin-top:1.6mm}
"""

ICONOS = {
    "Horarios": '<circle cx="12" cy="12" r="8"/><path d="M12 8v4.2l2.8 1.7"/>',
    "Envíos": '<path d="M3 7h10v8H3z"/><path d="M13 10h4l3 3v2h-7z"/>'
              '<circle cx="7" cy="17" r="1.6"/><circle cx="17" cy="17" r="1.6"/>',
    "Nosotros": '<path d="M9.2 16.5h5.6"/><path d="M10 19h4"/>'
                '<path d="M12 4a5.4 5.4 0 0 0-3.2 9.7c.4.3.6.8.6 1.3h5.2c0-.5.2-1 .6-1.3'
                'A5.4 5.4 0 0 0 12 4z"/>',
    "Clientes": '<circle cx="9" cy="9.5" r="2.8"/>'
                '<path d="M3.8 18.5c0-2.6 2.3-4.4 5.2-4.4s5.2 1.8 5.2 4.4"/>'
                '<path d="M16 7.2a2.6 2.6 0 0 1 0 5"/><path d="M17 14.4c2 .5 3.4 1.9 3.4 4.1"/>',
    "Tienda": '<path d="M6 8h12l-1 11H7z"/><path d="M9.2 8V6.4a2.8 2.8 0 0 1 5.6 0V8"/>',
    "Productos": '<path d="M12 3.6 20 8v8l-8 4.4L4 16V8z"/><path d="M4 8l8 4.4L20 8"/>'
                 '<path d="M12 12.4V20.4"/>',
    "Promos": '<path d="M12.4 3.6H20V11l-8.6 8.6a1.4 1.4 0 0 1-2 0l-5.4-5.4a1.4 1.4 0 0 1 0-2z"/>'
              '<circle cx="16.3" cy="7.7" r="1.1"/>',
    "Preguntas": '<circle cx="12" cy="12" r="8"/>'
                 '<path d="M10 9.8a2.1 2.1 0 1 1 2.6 2.1c-.5.2-.8.6-.8 1.2v.5"/>'
                 '<circle cx="12" cy="16.2" r=".7" fill="currentColor" stroke="none"/>',
}


def icono(nombre, color="#F4F3F1", tam="13mm"):
    return (f'<svg viewBox="0 0 24 24" width="{tam}" height="{tam}" fill="none" '
            f'stroke="{color}" stroke-width="1.3" stroke-linecap="round" '
            f'stroke-linejoin="round">{ICONOS[nombre]}</svg>')


def flecha(color="#131313", tam="3.4mm"):
    """Archivo no trae U+2192: si se escribe →, Chromium mete una fuente del
    sistema sin avisar. La flecha va siempre en SVG."""
    return ('<svg viewBox="0 0 24 24" style="width:%s;height:%s;vertical-align:-.3mm" '
            'fill="none" stroke="%s" stroke-width="2" stroke-linecap="round" '
            'stroke-linejoin="round"><path d="M4 12h15"/><path d="M13 6l6 6-6 6"/>'
            '</svg>' % (tam, tam, color))


CSS += """
/* ── reglas duras ───────────────────────────────────────────────── */
.dura{border-top:2.2pt solid #FFCE1F;padding-top:3.5mm;margin-top:7mm}
.dura .cab{display:flex;justify-content:space-between;align-items:baseline}
.dura .cab .t{font-size:14pt;font-weight:600;letter-spacing:-.02em}
.dura .cab .c{font-size:6.5pt;font-weight:500;letter-spacing:.14em;
              text-transform:uppercase;color:#8c8a86}
.dura .x{font-size:9.5pt;line-height:1.5;margin-top:2mm;max-width:155mm}
.dura ul.reglas{margin-top:2.5mm}
.dura ul.reglas li{font-size:8.8pt;margin-bottom:2.2mm}
.oscura ul.check li{color:#F4F3F1}
.oscura ul.check li:before{border-color:#6c6962}
"""
