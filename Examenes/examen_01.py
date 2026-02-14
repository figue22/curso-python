
"""
Examen 01

"""

"""
1. ¿Cuál es la diferencia entre:

lista2 = lista1
lista2 = lista1.copy()


R/: El primero, esta referenciando la lista1 en la lista2, es decir que todo cambio que se haga en lista1
    va a afectar tambien a lista2 mientras que el segundo hace una copia de lista1 en lista2 lo que la hace 
    totalmente independiente a cambios en la lista1


2. ¿Qué devuelve este código y por qué?

print("papa" in ["papapa"])

R:/ El codigo devuelve False, porque se está buscan exactamente el string 'papa' dentro de la lista y este no esta.
    Devolveria True si se comparara string con string.

3. ¿Por qué es mala práctica eliminar elementos de una lista mientras se recorre con for?
  R:/ Esto es mala practica porque estamos modificando una lista al mismo tiempo que la recorremos, esto podria ocasionar 
      errores en los indices y bugs no deseados

4. ¿Qué hace el método pop() y qué diferencia tiene con remove()?

    R:/ El metodo pop elimina el ultimo elemento de la lista, o si se le pasa un indice eliminaria el elemento de ese indice
        ademas, retorna el elemento que se elimino y lo puede guardar en una variable
        El metodo remove, elimina un elemento pasandole como parametro no el inidice sino el elemento como tal ademas, 
        no retorna el elemento eliminado ademas, elimina la primera aparicion del elemento

5. ¿Para qué sirve el bucle while y cuándo lo usarías en lugar de for?
   R/: El bucle while sirve para iterar mientras se cumpla cierta condicion, cuando esta ya no se cumpla, saldriamos
       del bucle. 
       Se usaria en lugar del for cuando no conocemos el limite de iteraciones que necesitamos 
""" 


# """
# 🟡 PARTE B  Ejercicios cortos (código)
# """
# """
# 6. Validación de entrada

# Pide al usuario un número entero mayor que 0.

# Si el usuario se equivoca, vuelve a pedirlo

# Usa while

# No uses try/except

# """
# numero = -1

# while numero <= 0:
#     numero = int(input("Dame un numero entero mayor que 0: \n"))
#     if numero <= 0:
#         print("El numero debe ser mayor o igual que 0")

# print(f"Correcto, el numero es {numero}")



# """
# 7. Conteo con listas

# Dada la lista:

# datos = ["a", "b", "a", "c", "b", "a"]


# Imprime:

# a -> 3
# b -> 2
# c -> 1


# 📌 Sin imprimir duplicados.
# """
# datos = ["a", "b", "a", "c", "b", "a"]

# datos_sin_duplicados = []

# for dato in datos:
#     cuenta = datos.count(dato)
#     if dato not in datos_sin_duplicados:
#         datos_sin_duplicados.append(dato)
#         print(f"{dato} --> {cuenta}")


# """
# 8. Eliminación controlada

# Dada la lista:

# numeros = [1, 2, 3, 2, 4]


# Elimina solo un 2:

# usando while

# sin usar remove()

# """

# numeros = [1, 2, 3, 2, 4]
# contador = 0
# while contador < len(numeros):
#     if numeros[contador] == 2:
#         numeros.pop(contador)
#         break

#     contador+= 1 

# print(numeros)



# """
# 9. Mini sistema con while

# Crea un programa que:

# Muestre un menú:

# 1. Agregar producto
# 2. Eliminar producto
# 3. Mostrar lista
# 4. Salir


# Use una lista productos

# Permita agregar productos

# Permita eliminar un producto solo si existe

# El programa debe repetirse hasta que el usuario elija salir

# 📌 Debe usar:

# while

# if / elif / else

# listas

# métodos de listas

# input y print

# """


# productos = []

# ejecucion = True

# while ejecucion:

#     print("1. Agregar producto")
#     print("2. Eliminar producto")
#     print("3. Mostrar lista")
#     print("4. Salir")

#     opcion = int(input("Ingrese la opcion que desea: \n"))

#     if opcion == 1:
#         producto_agregar = input("Ingrese el nombre del producto: \n").lower()
#         productos.append(producto_agregar)
#         print(f"El producto {producto_agregar} ha sido agregado con exito: {productos}")
    
