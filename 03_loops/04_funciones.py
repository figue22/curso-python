"""
Funciones: Bloques de codigo reutilizables y parametrizables para hacer tareas especificas
"""



"""
definicion de una funcion

def nombre_de_la_funcion(parametro1, parametro2, ...):
    #Comentarios o docstring
    #Cuerpo de la funcion
    return valor_de_retorno #opcional
"""

#Ejemplo de una funcion para imprimir algo en consola

def saludar():
    print("Hola")

saludar() #Invocamos a la funcion 

#Ejemplo de una funcion con parametro

def saludar_a(nombre):
    print(f"Hola {nombre}")

saludar_a("Juan Manuel")

#El parametro es lo que acepta la funcion, el argumento es lo que le pasamos a la funcion para que trabaje

#Funciones con mas parametros

def sumar(a,b):
    suma = a+b
    return suma

resultado = sumar(5,10)
print(resultado)


#Documentar funciones con docstring

def restar(a,b):
    """
    Resta dos numeros y devuelve el resultado
    """
    resta = a-b
    return resta


#Acceder a la documentacion de una funcion

print(restar.__doc__)
#help(restar)

#Parametros por defecto de una funcion

def multiplicar(a, b = 2):
    return a*b

print(multiplicar(2)) #El parametro b es por defecto 2, osea que la funcion hará 2*2
print(multiplicar(2,3)) #Podemos cambiar el argumento b, no es obligatorio que sea 2

#Argumentos por posicion:

def describir_persona(nombre, edad, sexo):

    print(f"Soy {nombre} tengo {edad} años y me identifico como {sexo}")


#Los parametros son posicionales, importa el orden en el que los pasemos.
describir_persona("Juan Manuel", 22, "Hombre")


#Argumentos por clave o parametros nombrados:
#No importa el orden desde que pongamos el  nombre del parametro
describir_persona(sexo="gato", nombre="Juan Manuel", edad= 22)

#Argumentos de longitud de variables (*args)

def sumar_numeros(*args): #Los argumentos se pasan de forma iterable, no sabemos cuantos
    suma = 0
    for num in args:
        suma+= num
    return suma

print(sumar_numeros(1,2,3,4,5)) #Se pueden pasar el numero de argumento que necesitemos


#Argumentos de clave-valor variable (**kwargs)

def mostrar_informacion_de(**kwargs):
    for clave, valor in kwargs.items():
        print(f"{clave}: {valor}")

mostrar_informacion_de(nombre = "Juan", edad = 22)
print("---------------------")
mostrar_informacion_de(edad = 22, nombre = "Juan", sexo = "Hombre")
