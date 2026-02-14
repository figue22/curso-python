"""
Listas: Secuencias mutables de elementos, pueden contener elementos de diferentes tipos 
"""

import os   
os.system("clear")


#Creacion de listas
print("\nCrear listas")

lista1 = [1, 2, 3, 4, 5] #Lista de enteros
lista2 = ["manzanas", "peras", "platanos"] #Lista de cadenas
lista3 = [1, "hola", 3.14, True] #Lista de tipos mixtos

lista_vacia = [] #Lista vacia

lista_de_listas = [[1,2], [3,4]] #Listas dentro de una lista

matriz = [[1,2], [2,3], [4,5]] #Lo mismo que las listas de listas


print(lista1)
print(lista2)
print(lista3)
print(lista_vacia)
print(lista_de_listas)
print(matriz)

#Acceso a elementos por indice
print("\nAcceso a elementos por indice")
print(lista2[0]) #primer elemento manzanas
print(lista2[1]) #segundo elemento peras
print(lista2[-1]) #platanos, el indice negativo inicia de atras hacia adleante
print(lista2[-2]) #peras, el indice negativo inicia de atras hacia adleante

print(lista_de_listas[1][0]) #Accedemos al numero 3

#Slicing (rebanado de listas)
lista1 = [1, 2, 3, 4, 5] #Lista de enteros

#Para tener una lista solo del 2 al 4
print(lista1[1:4]) #[2,3,4], no incluye el elemento con el indice 4
print(lista1[:3]) #[1,2,3]
print(lista1[2:])#[3,4,5]
print(lista1[:])#Copia de la lista, [1,2,3,4,5]

lista1 = [1, 2, 3, 4, 5, 6, 7, 8] #Lista de enteros

print(lista1[::2]) #El tercer parametro es el paso, de a cuantos indices va saltando, en este caso va de 2 en 2 
print(lista1[::-1]) #Devuelve la lista invertida porque el paso esta en -1 

#Modificar una lista
print("\nModificar una lista")
print(lista1)
lista1[0] = 20
print(lista1)

#Añadir elementos a una lista

print("\nAñadir elementos a una lista")

#Forma larga y menos eficiente
lista1 = [1,2,3]

lista1 = lista1 + [4,5,6] #Concatena la lista1 con  [4,5,6] -> [1,2,3,4,5,6]
print(lista1)

#Forma corta y mas eficiente
lista1 += [7,8,9]
print(lista1)

