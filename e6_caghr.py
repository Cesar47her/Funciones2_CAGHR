# CAGHR
# Funciones en Python
import pyfiglet
from colorama import init, Fore, Back, Style
from rich.console import Console

console = Console()

titulo = pyfiglet.figlet_format("Cesar Hernandez")
init()
print(Fore.RED + titulo + Style.RESET_ALL)
print(Fore.GREEN)
console.print("😎 EJERCICIO 6 😎")
# Lista vacia que representa el menú del restavrante
menu = []

# Mostrar mensaje de bienvenida
print(" 😍 Bienvenido al sistema de Menu de Restaurante ")

# Iniciamos un bucle infinito que solo se romperá cuando el usuario elija salir
while True:
    # Mostramos las opciones del menú principal
    print("\n😎 Seleccione una opcion:")
    print("1. 😍 Agregar un plato")
    print("2. ✖️ Eliminar un plato")
    print("3. 👌 Mostrar el menú actual")
    print("4. 😒 Salir")

    # Solicitamos al usuario que ingrese su opción
    opcion = input("😊 Ingrese el número de la opción deseada: ")

    # Opción 1: Agregar un plato
    if opcion == "1":
        nuevo_plato = input("😊 Ingrese el nombre del plato a agregar: "). strip()
        menu. append (nuevo_plato)
        print(f'😊 Plato { nuevo_plato} agregado correctamente al menu.')
        # Opción 2: Eliminar un plato
    elif opcion == "2":
        eliminar_plato = input("😊 Ingrese el nombre del plato a eliminar: ") .strip()
        if eliminar_plato in menu:
            menu.remove(eliminar_plato)
            print(f"🦆 Plato '{eliminar_plato}' eliminado del menu.")
        else:
            print(f"😒 El plato '{eliminar_plato}' no se encuentra en el menu.")

    # Opción 3: Mostrar el menú actual
    elif opcion == "3":
        if len(menu) == 0:
            print("👻 El menú está vacio. No hay platos registrados.")
        else:
            print("\n 😎 Menú del Restaurante:")
            for idx, plato in enumerate(menu, start=1):
                print(f"{idx}. {plato}")
    # Opción 4: Salir del programa
    elif opcion == "4":
        print('😘 Gracias por usar el sistema. ¡Hasta pronto!')
        break # Rompemos el bucle while para salir del programa
    # Si el usuario escribe una opcion invalida
    else:
        print("✖️ Opción inválida. Por favor ingrese un número del 1 al 4.")