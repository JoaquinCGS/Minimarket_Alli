def sistema_alli():
    inventario = {
        "Pan": 50,
        "Leche": 20,
        "Harina": 30,
        "Aceite": 15
    }
    ventas_totales = 0.0

    while True:
        print("\n===============================")
        print("   SISTEMA MINIMARKET ALLI")
        print("===============================")
        print("1. Registrar Venta")
        print("2. Consultar Stock")
        print("3. Ingresar Mercadería")
        print("4. Reporte de Ventas del Día")
        print("5. Salir")
        
        opcion = input("\nSeleccione una opción (1-5): ")

        if opcion == "1":
            producto = input("Producto a vender: ").capitalize()
            if producto in inventario:
                cantidad = int(input(f"Cantidad de {producto}: "))
                if inventario[producto] >= cantidad:
                    precio = float(input("Precio unitario: $"))
                    inventario[producto] -= cantidad
                    subtotal = cantidad * precio
                    ventas_totales += subtotal
                    print(f"\n>>> Venta exitosa: {cantidad} {producto}(s)")
                    print(f">>> Total a cobrar: ${subtotal}")
                else:
                    print("\n[ERROR] Stock insuficiente para realizar la venta.")
            else:
                print("\n[ERROR] El producto no existe en el inventario.")

        elif opcion == "2":
            print("\n--- ESTADO ACTUAL DEL INVENTARIO ---")
            for prod, stock in inventario.items():
                print(f"- {prod}: {stock} unidades")

        elif opcion == "3":
            producto = input("Nombre del producto a reponer: ").capitalize()
            cantidad = int(input("Cantidad que ingresa: "))
            inventario[producto] = inventario.get(producto, 0) + cantidad
            print(f"\n>>> Inventario actualizado: {producto} ahora tiene {inventario[producto]} unidades.")

        elif opcion == "4":
            print(f"\n>>> TOTAL RECAUDADO EN LA SESIÓN: ${ventas_totales}")

        elif opcion == "5":
            print("\nCerrando sistema... ¡Buen trabajo hoy, equipo Alli!")
            break

        else:
            print("\n[ERROR] Opción no válida. Por favor, intente de nuevo.")

if __name__ == "__main__":
    sistema_alli()