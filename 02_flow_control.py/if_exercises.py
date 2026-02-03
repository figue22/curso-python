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
print("Comparador de numeros\n")

num1 = int(input("Por favor ingrese el primer numero\n"))
num2 = int(input("Por favor ingrese el segundo numero\n"))


if num1 > num2:
    print(f"El numero {num1} es mayor que el numero {num2}")

elif num1 < num2:
    print(f"El numero {num1} es menor que el numero {num2}")

else:
    print(f"El numero {num1} es igual que el numero {num2}")

print("----------------------------------------------------")


# Ejercicio 2: Calculadora simple
# Pide al usuario dos números y una operación (+, -, *, /)
# Realiza la operación y muestra el resultado (maneja la división entre zero)
print("Calculadora Simple\n")
num1 = int(input("Por favor ingrese el primer numero\n"))
num2 = int(input("Por favor ingrese el segundo numero\n"))
operacion = input("Por favor ingrese la operación que desea realizar (+,-,*,/)\n")

if operacion == "+":
    suma = num1 + num2
    print(f"El resultado de la suma es: {suma}")
elif operacion == "-":
    resta = num1 - num2
    print(f"El resultado de la resta es: {resta}")
elif operacion == "*":
    mult = num1 * num2
    print(f"El resultado de la multiplicacion es: {mult}")
elif operacion == "/":
    if num2 == 0:
        print ("No es posible dividir entre 0")
    else:
        div = num1 / num2
        print(f"El resultado de la division es: {div}")
else:
    print("La operacion ingresada no es valida")


print("----------------------------------------------------")


# Ejercicio 3: Año bisiesto
# Pide al usuario que introduzca un año y determina si es bisiesto.
# Un año es bisiesto si es divisible por 4, excepto si es divisible por 100 pero no por 400.
print("Año bisiesto\n")

año = int(input("Por favor ingrese un año\n"))

if (año % 4 == 0 and año % 100 != 0) or año % 400 == 0:
    print("El año es bisiesto")
else:
    print("El año no es bisiesto")


print("----------------------------------------------------")

# Ejercicio 4: Categorizar edades
# Pide al usuario que introduzca una edad y la clasifique en:
# - Bebé (0-2 años)
# - Niño (3-12 años)
# - Adolescente (13-17 años)
# - Adulto (18-64 años)
# - Adulto mayor (65 años o más)

edad = int(input("Por favor ingrese una edad: \n"))

if edad >=0 or edad <= 2:
    print("Bebé")
elif edad >=3 or edad <=12:
    print("Niño")
elif edad >=13 or edad <=17:
    print("Adolescente")
elif edad >=18 or edad <=64:
    print("Adulto")
elif edad >= 65:
    print("Adulto mayor")
else:
    print("Edad no valida")
