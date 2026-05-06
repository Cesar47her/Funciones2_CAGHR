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
console.print("😎 EJERCICIO 7 😎")
# Lista que almacena los libros del catalogo
catalogo = []

# Muestra un mensaje de bienvenida
print("= ❤️ Bienvenido al Sistema de Gestion de Biblioteca\n")

# Bucle principal del sistema
while True:
    # Muestra el menú de opciones
    print("🤣 Seleccione una opción:")
    print("1. 😘 Agregar un libro")
    print("2. ✖️ Eliminar un libro")
    print("3. 😊 Mostrar catálogo de libros")
    print("4. 😒 Salir")

    # Solicita la opción del usuario
    opcion = input("😎 Ingrese el número de la opción deseada: ")

    # Opcion 1: Agregar Libro
    if opcion == "1":
        libro = input("😘 Ingrese el nombre del libro a agregar: ").strip()
        catalogo.append(libro)
        print(f"😂 Libro '{libro}' agregado al catalogo. \n")

    # Opcidn 2: Eliminar Libro
    elif opcion == "2":
        Libro = input("😊 Ingrese el nombre del Libro a eliminar: ").strip()
        if libro in catalogo:
            catalogo.remove(libro)
            print(f"😊 Libro '{libro}' eliminado del catalogo. \n")
        else:
            print(f"😎 A El libro '{Libro}' no se encuentra en el catalogo. \n")

    # Opción 3: Mostrar catdlogo
    elif opcion == "3":
        if len(catalogo) == 0:
            print("👻 El catalogo esta vacio. No hay libros registrados. \n")
        else:
            print("\n👌 Catologo de Libros:")
            for i, Libro in enumerate(catalogo, start=1):
                print(f"{i}. {libro}")
                print() # Salto de linea adicional

    # Opcion 4: Salir
    elif opcion == "4":
        print("😘 Gracias por usar el sistema de biblioteca. ¡Hasta pronto!")
        break

    # Opción invalida
    else:
        print("✖️ Opcion imvalida.Ingrese un numero del 1 al 4. \n")

