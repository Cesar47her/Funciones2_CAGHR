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
console.print("😎 EJERCICIO 8 😎")
# Lista que almacenara los productos del inventario
inventario = []

# Mensaje de bienvenida
print("😍 Bienvenido al Sistema de Gestión de Ferreteria\n")

# Bucle principal del sistema
while True:
    # Mostrar el menu de opciones
    print("👌 Seleccione una opción:")
    print("1. 😘 Agregar producto")
    print("2. ✖️ Eliminar producto")
    print("3. 😎 Mostrar inventario")
    print("4. 😒 Salir")

    # Capturar opción del usuario
    opcion = input("😂 Ingrese el numero de la opcion deseada: ")

    # Opcion 1: Agregar producto
    if opcion == "1":
        producto = input("🦆 Ingrese el nombre del producto a agregar: "). strip()
        inventario. append(producto)
        print(f"😘 Producto {producto} agregado al inventario. \n")
    # Opción 2: Eliminar producto
    elif opcion == "2":
        producto = input(" 😊 Ingrese el nombre del producto a eliminer: ").strip()
        if producto in inventario:
            inventario.remove (producto)
            print(f"✖️ Producto {producto} no se encuentra en el inventario. \n")
        else:
            print(f"🤣 El producto {producto} no se encuentra en el inventario. \n")

    # Opcion 3: Mostrar inventario actuat
    elif opcion == "3":
        if len(inventario) == 0:
            print("👻 El inventario esta vacio. \n")
        else:
            print("\n😊 Inventario actual:")
            for i, producto in enumerate(inventario, start=1):
                print(f"{i}. {producto}")
            print()

    # Opción 4: Salir del sistema
    elif opcion == "4":
        print("😘 Gracias por vsar el sistema de ferreteria. ¡Hasta pronto!")
        break
    # Opcion invalida
    else:
        print("✖️ Opcion invalida. Ingrese un numero del 1 al 4.\n")

