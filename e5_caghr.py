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
console.print("😎 EJERCICIO 5 😎")
# Función para mostrar una lista de tareas asignadas
def mostrar_tareas(t1, t2, t3, t4):
    # Une cada tarea en formato de lista
    resumen = "Tareas asignadas: \n- " + t1 + "\n- " + t2 + "\n- " + t3 + "\n- " + t4
    return resumen # Devuelve el resumen completo

# Solicitamos al usuario cuatro tareas
tarea1 = console.input("😊Ingrese tarea 1: ")
tarea2 = console.input("😊Ingrese tarea 2:")
tarea3 = console.input("😊Ingrese tarea 3: ")
tarea4 = console.input("😊Ingrese tarea 4: ")

# Obtenemos el resumen usando la funcion
resultado = mostrar_tareas(tarea1, tarea2, tarea3, tarea4)

# Mostramos las tareas
console.input(f'😘 Resumen de tareas: \n{resultado}')
