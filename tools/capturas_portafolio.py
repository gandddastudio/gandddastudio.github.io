# -*- coding: utf-8 -*-
"""Prepara las capturas de los proyectos de la portada (img/proyectos/*.webp).

Corre:  python tools/capturas_portafolio.py
Toma pantallas limpias de cada app, recorta la barra de estado vacía y las deja a 540 px de ancho.
"""
from pathlib import Path

from PIL import Image

RAIZ = Path(__file__).resolve().parent.parent
BASE = RAIZ.parent
PLAY = BASE / "ganddda_redes" / "play"
SALIDA = RAIZ / "img" / "proyectos"

# nombre: (archivo, recorte (izq, arriba, der, abajo) o None)
CAPTURAS = {
    "me-graban-red-es": (PLAY / "me_graban/crudas/red_es.png", None),
    "me-graban-cuarto-es": (PLAY / "me_graban/crudas/cuarto_es.png", None),
    "me-graban-red-en": (PLAY / "me_graban/crudas/red_en.png", None),
    "me-graban-cuarto-en": (PLAY / "me_graban/crudas/cuarto_en.png", None),
    "arrancones-inicio": (BASE / "arrancones/tool/out/negocios/c_inicio.png", (0, 130, 824, 1760)),
    "arrancones-taller": (BASE / "arrancones/tool/out/negocios/c_taller.png", (0, 130, 824, 1760)),
    "silla-pregunta": (PLAY / "silla/crudas/pregunta.png", None),
    "silla-resultado": (PLAY / "silla/crudas/resultado.png", None),
    # Estas vienen de la ficha de Play: se recorta la pantalla dentro del teléfono.
    "diableros-carrera": (PLAY / "diableros/es_0.21/captura_1_carrera.png", (200, 390, 880, 1835)),
    "diableros-camion": (PLAY / "diableros/es_0.21/captura_4_camion.png", (200, 390, 880, 1835)),
}

if __name__ == "__main__":
    SALIDA.mkdir(parents=True, exist_ok=True)
    for nombre, (origen, caja) in CAPTURAS.items():
        im = Image.open(origen).convert("RGB")
        if caja:
            im = im.crop(caja)
        # Todas con la misma proporción (9:19), conservando la parte de arriba.
        alto = round(im.width * 19 / 9)
        im = im.crop((0, 0, im.width, min(alto, im.height)))
        im = im.resize((540, round(im.height * 540 / im.width)), Image.LANCZOS)
        im.save(SALIDA / f"{nombre}.webp", quality=84, method=6)
        print(nombre, im.size)
