"""
🚀 PROYECTO: Sistema de Gestión de una Tienda Virtual (modo consola)
🧠 Idea general

Vas a crear un programa en consola que simule una tienda donde:

El usuario puede ver productos

Comprar productos

Administrar inventario

Ver ventas realizadas

Salir del sistema
"""

#Definimos el inventario de productos, con productos iniciales de prueba:

#productos = [["nombre", stock, precio]]
productos = [["Laptop", 5, 150000], ["Teclado", 15, 70000], ["Mouse", 7, 50000] ]

#productos = [["nombre", cantidad_comprada, total]]

ventas = [["Laptop", 1, 150000]]


def mostrar_menu():
    """Funcion que muestra el munú de opciones"""

    print("\n------------- TIENDA EN PYTHON-----------\n")
    print("1.Ver productos")
    print("2.Comprar producto")
    print("3.Agregar producto")
    print("4.Ver ventas")
    print("5.Salir")

def ver_productos(productos):
    """Funcion que muestra los productos registrados"""

    for i, producto in enumerate(productos, start=1):
        print(f"{i}.Prodcuto: {producto[0]}, Stock: {producto[1]}, Precio: {producto[2]}")


def comprar_producto(productos, ventas, nombre_producto, cantidad):
    """Funcion que permite comprar un producto, lo dismninuye del stock y registra la venta

        nombre_producto : producto que se desea comprar
        cantidad : cantidad que desea llevar del producto
    
    """
    encontrado = False

    for producto in productos:
        if producto[0].lower() == nombre_producto.lower():
            encontrado = True
            if producto[1] >= cantidad and cantidad > 0:
                producto[1] -= cantidad
                total_venta = producto[2] * cantidad
                ventas.append([producto[0], cantidad, total_venta])
                print(f"Has comprado {cantidad} {nombre_producto}(s) por un total de ${total_venta}")
                
            
            else:
                print("El producto no cuenta con la cantidad total de stock o cantidad negativa")

            break

    if not encontrado:
        print("Producto no registrado")


def agregar_producto(productos, nombre_producto, stock, precio):
    """
    Funcion que agrega un producto a la lista de productos
    
    :param nombre_producto: nombre del producto a agregar
    :param stock: stock del producto que se desea agregar
    :param precio: precio del producto que se desea agregar
    """
    encontrado = False
    for producto in productos:
        if producto[0].lower() == nombre_producto.lower():
            encontrado = True
            print(f"El producto {nombre_producto} ya se encuentra registrado")
            break

    if not encontrado:
        if stock > 0 and precio > 0:
            productos.append([nombre_producto, stock, precio])
            print(f"El producto {nombre_producto} ha sido registrado con exito.")
        else:
            print("El precio o el stock deben ser mayores a 0")




def ver_ventas(ventas):
    """
    Funcion que recorre la lista de ventas y muestra cada una
    """
    if len(ventas) == 0:
        print("No se han realizado ventas hasta el momento")

    else:
        for venta in ventas:
            print(f"{venta[0]} x{venta[1]} --> Total: ${venta[2]}")




def iniciar(productos, ventas):
    """
    Funcion encargada del bucle principal del programa
    """

    while True:
        mostrar_menu()
        try:
           opcion_elegida = int(input("Elija la opcion que desee:\n"))
        
        except ValueError:
            print("Por favor ingrese un numero")
            continue

        if opcion_elegida == 1:
            ver_productos(productos)

        elif opcion_elegida == 2:
            try:
                nombre_producto = input("Ingrese el nombre del producto:\n")
                cantidad = int(input("Ingrese la cantidad que desea comprar:\n"))
                comprar_producto(productos, ventas, nombre_producto, cantidad)
            except ValueError:
                print("Por favor ingrese un numero valido para cantidad")

        elif opcion_elegida == 3:
            try:
                nuevo_producto = input("Ingrese el nombre del producto:\n")
                stock = int(input("Ingrese el stock del producto:\n"))
                precio = float(input("Ingrese el precio del producto:\n"))
                agregar_producto(productos, nuevo_producto,stock,precio)
            except ValueError:
                print("Por favor ingrese un numero")

        elif opcion_elegida == 4:
               ver_ventas(ventas)

        elif opcion_elegida == 5:
            print("El programa ha terminado.")
            break
               
        else:
            print("Numero invalido, intente de nuevo")




iniciar(productos, ventas)








