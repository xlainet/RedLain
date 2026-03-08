# ==============================
# IMPORTACION DE LIBRERIAS
# ==============================

import json        # guardar y cargar datos en archivo JSON
import random      # generar caracteres aleatorios para efecto visual
import time        # crear pausas en animaciones o cierre del programa
from colorama import Fore, Back, Style, init  # aplicar colores en la terminal

# inicializa colorama para que los colores funcionen correctamente
init(autoreset=True)

# diccionario principal donde se almacenan todos los usuarios
usuarios = {}

# estructura esperada del diccionario:
# usuarios = {
#     "nombre_usuario": {
#         "Descripcion": "texto perfil",
#         "posts": [
#             {"texto": "contenido", "likes": 0}
#         ],
#         "seguidores": [],
#         "siguiendo": []
#     }
# }

# ==============================
# GUARDAR / CARGAR DATOS
# ==============================

def guardar_datos():
    # guarda el diccionario usuarios en el archivo JSON
    with open("usuarios.json", "w") as archivo:
        json.dump(usuarios, archivo, indent=4)


def cargar_datos():
    # permite modificar la variable global usuarios
    global usuarios

    try:
        # carga los datos desde el archivo JSON al iniciar el programa
        with open("usuarios.json", "r") as archivo:
            usuarios = json.load(archivo)

    except FileNotFoundError:
        # si el archivo no existe se inicia un diccionario vacío
        usuarios = {}

# ==============================
# ANIMACION MATRIX
# ==============================

def matrix_effect():

    # conjunto de caracteres usados para el efecto visual
    caracteres = "01アイウエオカキクケコサシスセソ"

    # genera varias líneas aleatorias
    for _ in range(20):

        linea = ""

        # construir una línea de caracteres aleatorios
        for _ in range(60):
            linea += random.choice(caracteres)

        print(Fore.RED + linea)

        # pausa corta para simular animación
        time.sleep(0.03)

# ==============================
# LOGO
# ==============================

def logo():

    # muestra el logo ASCII del programa
    print(Fore.RED + Style.BRIGHT + """

██████╗ ███████╗██████╗ ██╗      █████╗ ██╗███╗   ██╗
██╔══██╗██╔════╝██╔══██╗██║     ██╔══██╗██║████╗  ██║
██████╔╝█████╗  ██║  ██║██║     ███████║██║██╔██╗ ██║
██╔══██╗██╔══╝  ██║  ██║██║     ██╔══██║██║██║╚██╗██║
██║  ██║███████╗██████╔╝███████╗██║  ██║██║██║ ╚████║
╚═╝  ╚═╝╚══════╝╚═════╝ ╚══════╝╚═╝  ╚═╝╚═╝╚═╝  ╚═══╝

""")

    print(Fore.RED + Style.BRIGHT + ">>> Bienvenido a RedLain\n")

# ==============================
# MENU
# ==============================

def menu():

    # muestra las opciones disponibles del programa
    print(Fore.RED + """
=================================
        REDLAIN TERMINAL
=================================
1. Crear usuario
2. Crear post
3. Ver posts
4. Ver usuarios
5. Ver perfil
6. Dar like
7. Eliminar post
8. Seguir usuario
9. Salir
=================================
""")

# ==============================
# FUNCIONES PRINCIPALES
# ==============================

def crear_usuario():

    # pedir nombre del usuario
    nombre = input(Fore.RED + "Usuario: ")

    # evitar crear usuarios duplicados
    if nombre in usuarios:
        print(Fore.RED + "Usuario ya existe")
        return

    # pedir descripcion del perfil
    descripcion = input(Fore.RED + "Descripcion: ")

    # crear estructura del usuario
    usuarios[nombre] = {
        "Descripcion": descripcion,
        "posts": [],
        "seguidores": [],
        "siguiendo": []
    }

    guardar_datos()

    print(Fore.RED + "[+] Usuario creado")


def crear_post():

    # pedir usuario que publica el post
    usuario = input(Fore.RED + "Usuario: ")

    # verificar que el usuario exista
    if usuario not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

    texto = input(Fore.RED + "Texto del post: ")

    # agregar post a la lista de posts del usuario
    usuarios[usuario]["posts"].append({
        "texto": texto,
        "likes": 0
    })

    guardar_datos()

    print(Fore.RED + "[+] Post publicado")


