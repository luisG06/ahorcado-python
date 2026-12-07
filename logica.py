"""Funciones de la partida: tildes, validar letras y mostrar la palabra."""

import random

MAX_ERRORES = 6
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
