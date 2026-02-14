"""

range(): Permite crear una secuencia o rango de numeros

puede ser util para for pero no solo para eso

"""

import os   
os.system("clear")


print("\nrange():\n")

nums = range(0,10) #No crea una lista, es un type range. range(inicio, fin, paso). No incluye el 10 o el fin

#El rango no crea la lista con el rango como tal, sino que se van creando los numeros de acuerdo a como los necesitemos

#Se crea basicamenta una secuencia del 0 al 10 (Sin incluir el 10)
print(type(nums))
print(nums)

print("\nrange con for:")

for num in range(0,10):
    print(num)

#range(inicio, fin)
print("\nrange(inicio, fin) con for:")

for num in range(5,10):
    print(num)


print("\nrange(inicio, fin, paso) con for:")

for num in range(0,10,2):
    print(num)

print("\nrange(inicio, fin) con for y numeros negativos:")
for num in range(-5,0):
    print(num)

print("\nrange(inicio, fin, -paso) con for para hacer cuenta atras")
for num in range(10,0,-1):
    print(num)

print("\nrange y listas")

nums = range(0,10)

lista = list(nums)

print(lista)

print("\nUso de range para repetir acciones")
#Asi evitamos un while y la variable contador
# El _ se usa para decir que no se va a usar la variable
for _ in range(0,5):
    print("Hacer 5 veces esto")



