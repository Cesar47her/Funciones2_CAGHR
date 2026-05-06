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
console.print("😎 EJERCICIO 2 😎")
# Función para concatenar tres proyectos en una sola cadena
def concatenar_proyectos(p1, p2, p3):
    resultado = p1 + " | " + p2 + " | " + p3 # Separa con |
    return resultado # Devuelve la cadena combinada

# Solicitamos los nombres de tres proyectos
proyecto1 = input ("😎 Nombre del proyecto 1: ")
proyecto2 = input("😎 Nombre del proyecto 2: ")
proyecto3 = input("😎 Nombre del proyecto 3: ")

# Llamamos a la función para combinar los nombres
lista = concatenar_proyectos(proyecto1, proyecto2, proyecto3)

# Mostramos la lista de proyectos en una sola línea
console.print(f'😘 Proyectos activos: {lista}')

