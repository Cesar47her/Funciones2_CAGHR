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
console.print("😎 EJERCICIO 1 😎")
# Funcion para clauclar horas totales trabajadas
def calcular_horas_totales(lunes,martes,miercoles,jueves,viernes):
    # Suma las horas de cada dia y guarda en la variable total
    total = lunes + martes + miercoles + jueves + viernes
    return total # Devuelve la suma
# Solicitamos horas trabajadas por cada dia de luneas a viernes
lunes = float(console.input('😊 Ingrese las horas trabajadas el lunes: '))
martes = float(console.input('😊 Ingrese las horas trabajadas el martes: '))
miercoles = float(console.input('😊 Ingrese las horas trabajadas el miercoles: '))
jueves = float(console.input('😊 Ingrese las horas trabajadas el jueves: '))
viernes = float(console.input('😊 Ingrese las horas trabajadas el viernes: '))

# Llamamos a la funcion con los datos ingresados
total_semana = calcular_horas_totales(lunes,martes, miercoles, jueves, viernes)

#Mostramos el total de horas al usuario
console.print(f'😘 Total de horas trabajadas en la semana: {total_semana}')

