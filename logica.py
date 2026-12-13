"""Funciones de la partida: tildes, validar letras y mostrar la palabra."""

import random

MAX_ERRORES = 6
MAX_HISTORIAL = 5
ALFABETO_VALIDO = "ABCDEFGHIJKLMNÑOPQRSTUVWXYZ"
EQUIVALENCIAS_TILDES = {
    "Á": "A",
    "É": "E",
    "Í": "I",
    "Ó": "O",
    "Ú": "U",
    "Ü": "U",
}


# la ñ se queda igual, no es una n con tilde
def quitar_tildes(texto):
    """Pasa a mayúsculas y quita las tildes. La ñ no se toca."""
    resultado = ""
    for caracter in texto.strip().upper():
        if caracter in EQUIVALENCIAS_TILDES:
            resultado += EQUIVALENCIAS_TILDES[caracter]
        else:
            resultado += caracter
    return resultado


def elegir_palabra(banco, categoria, ya_jugadas):
    """Saca una palabra al azar que no se haya jugado antes."""
    disponibles = []
    for item in banco[categoria]:
        if item["palabra"] not in ya_jugadas:
            disponibles.append(item)
    if not disponibles:
        disponibles = banco[categoria]
    return random.choice(disponibles)


def es_solo_letras(texto):
    """Revisa que solo haya letras del abecedario."""
    if len(texto) == 0:
        return False
    for caracter in texto:
        if caracter not in ALFABETO_VALIDO:
            return False
    return True


def descubrir_letra(palabra, oculta, letra):
    """Devuelve el tablero actualizado y si la letra estaba."""
    # recorro la palabra y muestro la letra donde coincida
    nueva_oculta = []
    acierto = False
    for indice in range(len(palabra)):
        if palabra[indice] == letra:
            nueva_oculta.append(letra)
            acierto = True
        else:
            nueva_oculta.append(oculta[indice])
    return nueva_oculta, acierto


def registrar_partida(marcador, categoria, palabra, gano, errores):
    """Suma la partida al total, a su categoría y al historial."""
    marcador["jugadas"] += 1
    if gano:
        marcador["ganadas"] += 1

    # cada categoría tiene su propio diccionario con jugadas y ganadas
    if categoria not in marcador["por_categoria"]:
        marcador["por_categoria"][categoria] = {"jugadas": 0, "ganadas": 0}
    marcador["por_categoria"][categoria]["jugadas"] += 1
    if gano:
        marcador["por_categoria"][categoria]["ganadas"] += 1

    # la partida va como tupla porque ya no cambia; solo guardo las 5 últimas
    resultado = "ganada" if gano else "perdida"
    marcador["historial"].append((palabra, categoria, resultado, errores))
    if len(marcador["historial"]) > MAX_HISTORIAL:
        marcador["historial"].pop(0)
