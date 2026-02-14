"""
Bucles for, permite ejecutar un bloque de codigo repetidamente mientras itera un iterable o una lista

"""
import os   
os.system("clear")

print("\nBucle for\n")

#Iterar una lista

frutas = ["manzana", "pera", "mandarina"]

for fruta in frutas:
    print(fruta)


#Un for se puede iterar por cualquier cosa que sea iterable
cadena = "JuanManuel"

for caracter in cadena:
    print(caracter)

#enumerate(), en la primera posicion devuelve el indice y en la segunda el valor

frutas = ["manzana", "pera", "mandarina"]

for index, fruta in enumerate(frutas):
    print(f"El indice es {index} y la fruta es {fruta}")

#Bucles for anidados:

letras = ["a", "b", "c"]
numeros = [1,2,3]

for letra in letras:
    for numero in numeros:
        print(f"{letra} * {numero}")


#Uso de break y continue

animales = ["perro","gato","raton","loro","pez", "canario"]

#break
print("\nBreak\n")
for indice, animal in enumerate(animales):
    if animal == "loro":
        print(f"El loro esta escondido en el indice {indice} ")
        break

#continue
print("\nContinue\n")

for indice, animal in enumerate(animales):
    if animal == "loro":
        continue

    print(animal)


#Comprension de listas: En una linea hace el bucle del for
print("\nComprencion de listas\n")

animales = ["perro","gato","raton","loro","pez", "canario"]

animales_mayus = [animal.upper() for animal in animales]

print(animales_mayus)

print("\nComprencion de listas con condicionales for\n")

#Ejemplo: muestra los numeros pares en una lista

pares = [num for num in [1,2,3,4,5,6] if num % 2 == 0]
print(pares)
