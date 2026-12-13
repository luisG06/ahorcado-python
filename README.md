# Juego del ahorcado en Python

Es el juego del ahorcado de siempre, pero en la consola. Eliges una categoría (animales, frutas, países o tecnología), el programa escoge una palabra y tú la adivinas letra por letra. Las tildes no importan al adivinar, pero la Ñ sí es una letra distinta.

Lo hice para la materia de Lógica de Programación de la UIDE. Empezó en el Aprendizaje Autónomo 2 y lo terminé como proyecto integrador.

## Datos del proyecto

- **Nombre del proyecto:** Juego del ahorcado en Python
- **Proyecto integrador:** El impacto de las nuevas tecnologías en la sociedad: desarrollo y proyección de soluciones informáticas
- **Integrantes:** Luis Angel Guachamin Morocho
- **Carrera:** Ingeniería en Software, modalidad en línea (1-CIB-1B)
- **Fecha:** 13 de diciembre de 2026

## Objetivo del sistema

Tener un juego corto para repasar vocabulario en español que corra en cualquier computadora con Python, sin internet y sin instalar nada más. Las palabras y sus pistas están en un archivo aparte, así que se pueden cambiar por las de otro tema sin tocar el código.

## Funcionalidades

- Menú con cuatro opciones: iniciar partida, ver reglas, consultar marcador y salir.
- Cuatro categorías con cuatro palabras cada una, leídas desde `palabras.json`. En la misma sesión no se repite una palabra mientras queden otras sin jugar.
- Acepta letras con o sin tilde (Á cuenta como A) y la Ñ se toma como letra aparte.
- Una letra repetida, un número, un símbolo o un Enter vacío no suman error; solo sale un aviso.
- Pista una vez por partida. Cuesta un error y no se puede pedir cuando ya tienes 5.
- Puedes escribir la palabra completa. Si no es, sumas 2 errores (sin pasar de 6).
- Dibujo del ahorcado de 0 a 6 errores.
- Marcador en `puntajes.json`: total de partidas, jugadas y ganadas por categoría y las últimas 5 partidas.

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

En la opción 3 ves el total de partidas, cómo vas en cada categoría y tus últimas 5 partidas. Todo se guarda en `puntajes.json`, así que no se borra al cerrar el programa. Si tienes un `puntajes.json` de la versión anterior (solo con jugadas y ganadas), el programa lo sigue leyendo.

## Requisitos

Python 3. Lo probé con Python 3.13 y no necesita librerías adicionales.

## Archivos

- `main.py`: el menú y el turno de la partida.
- `presentacion.py`: lo que se ve en pantalla.
- `logica.py`: quitar tildes, revisar lo que escribes, aplicar las reglas y sumar la partida al marcador.
- `datos.py`: leer las palabras y guardar el marcador.
- `palabras.json`: las palabras de cada categoría, con su pista.
- `diagramas/`: los diagramas del proyecto.

## Estructuras de datos que usa

- Listas: la palabra oculta (`["_", "A", "_"]`), las letras usadas y las palabras ya jugadas.
- Tupla: las categorías, porque no cambian mientras juegas, y cada partida del historial (palabra, categoría, resultado, errores).
- Diccionarios: el banco de palabras por categoría, el marcador, el marcador de cada categoría y los nombres con tilde para mostrar las categorías.

## Diagramas

- `diagramas/figura1-flujo-turno.png`: diagrama de flujo del turno de la partida.
- `diagramas/figura2-casos-de-uso.png`: casos de uso, es decir, todo lo que puede hacer el jugador.
- `diagramas/figura3-arquitectura.png`: arquitectura en tres capas y qué archivo va en cada una.

![Diagrama de flujo del turno](diagramas/figura1-flujo-turno.png)

![Diagrama de casos de uso](diagramas/figura2-casos-de-uso.png)

![Arquitectura en capas](diagramas/figura3-arquitectura.png)
