"""Lee las palabras y guarda el marcador en json."""

import json
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
RUTA_PALABRAS = os.path.join(BASE_DIR, "palabras.json")
RUTA_PUNTAJES = os.path.join(BASE_DIR, "puntajes.json")


def cargar_palabras(ruta=RUTA_PALABRAS):
    """Lee el json con las categorías y las palabras."""
    with open(ruta, "r", encoding="utf-8") as archivo:
        return json.load(archivo)


def marcador_vacio():
    """Marcador nuevo: totales, un diccionario por categoría y el historial."""
    return {"jugadas": 0, "ganadas": 0, "por_categoria": {}, "historial": []}


def cargar_puntajes(ruta=RUTA_PUNTAJES):
    """Devuelve el marcador. Si no hay archivo, empieza en cero."""
    marcador = marcador_vacio()
    if not os.path.exists(ruta):
        return marcador
    with open(ruta, "r", encoding="utf-8") as archivo:
        guardado = json.load(archivo)
    # el puntajes.json de la versión anterior solo tenía jugadas y ganadas
    marcador.update(guardado)
    # json no tiene tuplas, por eso las vuelvo a armar al leer
    marcador["historial"] = [tuple(partida) for partida in marcador["historial"]]
    return marcador


def guardar_puntajes(marcador, ruta=RUTA_PUNTAJES):
    """Guarda el marcador para que no se pierda al cerrar."""
    with open(ruta, "w", encoding="utf-8") as archivo:
        json.dump(marcador, archivo, ensure_ascii=False, indent=2)
