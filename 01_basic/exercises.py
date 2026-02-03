###
# exercises.py
# Ejercicios para practicar los conceptos aprendidos en las lecciones.
###

from os import system
if system("clear") != 0: system("cls")

print("\nEjercicio 1: Imprimir mensajes")
print("Escribe un programa que imprima tu nombre y tu ciudad en líneas separadas.")

### Completa aquí
nombre = "Juan Manuel"
ciudad = "Chinchiná"
print(f"Mi nombre es {nombre}")
print(f"Vivo en {ciudad}")

print("--------------")

print("\nEjercicio 2: Muestra los tipos de datos de las siguientes variables:")
print("Usa el comando 'type()' para determinar el tipo de datos de cada variable.")
a = 15
b = 3.14159
c = "Hola mundo"
d = True
e = None

### Completa aquí
print(f"a.Mi tipo es: {type(a)}")
print(f"b.Mi tipo es: {type(b)}")
print(f"c.Mi tipo es: {type(c)}")
print(f"d.Mi tipo es: {type(d)}")
print(f"e.Mi tipo es: {type(e)}")



print("--------------")

print("\nEjercicio 3: Casting de tipos")
print("Convierte la cadena \"12345\" a un entero y luego a un float.")
print("Convierte el float 3.99 a un entero. ¿Qué ocurre?")

### Completa aquí
print("1.'12345'")
cadena = "12345"
print(cadena)
print(type(cadena))
cadena = int(cadena)
print(cadena)
print(type(cadena))
cadena = float(cadena)
print(cadena)
print(type(cadena))

print("2.'3.99'")
flotante = 3.99
print(type(flotante))
flotante = int(flotante)
print(flotante)
print(type(flotante))
print("Lo que ocurre es que se elimina la parte decimal y queda solo la parte entera no se redondea")



print("--------------")

print("\nEjercicio 4: Variables")
print("Crea variables para tu nombre, edad y altura.")
print("Usa f-strings para imprimir una presentación.")

# "Hola! Me llamo midudev y tengo 39 años, mido 1.70 metros"

### Completa aquí

my_name = "Juan Manuel"
age = 22
altura = 1.75
print(f'Hola! Me llamo {my_name} y tengo {age} años, mido {altura} metros')
print("--------------")

print("\nEjercicio 5: Números")
print("1. Crea una variable con el número PI (sin asignar una variable)")
print("2. Redondea el número con round()")
print("3. Haz la división entera entre el número que te salió y el número 2")
print("4. El resultado debería ser 1")

resultado = int(round(3.1416) / 2)
print("Valor de PI (aproximado):", 3.1416)
print("PI redondeado:", round(3.1416))
print("División entera de PI redondeado entre 2:", resultado, "\n")



print("---------------------- MAS EJERCICIOS -------------------- \n")
"""
Mas ejercicios

"""

#Print y variables

"""
1. Muestra el mensaje en pantalla: "Hola, estoy aprendiendo python"

"""

mensaje = "Hola estoy aprendiendo python"
print(mensaje)

"""
2. Datos personales

Crea variables para: nombre, edad, ciudad

Imprime una frase como: Mi nombre es Juan, tengo 20 años y vivo en Bogotá
"""

mi_nombre = "Juan Manuel"
mi_edad = 22
mi_ciudad = "Chinchiná"

print(f'Mi nombre es {mi_nombre}, tengo {mi_edad} años y vivo en {mi_ciudad}')

"""

3. Declara dos variables con números enteros.

Imprime la suma de ambos.
"""

num1 = 30
num2 = 50

print(num1 + num2)


#Casting Basico

"""
Declara una variable con el valor "25" (texto).

Conviértela a entero.

Súmale 10 y muestra el resultado.
"""

valor = "25"

valor = int(valor) + 10

print(valor)

"""
🔥 Reto (opcional)

Conversor de edad

Pide la edad en años.

Calcula cuántos meses y días ha vivido (aprox).

Muestra el resultado.

"""

DIAS_EN_AÑO = 365
MESES_EN_AÑO = 12

edad_años = input("Por favor ingresa tu edad (en años): \n")
edad_años = int(edad_años)

dias_vividos = edad_años * DIAS_EN_AÑO
meses_vividos = edad_años * MESES_EN_AÑO

print(f'Según su edad, usted ha vivido {dias_vividos} dias y {meses_vividos} meses')



