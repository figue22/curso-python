"""
El input() --> permite obetenr datos del usuario a traves de la consola (El mismo usuario los ingresa)
"""

nombre = input("Hola, ¿Cómo te llamas?\n")

print(f'Hola {nombre}, encantado de conocerte')

age = input("Cuantos años tienes?\n")
age = int(age)
print(f"Dentro de 20 años tendras {age + 20} años \n")

print("Obtener multiples valores a la vez")

country, city = input("¿En que pais y ciudad vives?\n").split() #El split lo que hace es separar la cadena de texto en donde encuentre espacios y asigna cada palabra a las variables

print(f"Hola {nombre}, tienes {age} años y vives en {country}-{city}")
