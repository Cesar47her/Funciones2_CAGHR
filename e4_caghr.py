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
console.print("😎 EJERCICIO 4 😎")
## Función que genera un correo institucional con formato nombre.apellido@dominio
def generar_correo(nombre, apellido, dominio) :
    # Convierte todo a minúsculas y construye el correo
    correo = nombre. lower() + "." + apellido. lower() + "@" + dominio. lower()
    return correo # Devuelve el correo final

# Solicitamos datos al usuario

nombre = console.input("😊 Ingrese su nombre: ")
apellido = console.input("😊 Ingrese su apellido: ")
dominio = console.input("😊 Ingrese el dominio de la empresa (ej: empresa.com):")

# Generamos el correo usando la función
correo_final = generar_correo(nombre, apellido, dominio)

# Mostramos el correo resultante
console.print(f'😘 Su correo institucional es: {correo_final}')
