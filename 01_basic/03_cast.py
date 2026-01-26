""""

 El casting de tipos es transformar el tipo de un dato en otro, por ej: 
 de string a int y viceversa

"""

print("Conversion de tipos \n")
print("Convertir string a int")
print(type("100"))
print(type(int("100")))

print("Ejemplo: Suma de un int con un string convertido a int", 2 + int("100"), '\n')

print("Convertir int a string")
print(type(100))
print(type(str(100)))

print("Ejemplo: Concatenar un string con un int convertido a string ", "2" + str(100), '\n' )

print("Convertir string a float")
print(type("100"))
print(type(float("100")))

print("Ejemplo: Suma de un float con un string convertido a float", 2.5 + float("2.5"), '\n')

print("Convertir float a int") #Solo nos da la parte entera del float entonces pierde precision 
print(type(3.1416))
print(type(int(3.1416)))
print(int(3.1416), "Pierde precision, solo nos da el 3, no es un redondeo, solo se elimina la parte decimal", '\n')

print("Convertir int a booleano") #El unico entero que al convertirlo en bool es false es el 0
print(bool(3))
print(bool(0))
print(bool(-1))
print(bool(0.0))
print(" ")
print("Convertir str a booleano")
print(bool("False"))
print(bool(""), "Da false porque es vacia") #La unica cadena que da false es la cadena vacia, no cuenta el espacio en blanco
print(bool(" "), '\n')

print("Cosas que no puedes hacer:")
print("1. Transformar cadenas de texto que no contenga numeros a enteros, int('Hola mundo')")
print("NOTA: Existe el casting implicito, este ocurre automaticamente y no hay que usar funciones, comunmente cuando se suma un entero y un float, el resultado es un float")




