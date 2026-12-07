# Juego del ahorcado en Python

Es el juego del ahorcado de siempre, pero en la consola. Eliges una categoría (animales, frutas, países o tecnología), el programa escoge una palabra y tú la adivinas letra por letra. Las tildes no importan al adivinar, pero la Ñ sí es una letra distinta.

Lo hice para la materia de Lógica de Programación de la UIDE.

## Cómo se juega

Abre una terminal en la carpeta del proyecto y ejecuta:

    python3 main.py

Verás un menú con cuatro opciones. Escribe el número de la que quieras:

1. Iniciar partida
2. Ver reglas
3. Consultar marcador
4. Salir

Para iniciar una partida, elige la opción 1 y luego la categoría. Durante la partida puedes escribir una letra, la palabra completa o `?` si necesitas una pista. La pista cuesta un error y solo se puede pedir una vez por partida.

Tienes 6 errores como máximo. Si la letra no está en la palabra, sumas un error. Si repites una letra que ya usaste, no pasa nada. Si intentas la palabra completa y no es, sumas dos errores.

El marcador se guarda en `puntajes.json`, así que no se borra al cerrar el programa.

## Requisitos

Python 3. Lo probé con Python 3.13 y no necesita librerías adicionales.

## Archivos

- `main.py`: el menú y el turno de la partida.
- `presentacion.py`: lo que se ve en pantalla.
- `logica.py`: quitar tildes, revisar lo que escribes y aplicar las reglas.
- `datos.py`: leer las palabras y guardar el marcador.
- `palabras.json`: las palabras de cada categoría, con su pista.
- `diagramas/figura1-flujo-turno.png`: diagrama de flujo del turno de la partida.
