#Python tiene varios tipos de datos
#int, float, str, bool, NoneType, list, tuple, dict, range, set, complex,...

print("int:")
print(10)
print(0)
print(-5)
print(236832684325472342)

print("Float:")
print(3.14)
print(1.0)
print(1e3) #Notación cientifica --> 1000.0

print("Complex:")
print(1 + 2j) #Numero complejo, se usa en temas matematicos y similares

print("Str:")
print("Hola")
print("")
print("123")
print("""
    Multilinea
      """)

print("Bool:")
print(True)
print(False)
print( 1 > 2)

print("NoneType: ") #Este es el unico tipo para representar la ausencia de valor
print(None)
#funcion que nos indica el tipo de dato:
print("Funcion type: ", type(10))
print("Funcion type: ", type(1e3))
print("Funcion type: ", type(1 + 2j))
print("Funcion type: ", type(""" 
                              Multilinea  """))
print("Funcion type: ", type(1 > 2))
print("Funcion type: ", type(None))