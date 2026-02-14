###
# EJERCICIOS
###

# Ejercicio 1: Determinar el mayor de dos números
# Pide al usuario que introduzca dos números y muestra un mensaje
# indicando cuál es mayor o si son iguales

# Ejercicio 2: Calculadora simple
# Pide al usuario dos números y una operación (+, -, *, /)
# Realiza la operación y muestra el resultado (maneja la división entre zero)

# Ejercicio 3: Año bisiesto
# Pide al usuario que introduzca un año y determina si es bisiesto.
# Un año es bisiesto si es divisible por 4, excepto si es divisible por 100 pero no por 400.

# Ejercicio 4: Categorizar edades
# Pide al usuario que introduzca una edad y la clasifique en:
# - Bebé (0-2 años)
# - Niño (3-12 años)
# - Adolescente (13-17 años)
# - Adulto (18-64 años)
# - Adulto mayor (65 años o más)

import os   #->OS:Modulo del sistema operativo, al importarlo podemos acceder al sistema y ejecutar cualquier comando
os.system("clear") #Le pasamos el comando clear y la terminal se va a limpiar siempre antes de ejecutar

# Ejercicio 1: Determinar el mayor de dos números
# Pide al usuario que introduzca dos números y muestra un mensaje
# indicando cuál es mayor o si son iguales
# print("Comparador de numeros\n")

# num1 = int(input("Por favor ingrese el primer numero\n"))
# num2 = int(input("Por favor ingrese el segundo numero\n"))


# if num1 > num2:
#     print(f"El numero {num1} es mayor que el numero {num2}")

# elif num1 < num2:
#     print(f"El numero {num1} es menor que el numero {num2}")

# else:
#     print(f"El numero {num1} es igual que el numero {num2}")

# print("----------------------------------------------------")


# # Ejercicio 2: Calculadora simple
# # Pide al usuario dos números y una operación (+, -, *, /)
# # Realiza la operación y muestra el resultado (maneja la división entre zero)
# print("Calculadora Simple\n")
# num1 = int(input("Por favor ingrese el primer numero\n"))
# num2 = int(input("Por favor ingrese el segundo numero\n"))
# operacion = input("Por favor ingrese la operación que desea realizar (+,-,*,/)\n")

# if operacion == "+":
#     suma = num1 + num2
#     print(f"El resultado de la suma es: {suma}")
# elif operacion == "-":
#     resta = num1 - num2
#     print(f"El resultado de la resta es: {resta}")
# elif operacion == "*":
#     mult = num1 * num2
#     print(f"El resultado de la multiplicacion es: {mult}")
# elif operacion == "/":
#     if num2 == 0:
#         print ("No es posible dividir entre 0")
#     else:
#         div = num1 / num2
#         print(f"El resultado de la division es: {div}")
# else:
#     print("La operacion ingresada no es valida")


# print("----------------------------------------------------")


# # Ejercicio 3: Año bisiesto
# # Pide al usuario que introduzca un año y determina si es bisiesto.
# # Un año es bisiesto si es divisible por 4, excepto si es divisible por 100 pero no por 400.
# print("Año bisiesto\n")

# año = int(input("Por favor ingrese un año\n"))

# if (año % 4 == 0 and año % 100 != 0) or año % 400 == 0:
#     print("El año es bisiesto")
# else:
#     print("El año no es bisiesto")


# print("----------------------------------------------------")

# # Ejercicio 4: Categorizar edades
# # Pide al usuario que introduzca una edad y la clasifique en:
# # - Bebé (0-2 años)
# # - Niño (3-12 años)
# # - Adolescente (13-17 años)
# # - Adulto (18-64 años)
# # - Adulto mayor (65 años o más)

# edad = int(input("Por favor ingrese una edad: \n"))

# if edad >=0 or edad <= 2:
#     print("Bebé")
# elif edad >=3 or edad <=12:
#     print("Niño")
# elif edad >=13 or edad <=17:
#     print("Adolescente")
# elif edad >=18 or edad <=64:
#     print("Adulto")
# elif edad >= 65:
#     print("Adulto mayor")
# else:
#     print("Edad no valida")

print("----------------------------------------------------")


"""
Descuento en tienda

Pide el total de una compra.

Si es mayor o igual a 100:

aplica 10% de descuento

Si no:

no hay descuento

Muestra el total final.
"""

# print("Descuento en tienda\n")

# total = int(input("Por favor ingresa el total de la compra "))

# if total >= 100:
#     descuento = 0.1
#     total_compra = total - (descuento*total)
#     print(f'Tienes un descuento del 10%, el total es {total_compra}')
# else:
#     total_compra = total
#     print(f'No tienes descuento, el total es {total_compra}') 

print("----------------------------------------------------")



"""
Acceso permitido

Pide:

edad

si tiene permiso (true / false)

Puede entrar si:

edad >= 18 o tiene permiso

Muestra si puede o no entrar.
"""

# print("Acceso permitido\n")

# edad = int(input("Ingresa tu edad:\n"))
# permiso = input("Tienes permiso?: (Si/No)")

# tiene_permiso = permiso.lower() == "si"

# if edad >=18 or tiene_permiso:
#     print("Puedes entrar")
# else:
#     print("No puedes entrar")

print("----------------------------------------------------")



"""
Mini cajero automático

Saldo inicial: 500

Pide cuánto desea retirar.

Si el monto es válido y hay saldo:

permite el retiro

Si no:

muestra error
"""
# print(f'Mini cajero automarico \n')

# saldo_inicial = 500

# retiro = int(input("Cuanto deseas retirar:\n"))

# if (retiro > 0 and retiro <= saldo_inicial):
#     saldo_inicial -= retiro
#     print(f"Retiro realizado, te quedan {saldo_inicial} en la cuenta")
# else:
#     print("No puedes realizar el retiro")


"""
Reto 1 – Sistema de notas completo

Pide al usuario:

nombre

nota1

nota2

nota3

Calcula el promedio y muestra:

Promedio

Estado:

Excelente → promedio ≥ 4.5

Aprobado → promedio ≥ 3.0

Reprobado → < 3.0

💡 Extra:
Si alguna nota es menor a 2.0, mostrar:

⚠️ Riesgo académico

"""

print("-----------------------------------------")

print("Sistema de notas completo \n")

nombre = input("Ingresa tu nombre: \n")
nota1 = float(input("Ingresa la primera nota: \n"))
nota2 = float(input("Ingresa la segunda nota: \n"))
nota3 = float(input("Ingresa la tercera nota: \n"))

promedio = ((nota1 + nota2 + nota3) / 3)

if promedio >= 4.5:
    print(f"Su estado es Excelente, promedio de {promedio}")
elif promedio >= 3.0:
    print(f"Su estado es Aprobado, promedio de {promedio}")
else:
    print(f"Su estado es reprobado, promedio de {promedio}")

if nota1 < 2.0 or nota2 < 2.0 or nota3 < 2.0:
    print(f"⚠️ Riesgo académico, tienes una nota menor a 2.0")



