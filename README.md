# RedLain

RedLain es una red social simple para terminal desarrollada en Python.
El proyecto fue creado con el objetivo de experimentar con estructuras de datos, funciones, interacción por consola y persistencia de datos utilizando archivos JSON.

## Descripción

El programa simula una red social básica ejecutada completamente desde la terminal. Permite crear usuarios, publicar posts, dar likes, seguir usuarios, eliminar posts y visualizar perfiles.

Los datos se almacenan en un archivo JSON para mantener la información entre ejecuciones del programa.

Este proyecto fue desarrollado como práctica para mejorar la comprensión de:

* estructuras de datos (listas y diccionarios)
* organización del código mediante funciones
* interacción con el usuario mediante input
* almacenamiento y lectura de datos

## Funcionalidades

* Crear usuario con descripción de perfil
* Publicar posts
* Ver perfil de usuario
* Mostrar posts de un usuario
* Dar likes a posts
* Eliminar posts
* Seguir usuarios
* Guardar y cargar datos desde JSON

## Tecnologías utilizadas

* Python 3
* JSON para persistencia de datos
* Terminal / CLI

## Librerías utilizadas

Librerías estándar de Python:

* json → guardar y cargar datos
* time → pausas en el programa
* random → variaciones o efectos simples
* os → limpiar la terminal

Librería externa:

* colorama → aplicar colores en la terminal

Instalar dependencia:

pip install colorama

## Estructura del proyecto

RedLain/
│
├── redlain.py
├── usuarios.json
└── README.md

## Uso

1. Clonar el repositorio.
2. Crear el archivo `usuarios.json` en la misma carpeta del programa.
3. Ejecutar el programa:

python redlain.py

El programa funciona mediante un menú interactivo en la terminal.

## Propósito del proyecto

Este proyecto fue creado con fines de práctica y experimentación para comprender mejor el desarrollo de programas de consola en Python, el manejo de estructuras de datos y la persistencia básica de información utilizando archivos JSON.
