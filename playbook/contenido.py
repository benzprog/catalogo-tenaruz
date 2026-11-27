# -*- coding: utf-8 -*-
"""El texto del playbook, separado del armado.

Para cambiar una regla se cambia acá y se corre `python3 playbook.py`.
"""

# Contacto vigente. Sale del pie de la lista mayorista de octubre; el
# 11 4176-4205 quedó fuera de uso y no va en ninguna pieza.
WPP = "11-6288-3659"
MAIL = "panailuminacion@gmail.com"
HORARIO = "Lunes a viernes de 10 a 17 hs"

PORTADA = {
    "titulo": "Playbook<br>de marca",
    "bajada": "Tres cosas: con qué letra escribimos, qué colores usamos y cómo "
              "hablamos. No es una propuesta para aprobar, es con lo que se trabaja "
              "todos los días.",
    "pie_izq": "PANA ILUMINACIÓN · INSTAGRAM Y PIEZAS COMERCIALES",
    "pie_der": "EDICIÓN 2026",
}

TIPOGRAFIA = {
    "n": "01", "titulo": "La tipografía", "bajada":
        "Una sola letra para todo: <b>Archivo</b>, de palo seco, sin remates. "
        "No hay otra. Ni una para los títulos y otra para el texto.",
    "reglas": [
        "Tres grosores y nada más: fina (400), media (500) y gruesa (600).",
        "Si te hace falta un cuarto grosor, el problema es el texto: sobra.",
        "Los datos técnicos van siempre en mayúscula y bien separados entre letras. "
        "Eso es lo que hace que Pana se vea de iluminación y no de decoración.",
    ],
    "escala": [
        ("Titular", "600", "apretado", "Luz que ordena el espacio",
         "Una sola idea por pieza. Seis palabras ya es bastante."),
        ("Subtítulo", "400", "normal", "Spots embutidos para living y pasillos.",
         "Lo que aclara el titular, para que el titular no tenga que explicar."),
        ("Cuerpo", "400", "normal", "Envíos a todo el país. Cotizaciones a medida.",
         "Dos a cuatro renglones. Si es un párrafo, es demasiado."),
        ("Dato técnico", "500", "separado", "15W · 6500K · IP20",
         "Watts, kelvin, IP, medidas y código. Siempre así."),
    ],
    "nunca": [
        "Nada en cursiva ni subrayado. Si querés resaltar algo, ponelo en grueso.",
        "No se achica ni se estira la letra para que entre: se acorta el texto.",
        "Nada más chico que 24 px en una placa de 1080. Si no se lee en el celular, no sirve.",
        "El texto largo va pegado a la izquierda. No se centra.",
    ],
}

COLOR = {
    "n": "02", "titulo": "Los colores", "bajada":
        "Son tres y no hay más. Nada de dorado, nada de cobre y nada de degradé.",
    "paleta": [
        ("Carbón", "#131313", "El negro de la marca",
         "Fondos, letras sobre claro y las cajas de datos."),
        ("Blanco cálido", "#F4F3F1", "El fondo",
         "Atrás del producto y en las piezas con mucho texto."),
        ("Amarillo Pana", "#FFCE1F", "El acento",
         "Es una señal, no un relleno. Marca dónde mirar."),
    ],
    "reglas": [
        "El amarillo no puede tapar más del 10% de la pieza cuando es de producto, "
        "de ambiente o para enseñar algo.",
        "La única excepción son las piezas de venta —promo, cotización, envíos—: "
        "esas sí pueden ir todas amarillas. Justamente por eso el amarillo termina "
        "queriendo decir «acá se compra».",
        "El negro de la marca no es el negro puro: es #131313, un poco más suave.",
        "Las esquinas van en punta. Lo único redondo son las tapitas de destacadas.",
    ],
    # (fondo, letra, etiqueta, se puede). La etiqueta dice «letra sobre fondo».
    "combina": [
        ("#F4F3F1", "#131313", "Carbón sobre blanco cálido", True),
        ("#131313", "#F4F3F1", "Blanco cálido sobre carbón", True),
        ("#FFCE1F", "#131313", "Carbón sobre amarillo", True),
        ("#131313", "#FFCE1F", "Amarillo sobre carbón", True),
        ("#F4F3F1", "#FFCE1F", "Amarillo sobre blanco", False),
        ("#FFCE1F", "#F4F3F1", "Blanco sobre amarillo", False),
    ],
    "nota_combina": "Amarillo y blanco juntos no se leen. Fijate en las dos últimas: "
                    "están ahí para que se vea por qué no van.",
}

