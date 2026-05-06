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
console.print("😎 EJERCICIO 3 😎")
# Función que calcula el pago total multiplicando horas x tarifa
def calcular_pago(horas, tarifa):
    total = horas * tarifa # Realiza el calculo
    return total # Devuelve el pago calculado

# Solicitamos cantidad de horas trabajadas
horas = float(input("😊 Ingrese cantidad de horas trabajadas: "))

# Solicitamos tarifa por hora
tarifa = float(input("😊 Ingrese tarifa por hora: "))

# Llamamos a la función para obtener el pago total
pago = calcular_pago(horas, tarifa)

# Mostramos el pago total al usuario
print("😘 El pago total es: Q", pago)


