"""
Valores logicos -> True (verdadero), False (falso)
fundamentales para el control y la logica de programacion

"""
import os   #->OS:Modulo del sistema operativo, al importarlo podemos acceder al sistema y ejecutar cualquier comando
os.system("clear") #Le pasamos el comando clear y la terminal se va a limpiar siempre antes de ejecutar

#Los booleanos represntan un valor de verdad: True o False

print("\nValores booleanos basicos:")
print(True)
print(False)

#Operadores de comparación: devuelven un valor booleano
print("\nOperadores de comparación:")
print("5 > 3:", 5 > 3)        #True
print("5 < 3", 5 < 3)         #False
print("5==5:", 5 == 5)      #True (Igualdad)
print("5!=3:", 5!=3)          #True (Desigualdad)
print("5>=5", 5>=5)           #True (Mayor o igual que)
print("5<=3", 5<=3)          #False (Menor o igual que)

print("\nComparar cadenas de texto:")

print("'manzana' < 'pera'", "manzana" < "pera") #true: Hace una comparacion alfabeticamente, la inicial que primero este en el alfabeto es la mas pequeña, si son iguales sigue con la siguiente
print("'Hola' == 'hola'", "Hola" == "hola") #False