def ver_posts():

    usuario = input(Fore.RED + "Usuario: ")

    # verificar existencia del usuario
    if usuario not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

    posts = usuarios[usuario]["posts"]

    # verificar si el usuario tiene posts
    if not posts:
        print(Fore.RED + "No tiene posts")
        return

    contador = 1

    # recorrer todos los posts del usuario
    for post in posts:

        print(Fore.RED + f"""
Post #{contador}
{post['texto']}
Likes: {post['likes']}
""")

        contador += 1


def ver_usuarios():

    # verificar si existen usuarios registrados
    if not usuarios:
        print(Fore.RED + "No hay usuarios")
        return

    print(Fore.RED + "\nUsuarios:\n")

    # mostrar todos los nombres de usuario
    for usuario in usuarios:
        print(Fore.RED + "- " + usuario)


def ver_perfil():

    usuario = input(Fore.RED + "Usuario: ")

    # verificar existencia del usuario
    if usuario not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

    # mostrar informacion basica del perfil
    print(Fore.RED + f"""

======= PERFIL =======
Usuario: {usuario}
Descripcion: {usuarios[usuario]['Descripcion']}
Seguidores: {len(usuarios[usuario]['seguidores'])}
Siguiendo: {len(usuarios[usuario]['siguiendo'])}
Posts: {len(usuarios[usuario]['posts'])}
""")


def dar_like():

    usuario = input(Fore.RED + "Usuario del post: ")

    # verificar que el usuario exista
    if usuario not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

    posts = usuarios[usuario]["posts"]

    # verificar si tiene posts
    if not posts:
        print(Fore.RED + "No tiene posts")
        return

    # mostrar posts numerados
    for i, post in enumerate(posts):

        print(Fore.RED + f"{i+1} - {post['texto']} (Likes: {post['likes']})")

    try:

        # pedir numero del post
        numero = int(input(Fore.RED + "Numero del post: ")) - 1

        # aumentar contador de likes
        posts[numero]["likes"] += 1

        guardar_datos()

        print(Fore.RED + "[+] Like agregado")

    except:
        # manejo simple de error si el numero no es valido
        print(Fore.RED + "Numero invalido")


def eliminar_post():

    usuario = input(Fore.RED + "Usuario: ")

    if usuario not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

    posts = usuarios[usuario]["posts"]

    if not posts:
        print(Fore.RED + "No tiene posts")
        return

    # mostrar posts numerados
    for i, post in enumerate(posts):

        print(Fore.RED + f"{i+1} - {post['texto']}")

    try:

        # pedir numero del post a eliminar
        numero = int(input(Fore.RED + "Eliminar post #: ")) - 1

        # eliminar post de la lista
        del posts[numero]

        guardar_datos()

        print(Fore.RED + "[+] Post eliminado")

    except:

        print(Fore.RED + "Numero invalido")


def seguir_usuario():

    seguidor = input(Fore.RED + "Tu usuario: ")
    seguido = input(Fore.RED + "Usuario a seguir: ")

    # validar existencia de usuarios
    if seguidor not in usuarios:
        print(Fore.RED + "Tu usuario no existe")
        return

    if seguido not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

    # evitar seguirse a uno mismo
    if seguido == seguidor:
        print(Fore.RED + "No puedes seguirte")
        return

    # evitar seguir al mismo usuario varias veces
    if seguido in usuarios[seguidor]["siguiendo"]:
        print(Fore.RED + "Ya lo sigues")
        return

    # agregar relacion seguidor / seguido
    usuarios[seguidor]["siguiendo"].append(seguido)
    usuarios[seguido]["seguidores"].append(seguidor)

    guardar_datos()

    print(Fore.RED + f"[+] Ahora sigues a {seguido}")


# ==============================
# INICIO DEL PROGRAMA
# ==============================

# cargar datos guardados al iniciar
cargar_datos()

# mostrar animacion inicial
matrix_effect()

# mostrar logo
logo()

# bucle principal del programa
while True:

    menu()

    try:
        opcion = int(input(Fore.RED + ">>> "))

    except:
        # evita errores si el usuario escribe texto
        print("Numero invalido")
        continue

    if opcion == 1:
        crear_usuario()

    elif opcion == 2:
        crear_post()

    elif opcion == 3:
        ver_posts()

    elif opcion == 4:
        ver_usuarios()

    elif opcion == 5:
        ver_perfil()

    elif opcion == 6:
        dar_like()

    elif opcion == 7:
        eliminar_post()

    elif opcion == 8:
        seguir_usuario()

    elif opcion == 9:

        # guardar datos antes de cerrar
        guardar_datos()

        print(Fore.RED + "\nCerrando RedLain...\n")

        time.sleep(1)

        break

    else:
        print(Fore.RED + "Opcion invalida")