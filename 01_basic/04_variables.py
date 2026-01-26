
"""
Las variables sirven para guardar datos en memoria, python es de tipado dinamico y fuerte 

"""

#Asignar variable

print("Asignar variables")
my_name = "Juan Manuel" 

print(my_name)
print("-----------------------")

#Las variables se pueden reasignar
print("Reasignar variables")
edad = 21
print(edad)

edad = 23
print(edad)
print("-----------------------")


#Las variables pueden ser de tipado dinamico: el tipo de dato se determina en el tiempo de ejecucion
#Es decir, el tipo de dato no se tiene que declarar explicitamente
#Los tipos de cada variable pueden variar en el timpo de ejecución
print("Tipado dinamico:")
name = "Juanma"
print(type(name))

name = 32
print(type(name))
print("-----------------------")


#Tipado fuerte: No se realizan conversiones de tipo de forma automaticas
print("Tipado fuerte")
print("Esto quiere decir que python no realiza conversiones de tipo automaticamente.")
#print(10 + "2") --> En este caso, si se corre, no correria el programa ya que python no convierte automaticamente el str a int o viceversa
print("-----------------------")


#fstring: Para incluir variables en una cadena de texto y mostrarlas en consola sin necesidad de hacer una transformacion del dato

print("Fstring")
print(f'Hola, mi nombre es {my_name} y tengo {edad} años')
print("-----------------------")


#Forma no recomendada de asignar variables
print("No se recomienda asignar variables asi:")
name, age, city = "Juan", 32, "Chinchiná"

print("-----------------------")


#Convenciones de variables:

print("Convenciones de variables:")

print("Snakecase: mi_nombre_de_variable")
mi_nombre_de_variable = "Snake case okey"
nombre = "okey"
mi_nombre_de_variable_123 = "okey"
MI_CONSTANTE = 3.14 #Pyhton no tiene constantes, pero se pueden simular, nombreandolas con UPPER_CASE.

print("Pascalcase: MiNombreDeVariable, NO recomendad para variables")
MiNombreDeVariable = "NO"

print("Otros")
minombredevariable = "NO" #Todojunto

#Nombres no validos de variables
#123123_variable = "NO" #Con numeros al inicio
#mi-variable = "NO" #Con un guion
# mi variable = "NO" #Con espacios
# variables con palabras reservadas, eje: variable que se llame TRUE = flas

print("-----------------------")

print("Types anotaciones")
#Lo que hace es como dar un comentario para documentar el codigo del tipo de la variable
#Pero en tiempo de ejecucion python no revisa los tipos, es solamnete para informar
#Nota: Si se activa el checkeo de tipos en el vscode, en estos casos el editor si nos avisara que hay un error, pero el programa seguirá compilando.
is_user_logged_in: bool = True

print(is_user_logged_in)

is_user_logged_in = 42
print(is_user_logged_in)