#     elif opcion == 2:
#         producto_eliminar = input("Ingrese el nombre del producto: \n").lower()
#         if producto_eliminar in productos:
#             productos.remove(producto_eliminar)
#             print(f"El producto {producto_eliminar} ha sido eliminado con exito: {productos}")
#         else:
#             print(f"El produco {producto_eliminar} no se encuentra registrado")

#     elif opcion == 3:
#         print(f"Lista de productos: {productos}")

#     elif opcion == 4:
#         print("Programa terminado")
#         ejecucion = False

#     else:
#         print("Opcion invalida")


# """

# 1. Conversión segura

# Pide al usuario un número entero.

# Si escribe algo que no sea número, muestra:

# Entrada inválida


# Si es válido, muestra el número.
# """


# try:
#     numero = int(input("Por favor ingresa un numero entero: \n"))
#     print(f"Entrada valida {numero}")
# except:
#     print("Entrada invalida")

        
# """
# División protegida

# Pide dos números al usuario.

# Si el segundo número es 0 → mostrar mensaje de error

# Si todo está bien → mostrar el resultado de la división

# 📌 Errores a cubrir:

# ValueError

# ZeroDivisionError

# """
# try:
#     numero1 = int(input("Ingrese el numero 1:\n"))
#     numero2 = int(input("Ingrese el numero 2:\n"))

#     division = numero1/numero2
#     print(f"Resultado de la division: {division}")

# except:
#     print("Entrada invalida o division por 0 ")

# """
# Entrada obligatoria válida

# Pide un número entero hasta que el usuario lo ingrese correctamente.

# No se permite salir hasta que sea válido

# Usa while + try/except

# """
# ejecucion = True
# while ejecucion:
#     try:
#         numero = int(input("Ingrese un numero:\n"))
#         print(f"Numero valido {numero}")
#         ejecucion = False


#     except:
#         print("Error, intente de nuevo")


"""
Número entero seguro

Pide un número entero al usuario.

Si no es entero → mostrar "Entrada inválida"

Si es válido → mostrar "Número válido: X"
"""

# while True:
#     try:
#         numero = int(input("Ingrese un numero entero: \n"))
#         print(f"Numero valido {numero}")
#         break

#     except ValueError:
#         print("Valor invalido, ingrese un numero")


# """
# Suma protegida

# Pide dos números enteros y muestra la suma.

# Errores a manejar:

# El usuario escribe letras

# """

# while True:
#     try:
#         numero1 = int(input("Ingrese el numero 1: \n"))
#         numero2 = int(input("Ingrese el numero 2: \n"))
#         suma = numero1 + numero2
#         print(F"Correcto, la suma es: {suma}")
#         break


#     except ValueError:
#         print("Ingresa un valor correcto")


# """
# Pide dos números.

# Si el segundo es 0 → mensaje de error

# Si alguno no es número → mensaje de error

# Si todo está bien → mostrar el resultado

# """

# while True:
#     try:
#         numero1 = int(input("Ingrese el numero 1: \n"))
#         numero2 = int(input("Ingrese el numero 2: \n"))
#         division = numero1 / numero2
#         print(F"Correcto, la division es: {division}")
#         break


#     except ValueError:
#         print("Ingresa un valor correcto")

#     except ZeroDivisionError:
#         print("El segundo valor no puede ser 0")


# """
# Dada la lista:

# numeros = [10, 20, 30]


# Pide un índice al usuario y muestra el valor.

# Errores a manejar:

# Índice fuera de rango

# Entrada no numérica

# """
# numeros = [10, 20, 30]

# try:
#     indice = int(input("Ingrese el indice: \n"))
#     print(f"El indice es: {numeros[indice]}")

# except ValueError:
#     print("Por favor ingrese un valor valido")

# except IndexError:
#     print("Indice fuera de rango, intente de nuevo")



""""
Sistema de login simple

Crea un programa que:

Pida un PIN (entero)

PIN correcto = 1234

Si no es número → error

Si es incorrecto → mensaje

Máximo 3 intentos

📌 Usa:

while

try / except

Contador

"""

PIN_CORRECTO = 1234
contador = 1
limite = 3
while contador <= limite:
    try:
        pin_ingresado = int(input("Ingrese el pin:\n"))

        if pin_ingresado == PIN_CORRECTO:
            print("Validacion exitosa")
            break

        elif contador == limite:
            print("Haz llegado al limite de intentos, intenta de nuevo en 10 minutos")
            break

        else:
            print(f"Te quedan {limite - contador} intentos")
            contador+= 1
            

    except ValueError:
        print("Ingresa un valor de pin valido")



