"""
Bucles while: permiten ejecutar un bloque de codigo repetidamente mientras se cumpla una condición
"""
import os   
os.system("clear")

print("\nBucle While\n")

#Bucle con una simple condicion 
contador = 0

while contador <= 5: #Condicion de salida: Cuando el contador sea > 5 no entra en el bucle
    print(contador)
    contador += 1 #Muy importante para evitar un bucle infinito, aqui nos acercamos a la condicion de salida 

#Utilizando la palabra break para romper el bucle
print("\nBucle While con Break\n")

contador = 0
while True: #Bucle infinito, es importante una condicion de salida 
    print(contador)
    contador += 1
    if contador == 5:
        break #Se sale del bucle

#Tambien podemos usar el break para evitar que una busqueda se haga hasta el final cuando ya hemos encontrado lo que necesitamps

print("\nBucle While con Break para busqueda\n")

contador = 0

while contador <= 100:
    contador += 1
    print(contador)
    if contador % 5 == 0:
        print("Numero divisible entre 5 encontrado")
        break #Cuando encontremos un numero divisible entre 5 se sale del bucle 


print("\nBucle While con Continue\n")
#Continue: Lo que hace es saltar esa iteracion en concreto y continuar con el bucle. Evita iteraciones que no necitas

contador = 0

while contador < 10:
    contador += 1
    if contador % 2 == 0:
        continue
    print(contador)

print("\nBucle While con else\n")

contador = 0

while contador < 5: #Cuando esta condicion no se cumple va al else
    print(contador)
    contador += 1

else:
    print("El bucle ha terminado")

#El else se usa cuando queremos asegurarnos que la condicion de salida ha sido falsa
#Normalmente cuando se usa un break en el while nunca va al else porque la condicion nunca pasa a ser falsa


#Pedirle al usuario un numero que tiene que ser positivo, sino no le dejamos en paz
print("\nPedirle al usuario un numero que tiene que ser positivo\n")

numero = -1

while numero < 0:
    numero = int(input("Escribe un numero que sea positivo"))
    if numero < 0:
        print("El numero debe ser positivo")

print(f"El numero que has introducido es {numero}")


print("\nPedirle al usuario un numero que tiene que ser positivo con try except\n")
#El try except lo que hace es que si ocurre algun error que tumbe el programa, antes de hacer que se rompa controla el error
#Por ejemplo, cuando esperamos un numero y nos dan una letra
numero = -1

while numero < 0:
    try:
        numero = int(input("Escribe un numero que sea positivo"))
        if numero < 0:
            print("El numero debe ser positivo")  
    except:
        print("Lo que introduces debe ser un numero")
  

print(f"El numero que has introducido es {numero}")
