###
# EJERCICIOS
# Usa siempre que puedas los métodos que has aprendido
###

# Ejercicio 1: Añadir y modificar elementos
# Crea una lista con los números del 1 al 5.
# Añade el número 6 al final usando append().
# Inserta el número 10 en la posición 2 usando insert().
# Modifica el primer elemento de la lista para que sea 0.

# Ejercicio 2: Combinar y limpiar listas
# Crea dos listas:
# lista_a = [1, 2, 3]
# lista_b = [4, 5, 6, 1, 2]
# Extiende lista_a con lista_b usando extend().
# Elimina la primera aparición del número 1 en lista_a usando remove().
# Elimina el elemento en el índice 3 de lista_a usando pop(). Imprime el elemento eliminado.
# Limpia completamente lista_b usando clear().

# Ejercicio 3: Slicing y eliminación con del
# Crea una lista con los números del 1 al 10.
# Utiliza slicing y del para eliminar los elementos desde el índice 2 hasta el 5 (sin incluir el 5).
# Imprime la lista resultante.

# Ejercicio 4: Ordenar y contar
# Crea una lista con los siguientes números: [5, 2, 8, 1, 9, 4, 2].
# Ordena la lista de forma ascendente usando sort().
# Cuenta cuántas veces aparece el número 2 en la lista usando count().
# Comprueba si el número 7 está en la lista usando in.

# Ejercicio 5: Copia vs. Referencia
# Crea una lista llamada original con los números [1, 2, 3].
# Crea una copia de la lista original llamada copia_1 usando slicing.
# Crea otra copia llamada copia_2 usando copy().
# Crea una referencia a la lista original llamada referencia.
# Modifica el primer elemento de la lista referencia a 10.
# Imprime las cuatro listas (original, copia_1, copia_2, referencia) y observa los cambios.

# Ejercicio 6: Ordenar strings sin diferenciar mayúsculas y minúsculas.
# Crea una lista con las siguientes cadenas: ["Manzana", "pera", "BANANA", "naranja"].
# Ordena la lista sin diferenciar entre mayúsculas y minúsculas.

import os   
os.system("clear")

# Ejercicio 1: Añadir y modificar elementos
# Crea una lista con los números del 1 al 5.
# Añade el número 6 al final usando append().
# Inserta el número 10 en la posición 2 usando insert().
# Modifica el primer elemento de la lista para que sea 0.

print("\n1.Añadir y modificar elementos")

numbers = [1,2,3,4,5]
numbers.append(6)
numbers.insert(2,10)
numbers[0] = 0
print(numbers)


# Ejercicio 2: Combinar y limpiar listas
# Crea dos listas:
# lista_a = [1, 2, 3]
# lista_b = [4, 5, 6, 1, 2]
# Extiende lista_a con lista_b usando extend().
# Elimina la primera aparición del número 1 en lista_a usando remove().
# Elimina el elemento en el índice 3 de lista_a usando pop(). Imprime el elemento eliminado.
# Limpia completamente lista_b usando clear().

print('---------------------------------------------------')
print("\n2.Combinar y limpiar listas")

lista_a = [1, 2, 3]
lista_b = [4, 5, 6, 1, 2]

lista_a.extend(lista_b)

lista_a.remove(1)

elemento_eliminado = lista_a.pop(3)
print(elemento_eliminado)

lista_b.clear()
print(lista_a)
print(lista_b)

# Ejercicio 3: Slicing y eliminación con del
# Crea una lista con los números del 1 al 10.
# Utiliza slicing y del para eliminar los elementos desde el índice 2 hasta el 5 (sin incluir el 5).
# Imprime la lista resultante.

print('---------------------------------------------------')
print("\n3.Slicing y eliminacion del")

numbers = [1,2,3,4,5,6,7,8,9,10]

del numbers[2:5]
print(numbers)

# Ejercicio 4: Ordenar y contar
# Crea una lista con los siguientes números: [5, 2, 8, 1, 9, 4, 2].
# Ordena la lista de forma ascendente usando sort().
# Cuenta cuántas veces aparece el número 2 en la lista usando count().
# Comprueba si el número 7 está en la lista usando in.

print('---------------------------------------------------')
print("\n4.Ordenar y contar")

lista1 = [5, 2, 8, 1, 9, 4, 2]

lista1.sort()

conteo = lista1.count(2)
comprobacion = 7 in lista1

print(f'Lista ordenada: {lista1}')
print(f"El numero 2 aparece {conteo} veces en la lista")

