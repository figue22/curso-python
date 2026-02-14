"""

Metodos de las listas: Los metodos mas importantes para trabajar con listas

"""
import os   
os.system("clear")

lista1 = ["a","b","c","d"]

#Añadir o insertar elementos a la lista

lista1.append("e") #->Añadimos un elemento al final de la lista
print(lista1)

lista1.insert(1, '@') #Inserta un elemento en la posicion que le indiquemos como primer argumento
print(lista1)

lista1.extend(['🏃','🏃']) #Agrega elementos al final de la lista, mas de 1
print(lista1)

#Eliminar elementos de la lista

lista1.remove('@') #Elimina la PRIMERA aparicion de la cadena de texto @, no se pasa el indice, se pasa el elemento como tal
print(lista1)

ultimo = lista1.pop() #Elimina el ultimo elemento de la lista y ademas te lo retorna
print(ultimo)
print(lista1)

lista1.pop(1) #Elimina el elemento que esta en el indice 1, o el que le pases
print(lista1)

#del lista1[-1] #Elimina de la lista el elemento que este en el indice indicado

lista1.clear() #Elimina todos los elementos de la lista
print(lista1)


#Eliminar un rango de elementos

lista1 = ['🐨','🐼','🐸','🐭','🐹']
del lista1[3:]
print(lista1)


#Ordenar listas 

print("\nOrdenar listas")

numbers = [3,10,2,8,99,101]
numbers.sort() #Modifica la lista original, no devuelve nada
print(numbers)

print("\nOrdenar listas creando una nueva lista")

numbers = [3,10,2,8,99,101]
sorted_numbers = sorted(numbers) #Se crea una compia de la lista y se guarda en la variable
print(sorted_numbers)

print("\nOrdenar listas de cadenas de texto")
frutas = ['manzana', 'pera', 'limon']
sorted_frutas = sorted(frutas)
print(sorted_frutas)

print("\nOrdenar listas de cadenas de texto cuando algunas tienen mayuscula")
frutas = ['manzana', 'Pera', 'Limon', 'manzana', 'pera', 'limon']

frutas.sort(key=str.lower) #Aca lo que hace es que convierte cada cadena de la lista en minuscula y luego compara.
                           #Se puede usar cualquier key, no solo lower

print(frutas)




#Metodos utiles

animals =  ['🐹', '🐸', '🐨', '🐹']
print(len(animals)) #Devuelve la longitud de la lista --> 3

print(animals.count('🐹')) #Cuantas veces aparece el elemento '🐹' en la lista

print('🐸' in animals) #Comprueba si hay un 🐸 en la lista --> True o False         