TONO = {
    "n": "03", "titulo": "Cómo hablamos", "bajada":
        "Menos acartonado, más suelto. Como si lo estuvieras atendiendo en el "
        "mostrador, no mandándole una carta.",
    "reglas": [
        "Se habla de vos: «escribinos», «cotizá», «pasanos las medidas».",
        "Frases cortas. Si una frase necesita una coma para tomar aire, "
        "casi siempre son dos frases.",
        "Un dato concreto convence más que tres adjetivos. «7W y 3000K» dice más "
        "que «potente y cálido».",
    ],
    "antes_despues": [
        ("Ponemos a su disposición nuestra amplia gama de spots embutidos.",
         "Spots embutidos de 3W a 15W. Decinos el ambiente y te decimos cuál va."),
        ("No dude en contactarnos para solicitar una cotización.",
         "Mandanos las medidas por WhatsApp y te cotizamos."),
        ("Contamos con amplio stock permanente.",
         "Está en el local."),
        ("Productos de excelencia y calidad superior.",
         "7W, 3000K, 38 grados de apertura."),
    ],
    "prohibidas": [
        "solución integral", "amplia variedad", "excelencia", "calidad superior",
        "líderes en el mercado", "no dude en contactarse", "a su disposición",
        "amplia gama", "productos de primer nivel", "atención personalizada",
    ],
}

DURAS = {
    "n": "04", "titulo": "Las tres que no se tocan", "bajada":
        "Estas se revisan en cada pieza, siempre, antes de publicar.",
    "bloques": [
        ("Las fotos, en 4K", "Siempre",
         "La foto original del producto tiene que tener <b>3840 px o más</b> del lado "
         "más largo. Esa es la foto madre y de ahí salen todas las demás.",
         ["Agrandar una foto chica no la hace 4K. Si la original tiene 600 px, sigue "
          "teniendo 600 px de información y se nota en los bordes del metal.",
          "Si no hay una foto grande, se le pide al proveedor o se saca de nuevo. "
          "No se agranda y se publica igual.",
          "Ninguna foto se estira. Si no entra en el formato, se recorta.",
          "Si la foto trae la marca de agua de otro, se recorta o se descarta."]),
        ("Que deje algo", "En cada pieza",
         "Cada posteo tiene que dejarle algo al que lo ve, aunque no compre: un dato "
         "que no sabía, una cuenta que ahora puede hacer solo, o un error que se evita.",
         ["Si todo lo que dice la pieza es «tenemos esto», todavía no está terminada.",
          "El dato no reemplaza la venta: la prepara."]),
        ("Todo va a WhatsApp", "Siempre el cierre",
         "Cualquier pieza que venda algo termina en WhatsApp. No en la web, no en el "
         "mensaje privado y no en el mail.",
         ["El botón dice qué pasa cuando lo tocás: «Cotizá por WhatsApp», "
          "«Consultá stock», «Pedí la lista». Nunca «Más info».",
          "En historias va el stickercito de enlace, no el número escrito para que "
          "lo copien a mano.",
          "Nunca le pidas el mail primero para después mandarlo a WhatsApp."]),
    ],
    "exports": [
        ("La foto madre, la que se guarda", "3840 px del lado más largo"),
        ("Para el feed, parada", "1080 × 1350 px"),
        ("Para historias y reels", "1080 × 1920 px"),
    ],
}

CHECKLIST = [
    "La foto sale de una original de 3840 px o más, y no quedó estirada.",
    "Una sola letra y como mucho tres grosores.",
    "Los datos técnicos están en mayúscula y bien separados.",
    "El amarillo no pasa del 10%, salvo que sea una pieza de venta.",
    "Está escrito de vos y no tiene palabras de folleto.",
    "Termina en WhatsApp, con un botón que dice qué pasa después.",
]
