"""

Los diccionarios son colecciones de pares clave-valor, sirven para almacenar datos relacionados

"""

#Ejemplo ripico de diccionario

persona = {
    "nombre": "Juan Manuel",
    "edad": 22,
    "es_estudiante": True,
    "calificaciones": [7,8,9],
    "sociales":{
        "facebook": "Juan Manuel Figueroa",
        "instagram": "figueroa_03"
    }

}

#Para acceder a los valores

print(persona["nombre"])
print(persona["calificaciones"][2])
print(persona["sociales"]["facebook"])

#Cambiar valores al acceder
persona["nombre"] = "Juan Ma"
print(persona)


#Eliminar completamente una propiedad

del persona["edad"]
print(persona)

#Eliminar una propiedad y obtener el valor que habia ahi

es_estudiante = persona.pop("es_estudiante")
print(es_estudiante)
print(persona)


#Sobreescribir un diccionario con otro diccionario

a = {"name":"JuanMa", "age": 25}
b = {"name":"Figue", "es_estudiante": True}

a.update(b)

print(a)

#Comprobar si existe una propiedad

print("nombre" in persona) #True


#Obtener todas las claves

print("\nClaves")
print(persona.keys())

#Obtener todos los valores
print("\nVlores")

print(persona.values())

#Obtener tanto clave como valor:
print("\nClaves y valores")

print(persona.items())

for key, value in persona.items():
    print(f"{key}: {value}")
    