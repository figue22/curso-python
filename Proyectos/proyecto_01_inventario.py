import os   
os.system("clear")

"""
Sistema de Ventas y Control de Inventario (versión básica)
🎯 Objetivo

Crear un programa que permita:

Registrar productos

Controlar inventario

Realizar ventas

Calcular totales y descuentos

Todo usando listas y lógica condicional.

"""

#Definimos las listas necesarias

productos = ['papa', 'yuca']
inventario = [['papa', 10],['yuca', 20]]
precios = [['papa', 100.0], ['yuca', 200.0]]
ventas = []  #Para generar un historial de ventas

#Menu inicial
ejeucion = True
while ejeucion:
    print("\n**Menú inicial Sistema de control de ventas**\n")
    print("1.Registrar producto")
    print("2.Mostrar inventario")
    print("3.Realizar venta")
    print("4.Eliminar producto")
    print("5.Mostrar ventas")
    print("6.Salir")

    opcion_elegida = int(input("Ingrese la opcion que desea realizar: \n"))

    if opcion_elegida == 1:

        """
        Se piden los datos para registrar los productos y se ingresan a las respectivas listas
        """
        nombre_producto = input("Ingrese el nombre del producto: \n").lower()
        precio_producto = float(input("Ingrese el precio del producto: \n"))
        stock_producto = int(input("Ingrese el stock del producto: \n"))

        productos.append(nombre_producto) 
        inventario.append([nombre_producto, stock_producto])
        precios.append([nombre_producto, precio_producto])

        print(f"\nProducto agregado con exito, {productos}\n")

    elif opcion_elegida == 2:
        """
        Se toma la lista de inventario y se muestra completa o de un producto en especifico

        """
        print("\n¿Que opción desea?\n")
        print("1.Ver todo el inventario")
        print("2.Ver inventario de un producto especifico\n")

        opcion_inventario = int(input("Ingrese la opción que desea: \n"))

        if opcion_inventario == 1:
            print(inventario)
        elif opcion_inventario == 2:
            producto_elegido = input("Ingrese el nombre del producto: \n").lower()
            
            if producto_elegido in productos:
                for item_inventario in inventario:
                    if item_inventario[0] == producto_elegido:
                        print(item_inventario)
            else:
                print("\nEl producto no se encuentra registrado\n")
                    
        else:
            print("\nOpcion invalida\n")

    elif opcion_elegida == 3:
        """
        Se realiza venta de un producto con cantidad <= al stock y se registra la venta
        """
        producto_venta = input("Ingrese el nombre del producto: \n").lower()
        cantidad_producto = int(input("Ingrese la cantidad que desea comprar: \n"))
        
        if producto_venta in productos:
            for item_precio in precios:
                if producto_venta == item_precio[0]:
                    precio_producto = item_precio[1]
                    precio_total = precio_producto * cantidad_producto

            for item_inventario in inventario:
                if producto_venta == item_inventario[0]:
                    if (item_inventario[1] >= cantidad_producto):
                        stock_restante = item_inventario[1] - cantidad_producto
                        item_inventario[1] = stock_restante
                        ventas.append([producto_venta, cantidad_producto, precio_total])
                        print(f"\nVenta realizada, inventario restante: {inventario}\n")
                    else:
                        print(f"El producto {producto_venta} no cuenta con el stock disponible")
        else:
            print(f"\nEl producto {producto_venta} no se encuentra registrado\n")
                

    elif opcion_elegida == 4:
        """
        Se realiza la eliminacion de un producto
        """

        producto_eliminar = input("Ingrese el nombre del producto que desea eliminar: \n").lower()

        if producto_eliminar in productos:
            productos.remove(producto_eliminar)

            for item_inventario in inventario:
                if producto_eliminar == item_inventario[0]:
                    indice_eliminar = inventario.index(item_inventario)
                    inventario.pop(indice_eliminar)

            for item_precios in precios:
                if producto_eliminar == item_precios[0]:
                    indice_eliminar = precios.index(item_precios)
                    precios.pop(indice_eliminar)
        
            print(f"Producto eliminado con exito \n {productos} \n {precios} \n {inventario} ")

        else:
            print("\nEl producto indicado no se encuentra registrado, verifique el nombre\n")
        
    elif opcion_elegida == 5:
        """
        Se toma la lista de ventas y se muestran al usuario
        """
        print("\n¿Que opción desea?\n")
        print("1.Ver todas las ventas")
        print("2.Ver ventas de un producto especifico")

        opcion_ventas = int(input("Ingrese la opción que desea: \n"))

        if opcion_ventas == 1:
            print(ventas)
        elif opcion_ventas == 2:
            producto_elegido = input("Ingrese el nombre del producto: \n").lower()
            
            encontro_producto = False
            for item_ventas in ventas:
                if producto_elegido == item_ventas[0]:
                    print(item_ventas)
                    encontro_producto = True
            
            if not encontro_producto:
                print(f"No hay ventas para el producto {producto_elegido}")

        else:
            print("Opcion invalida")

    elif opcion_elegida == 6:
        print("\nEl programa ha terminado.\n")
        ejeucion = False

    else:
        print("Opcion invalida")

        










