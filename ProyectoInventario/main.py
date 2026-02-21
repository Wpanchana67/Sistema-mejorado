# main.py
from modelos.producto import Producto
from servicios.inventario import Inventario


def ejecutar_menu():
    # Al crear el objeto, se cargará el archivo automáticamente
    mi_inventario = Inventario()

    while True:
        print("\n--- 📦 SISTEMA DE INVENTARIO MEJORADO ---")
        print("1. Añadir | 2. Eliminar | 3. Actualizar | 4. Buscar | 5. Listar | 6. Salir")

        opcion = input("Elija una opción: ")

        if opcion == "1":
            try:
                id_p = input("ID: ")
                nom = input("Nombre: ")
                can = int(input("Cantidad: "))
                pre = float(input("Precio: "))
                # El método añadir_producto ahora también guarda en el archivo
                mi_inventario.añadir_producto(Producto(id_p, nom, can, pre))
            except ValueError:
                print("❌ Error: Ingrese valores numéricos válidos para stock y precio.")

        elif opcion == "2":
            id_p = input("ID del producto a eliminar: ")
            if mi_inventario.eliminar_producto(id_p):
                print("✨ Archivo actualizado tras eliminación.")

        elif opcion == "3":
            try:
                id_p = input("ID a actualizar: ")
                c = int(input("Nueva cantidad: "))
                p = float(input("Nuevo precio: "))
                if mi_inventario.actualizar_producto(id_p, c, p):
                    print("✨ Cambios guardados en inventario.txt.")
                else:
                    print("❌ No se pudo actualizar: ID no encontrado.")
            except ValueError:
                print("❌ Error: Datos inválidos.")

        elif opcion == "4":
            nombre = input("Nombre a buscar: ")
            resultados = mi_inventario.buscar_producto(nombre)
            for r in resultados:
                print(r)

        elif opcion == "5":
            print("\n--- INVENTARIO ACTUAL (Cargado de archivo) ---")
            mi_inventario.mostrar_todos()

        elif opcion == "6":
            print("💾 Guardando cambios finales y saliendo...")
            break
        else:
            print("Opción no válida.")


if __name__ == "__main__":
    ejecutar_menu()