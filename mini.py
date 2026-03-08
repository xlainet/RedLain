import json
import random
import time
from colorama import Fore, Back, Style, init

init(autoreset=True)

usuarios = {}

# ==============================
# GUARDAR / CARGAR DATOS
# ==============================

def guardar_datos():
    with open("usuarios.json", "w") as archivo:
        json.dump(usuarios, archivo, indent=4)

def cargar_datos():
    global usuarios
    try:
        with open("usuarios.json", "r") as archivo:
            usuarios = json.load(archivo)
    except FileNotFoundError:
        usuarios = {}

# ==============================
# ANIMACION MATRIX
# ==============================

def matrix_effect():

    caracteres = "01アイウエオカキクケコサシスセソ"

    for _ in range(20):
        linea = ""
        for _ in range(60):
            linea += random.choice(caracteres)

        print(Fore.RED + linea)
        time.sleep(0.03)

# ==============================
# LOGO
# ==============================

def logo():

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
# FUNCIONES
# ==============================

def crear_usuario():

    nombre = input(Fore.RED + "Usuario: ")

    if nombre in usuarios:
        print(Fore.RED + "Usuario ya existe")
        return

    descripcion = input(Fore.RED + "Descripcion: ")

    usuarios[nombre] = {
        "Descripcion": descripcion,
        "posts": [],
        "seguidores": [],
        "siguiendo": []
    }

    guardar_datos()
    print(Fore.RED + "[+] Usuario creado")


def crear_post():

    usuario = input(Fore.RED + "Usuario: ")

    if usuario not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

    texto = input(Fore.RED + "Texto del post: ")

    usuarios[usuario]["posts"].append({
        "texto": texto,
        "likes": 0
    })

    guardar_datos()

    print(Fore.RED + "[+] Post publicado")


def ver_posts():

    usuario = input(Fore.RED + "Usuario: ")

    if usuario not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

    posts = usuarios[usuario]["posts"]

    if not posts:
        print(Fore.RED + "No tiene posts")
        return

    contador = 1

    for post in posts:

        print(Fore.RED + f"""
Post #{contador}
{post['texto']}
Likes: {post['likes']}
""")

        contador += 1


def ver_usuarios():

    if not usuarios:
        print(Fore.RED + "No hay usuarios")
        return

    print(Fore.RED + "\nUsuarios:\n")

    for usuario in usuarios:
        print(Fore.RED + "- " + usuario)


def ver_perfil():

    usuario = input(Fore.RED + "Usuario: ")

    if usuario not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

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

    if usuario not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

    posts = usuarios[usuario]["posts"]

    if not posts:
        print(Fore.RED + "No tiene posts")
        return

    for i, post in enumerate(posts):

        print(Fore.RED + f"{i+1} - {post['texto']} (Likes: {post['likes']})")

    try:

        numero = int(input(Fore.RED + "Numero del post: ")) - 1

        posts[numero]["likes"] += 1

        guardar_datos()

        print(Fore.RED + "[+] Like agregado")

    except:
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

    for i, post in enumerate(posts):

        print(Fore.RED + f"{i+1} - {post['texto']}")

    try:

        numero = int(input(Fore.RED + "Eliminar post #: ")) - 1

        del posts[numero]

        guardar_datos()

        print(Fore.RED + "[+] Post eliminado")

    except:

        print(Fore.RED + "Numero invalido")


def seguir_usuario():

    seguidor = input(Fore.RED + "Tu usuario: ")
    seguido = input(Fore.RED + "Usuario a seguir: ")

    if seguidor not in usuarios:
        print(Fore.RED + "Tu usuario no existe")
        return

    if seguido not in usuarios:
        print(Fore.RED + "Usuario no existe")
        return

    if seguido == seguidor:
        print(Fore.RED + "No puedes seguirte")
        return

    if seguido in usuarios[seguidor]["siguiendo"]:
        print(Fore.RED + "Ya lo sigues")
        return

    usuarios[seguidor]["siguiendo"].append(seguido)
    usuarios[seguido]["seguidores"].append(seguidor)

    guardar_datos()

    print(Fore.RED + f"[+] Ahora sigues a {seguido}")


# ==============================
# INICIO DEL PROGRAMA
# ==============================

cargar_datos()

matrix_effect()
logo()

while True:

    menu()

    try:
        opcion = int(input(Fore.RED + ">>> "))

    except:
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

        guardar_datos()

        print(Fore.RED + "\nCerrando RedLain...\n")
        time.sleep(1)

        break

    else:
        print(Fore.RED + "Opcion invalida")