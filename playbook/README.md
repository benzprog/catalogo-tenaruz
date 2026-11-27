# Playbook de marca de Pana

Seis hojas A4 con lo que hay que saber para hacer una pieza: con qué letra, con
qué colores, cómo se habla y las tres reglas que se revisan siempre.

```bash
python3 playbook.py     # -> PANA_PLAYBOOK.pdf
```

Reemplaza a `pana_presentacion.pdf`, la propuesta de dirección visual de NG
Digital. De ahí salen la paleta, la escala tipográfica y los cuatro pilares; lo
que cambia es el modo: aquello presentaba un camino, esto dice cómo se hace.

## De dónde sale cada cosa

- **Paleta y escala tipográfica**: medidas de la propuesta (`04 — Gramática visual`).
  Carbón `#131313`, blanco cálido `#F4F3F1`, amarillo `#FFCE1F`.
- **Archivo**: es la tipografía de la identidad, la misma que trae embebida la
  propuesta y la que usan los flyers. Sale de `../flyers/fonts/`.
- **Contacto**: del pie de la lista mayorista de octubre. WhatsApp 11-6288-3659 y
  `panailuminacion@gmail.com`. El 11 4176-4205 está fuera de uso.
- **4K, info de valor y WhatsApp primero**: son los tres pedidos nuevos y por eso
  tienen hoja propia.

## Dos trampas que ya costaron

- **Archivo no trae la flecha `→`** (U+2192). Si se escribe, Chromium mete una
  fuente del sistema sin avisar y aparece LiberationSans en `pdffonts`. La flecha
  va en SVG: `estilo.flecha()`.
- **No hay peso 700.** Un `<b>` suelto cae en bold y pasa lo mismo. En el CSS está
  anclado: `b,strong{font-weight:600}`.

Después de generar conviene mirar `pdffonts PANA_PLAYBOOK.pdf`: tienen que salir
tres Archivo y nada más.

## Archivos

| | |
|---|---|
| `playbook.py` | arma las seis hojas |
| `contenido.py` | el texto. Para cambiar una regla, se cambia acá |
| `estilo.py` | el CSS y los íconos |
| `comun.py` | fuentes embebidas, logo y el render con Chromium |

## Horarios: hay tres versiones dando vueltas

El playbook dice **lunes a viernes de 10 a 17**, que es lo que figura en la lista
mayorista de octubre. La propuesta de NG Digital dice *9 a 17* y
`../flyers/lista_mensual.py` dice *9:30 a 16:30*. Conviene unificar: si el bueno es
otro, se cambia `HORARIO` en `contenido.py`.
