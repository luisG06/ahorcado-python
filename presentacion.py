"""Lo que se ve en pantalla: menú, tablero y dibujo."""

DIBUJOS = [
    "  +---+\n  |   |\n      |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n      |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n  |   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|   |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n      |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n /    |\n      |\n=========",
    "  +---+\n  |   |\n  O   |\n /|\\  |\n / \\  |\n      |\n=========",
]


def mostrar_menu():
    """Muestra el menú y devuelve lo que escribió el jugador."""
    print("\n=== JUEGO DEL AHORCADO ===")
    print("1. Iniciar partida")
    print("2. Ver reglas")
    print("3. Consultar marcador")
    print("4. Salir")
    return input("Elige una opción (1-4): ").strip()


def elegir_categoria_consola(categorias):
    """Muestra las categorías y devuelve la que se eligió."""
    print("\nCategorías disponibles:")
    for indice, nombre in enumerate(categorias, start=1):
        print(f"  {indice}. {nombre.capitalize()}")
    while True:
        opcion = input("Número de categoría: ").strip()
        if opcion.isdigit():
            pos = int(opcion)
            if 1 <= pos <= len(categorias):
                return categorias[pos - 1]
        print("Opción no válida. Ingresa un número de la lista.")


def mostrar_tablero(oculta, usadas, errores, pista_visible=None):
    """Muestra el dibujo, la palabra, las letras usadas y los errores."""
    print("\n" + DIBUJOS[errores])
    print("Palabra:  ", " ".join(oculta))
    print("Usadas:   ", ", ".join(usadas) if usadas else "(ninguna)")
    print(f"Errores:   {errores} de 6")
    if pista_visible:
        print("Pista:    ", pista_visible)


def mostrar_reglas():
    """Muestra las reglas del juego."""
    print("\n--- Reglas del juego ---")
    print("- Adivina la palabra letra por letra (se aceptan tildes y Ñ).")
    print("- Tienes un máximo de 6 errores; las letras repetidas o símbolos no restan.")
    print("- Puedes escribir '?' una sola vez para pedir una pista (cuesta 1 error).")
    print("- Puedes arriesgar la palabra completa: si fallas, suma 2 errores.")


def mostrar_marcador(marcador):
    """Muestra cuántas partidas jugó y cuántas ganó."""
    print(
        f"\nMarcador guardado -> Jugadas: {marcador['jugadas']} | "
        f"Ganadas: {marcador['ganadas']}"
    )
