"""Archivo principal."""

import datos
import logica
import presentacion


def jugar_partida(banco, ya_jugadas, marcador):
    """Una partida completa, desde elegir categoría hasta ganar o perder."""
    # las categorías no cambian durante el juego, por eso van en una tupla
    categorias = tuple(banco.keys())
    categoria = presentacion.elegir_categoria_consola(categorias)
    seleccion = logica.elegir_palabra(banco, categoria, ya_jugadas)
    palabra_original = seleccion["palabra"]
    palabra = logica.quitar_tildes(palabra_original)
    ya_jugadas.append(palabra_original)

    oculta = ["_"] * len(palabra)
    usadas = []
    errores = 0
    pista_usada = False
    pista_texto = None

    # sigue el turno mientras queden intentos y falten letras
    while errores < logica.MAX_ERRORES and "_" in oculta:
        presentacion.mostrar_tablero(oculta, usadas, errores, pista_texto)
        entrada = input("Ingresa una letra, palabra completa o '?' para pista: ").strip()

        # la pista cuesta 1 error y solo se puede usar una vez
        if entrada == "?":
            if pista_usada:
                print("Ya usaste la pista en esta partida.")
            elif errores + 1 >= logica.MAX_ERRORES:
                print("No puedes pedir pista con 5 errores porque perderías el último intento.")
            else:
                pista_usada = True
                errores += 1
                pista_texto = seleccion["pista"]
            continue

        # paso todo a mayúsculas y sin tildes antes de revisar
        normalizada = logica.quitar_tildes(entrada)
        if not logica.es_solo_letras(normalizada):
            print("Entrada no válida: escribe solo letras (sin números ni símbolos).")
            continue

        # si escribió más de una letra es que intentó la palabra completa
        if len(normalizada) > 1:
            if normalizada == palabra:
                oculta = list(palabra)
                break
            # palabra mal = 2 errores, sin pasar de 6
            errores = min(logica.MAX_ERRORES, errores + 2)
            print("Palabra incorrecta (+2 errores).")
            continue

        if normalizada in usadas:
            print(f"La letra '{normalizada}' ya fue usada; no suma error.")
            continue

        # guardo la letra para no contarla dos veces
        usadas.append(normalizada)
        oculta, acierto = logica.descubrir_letra(palabra, oculta, normalizada)
        if not acierto:
            errores += 1
            print(f"La letra '{normalizada}' no está en la palabra.")

    errores = min(errores, logica.MAX_ERRORES)
    presentacion.mostrar_tablero(oculta, usadas, errores)
    gano = "_" not in oculta
    if gano:
        print(f"¡Ganaste! La palabra era: {palabra_original}")
    else:
        print(f"Perdiste. La palabra correcta era: {palabra_original}")

    logica.registrar_partida(marcador, categoria, palabra_original, gano, errores)
    datos.guardar_puntajes(marcador)


def ejecutar():
    """Menú principal. Se repite hasta que elija salir."""
    banco = datos.cargar_palabras()
    marcador = datos.cargar_puntajes()
    ya_jugadas = []

    while True:
        opcion = presentacion.mostrar_menu()
        if opcion == "1":
            jugar_partida(banco, ya_jugadas, marcador)
        elif opcion == "2":
            presentacion.mostrar_reglas()
        elif opcion == "3":
            presentacion.mostrar_marcador(marcador)
        elif opcion == "4":
            print("Hasta pronto.")
            break
        else:
            print("Opción no válida. Elige 1, 2, 3 o 4.")


if __name__ == "__main__":
    ejecutar()
