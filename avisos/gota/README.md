# Fotos de la GOTA

El aplique de pared GOTA: madera Legna, pieza única, brazo flexible cromado,
para lámparas LED dicroicas de 3W, 5W, 7W y 10W. **No está en el catálogo
técnico ni en las listas**: estas fotos y esa descripción son todo lo que hay.

```bash
python3 preparar.py <carpeta-con-las-imagenes-del-pdf> fotos/
```

Las saca de la página 2 de `PANA_2.pdf`, el carrusel hecho en Canva.

## Qué hay en `fotos/`

| | | |
|---|---|---|
| `ambiente_par.png` | 996 × 558 | Las dos tomas de ambiente juntas, como venían |
| `ambiente_izq.png` | 498 × 571 | La izquierda sola |
| `ambiente_der.png` | 498 × 558 | La derecha sola |
| `producto.png` | 313 × 314 | El producto recortado, con alfa |

## Dos cosas a tener en cuenta

- **La toma de la derecha traía la marca de agua de otro** («…Home Design») en el
  borde de arriba. El script la busca midiendo píxeles oscuros sobre la pared
  clara y corta cuatro filas más abajo de la última. En el Canva quedaba tapada
  por el encuadre, pero si la foto se vuelve a ubicar, reaparece.
- **Son chicas.** El producto recortado tiene 313 px de lado: para una placa de
  1080 eso es agrandar casi al triple y se nota. Para publicar hay que conseguir
  el original del proveedor.

## Por qué quedó acá

La página de la GOTA se iba a rehacer, pero el pedido cambió a presentar una
fuente switching en su lugar. Las fotos quedan por si el producto vuelve.