if comprobacion:
    print(f'El numero 7 si aparece en la lista')
else:
    print('El numero 7 no aparece en la lista')

# Ejercicio 5: Copia vs. Referencia
# Crea una lista llamada original con los números [1, 2, 3].
# Crea una copia de la lista original llamada copia_1 usando slicing.
# Crea otra copia llamada copia_2 usando copy().
# Crea una referencia a la lista original llamada referencia.
# Modifica el primer elemento de la lista referencia a 10.
# Imprime las cuatro listas (original, copia_1, copia_2, referencia) y observa los cambios.

print('---------------------------------------------------')
print("\n5.Copia vs referencia")

original = [1,2,3]
copia_1 = original[:]
copia_2 = original.copy()
referencia = original
referencia[0] = 10

print(original)
print(copia_1)
print(copia_2)
print(referencia)

# Ejercicio 6: Ordenar strings sin diferenciar mayúsculas y minúsculas.
# Crea una lista con las siguientes cadenas: ["Manzana", "pera", "BANANA", "naranja"].
# Ordena la lista sin diferenciar entre mayúsculas y minúsculas.

print('---------------------------------------------------')
print("\n6.Ordenar strings sin diferenciar mayúsculas y minúsculas.")

frutas = ["Manzana", "pera", "BANANA", "naranja"]

frutas.sort(key=str.lower)
print(frutas)


"""
Objetivos:

Normaliza los datos:

Todo en minúsculas

Sin espacios al inicio o final

Elimina duplicados (sin set)

Ordena alfabéticamente

Invierte el orden

Muestra cuántas veces aparecía "papa" antes de limpiar

"""

datos = ["PAPA", "yuca", "  arroz ", "PAPA", "Yuca", "papa"]

datos_limpios = []


for dato in datos:
    dato_limpio = dato.lower().strip()

    if dato_limpio not in datos_limpios:
        datos_limpios.append(dato_limpio)

datos_limpios.sort(key=str)
datos_limpios.reverse()

print(datos_limpios)

    
"""
Objetivos:

Mostrar el carrito ordenado

Contar cuántas veces aparece cada producto

Permitir eliminar SOLO una unidad de un producto

Vaciar el carrito si el usuario confirma

Hacer una copia del carrito antes de vaciarlo
"""

"""
carrito = ["papa", "yuca", "arroz", "papa", "arroz"]


carrito.sort()

print(f"Carrito ordenado {carrito}")

carrito_sin_duplicados = []
eliminados_carrito = []


for producto in carrito:
    cuenta = carrito.count(producto)
    if producto not in carrito_sin_duplicados:
        carrito_sin_duplicados.append(producto)
        print(f"El producto {producto} aparece {cuenta} veces")

while True:
    print("1. Eliminar producto")
    print("2. Vaciar carrito")

    opcion = int(input("Que opcion desea: \n"))

    if opcion == 1:
        producto_eliminar = input("Que producto desea eliminar: \n").lower()

        for producto in carrito[:]:
            if producto == producto_eliminar:
                if producto not in eliminados_carrito:
                    eliminados_carrito.append(producto)
                    carrito.remove(producto)
                    print(f"Producto eliminado con exito, {carrito}")
                else:
                    print("Solo puede eliminar una unidad de cada producto")
    elif opcion == 2:
        copia_carrito = carrito[:]
        print(f"Copia del carrito: {copia_carrito}")
        carrito.clear()
        print(f"Carrito vaciado con exito, {carrito}")
"""
"""

Dada la lista:

datos = ["a", "b", "a", "c", "b", "a"]


Imprime:

a -> 3
b -> 2
c -> 1


📌 Condiciones:

No imprimir duplicados

Usar count()

Usar una lista auxiliar
"""

datos = ["a", "b", "a", "c", "b", "a"]

datos_sin_duplicados = []

for dato in datos:
    cuenta = datos.count(dato)
    if dato not in datos_sin_duplicados:
        datos_sin_duplicados.append(dato)
        print(f"{dato} -> {cuenta}")


"""
Dada una lista:

numeros = [1, 2, 3, 2, 4, 2]


Elimina solo el primer 2 usando for.

📌 Condiciones:

No usar remove() directamente

No romper el for

No errores de índice

"""

numeros = [1, 2, 3, 2, 4, 2]

numeros_eliminados = []

for numero in numeros[:]:
    if (numero == 2) and (numero not in numeros_eliminados):
        numeros_eliminados.append(numero)
        numeros.remove(numero)

print(numeros)
