"""

Condicionales: Permiten ejecutar codigo o cierta parte del codigo si se cumplen ciertas condiciones 


"""
import os   #->OS:Modulo del sistema operativo, al importarlo podemos acceder al sistema y ejecutar cualquier comando
os.system("clear") #Le pasamos el comando clear y la terminal se va a limpiar siempre antes de ejecutar

print("Sentencia simple condicional")

edad = 18

if edad >= 18:
    print("Eres mayor de edad")
    print("!Felicidades¡")

edad = 15

if edad >= 18:
    print("Eres mayor de edad")
    print("!Felicidades¡")

print("\nSentencia condicional con else")

edad = 15

if edad >= 18:
    print(f"Eres mayor de edad")
else:
    print(f"Eres menor de edad")


print("\nSentencia condicional con elif")

nota = 7

if nota >= 9:
    print("!Sobresaliente¡")
elif nota >= 7:
    print("Notable")
elif nota >=5:
    print("Aprobado")
else:
    print("No estás calificado")

print("\nCondiciones múltiples")

edad = 25
tiene_carnet = True

#Operador AND

if edad >=18 and tiene_carnet: #Con and se deben cumplir las dos o mas condiciones estrictamente
    print("Puedes conducir 🚗")
else:
    print("POLICIAA 👮👮")


#Operador OR

if edad >=18 or tiene_carnet: #Con or se debe cumplir al menos una de las condiciones
    print("Puedes conducir 🚗")
else:
    print("Paga al policia y te deja conducir")

#Operador NOT

es_fin_de_semana = False

if not es_fin_de_semana:
    print("No es fin de semana, hay que estudiar")

print("\nAnidar condicionales")

edad = 20
tiene_dinero = True

if edad >=18:
    if tiene_dinero:
        print("Puedes ir a la discoteca")
    else:
        print("Ahorra")
else:
    print("No puedes entrar a la disco")


#Forma simplificada sin anidar tantos if

if edad < 18:
    print("No puedes entrar a la disco")

elif tiene_dinero:
    print("Puedes entrar a la discoteca")

else:
    print("Ahorra")
    

print("\nLa condicion ternaria:") 
#Es una forma concisa de un if-else en una linea de codigo
#[codigo si cumple la condicion] if [condicion] else [codigo si no cumple]

edad = 17
mensaje = "Es mayor de edad" if edad>=18 else "Es menor de edad"

print(mensaje)


