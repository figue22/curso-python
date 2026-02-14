"""
Crear y consultar diccionario

Crea una función:

def obtener_precio(productos, nombre):


Que:

Reciba un diccionario como:

productos = {"pan": 1.5, "leche": 2.0, "huevos": 3.2}


Devuelva el precio si el producto existe

Devuelva "Producto no encontrado" si no existe
"""

def obtener_precio(productos, nombre):
    if productos.get(nombre):
        print(productos[nombre])



productos = {"pan": 1.5, "leche": 2.0, "huevos": 3.2}

obtener_precio(productos, "huevos")


"""
Agregar elemento

Crea una función:

def agregar_producto(productos, nombre, precio):


Que:

Agregue el producto si no existe

Si ya existe, muestre "El producto ya existe"
"""

def agregar_producto(productos, nombre, precio):
    if productos.get(nombre):
        print("El producto ya existe")
        return
    
    productos[nombre] = precio


productos = {"pan": 1.5, "leche": 2.0, "huevos": 3.2}

agregar_producto(productos, "agua", 1.9)

print(productos)


"""
Contador de letras

Crea una función:

def contar_letras(texto):


Que:

Devuelva un diccionario donde:

Clave = letra

Valor = cantidad de veces que aparece

"""

def contar_letras(texto):
    conteo = {}
    for letra in texto:
        if letra in conteo:
            suma = conteo[letra] + 1
            conteo[letra] = suma

        else:
            conteo[letra] = 1


    return conteo


print(contar_letras("holaoal"))


"""
Diccionario invertido

Crea una función:

def invertir_diccionario(dic):


Que intercambie claves por valores.

Ejemplo:

{"a":1, "b":2}
→
{1:"a", 2:"b"}

"""

def invertir_diccionario(dic):
    invertido = {}
    for clave, valor in dic.items():
        invertido[valor] = clave
    
    return invertido

dic = {"a":1, "b":2}

print(invertir_diccionario(dic))



"""
Contador de palabras

"""


def contar_palabras(texto):
    palabras = texto.split()
    conteo = {}

    for palabra in palabras:
        if palabra in conteo:
            suma = conteo[palabra] + 1
            conteo[palabra] = suma

        else:
            conteo[palabra] = 1

    return conteo


print(contar_palabras("Hola mundo jaja jaja hola jaja mundo"))