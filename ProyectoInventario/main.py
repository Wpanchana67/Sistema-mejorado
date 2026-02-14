from modelos.producto import Producto
from servicios.inventario import Inventario


def ejecutar():
    inv = Inventario()

    while True:
        print("\n--- MENÚ DE INVENTARIO ---")
        print("1. Añadir | 2. Eliminar | 3. Actualizar | 4. Buscar | 5. Listar | 6. Salir")
        op = input("Selecciona: ")

        if op == "1":
            id_p = input("ID: ")
            nom = input("Nombre: ")
            can = int(input("Cant: "))
            pre = float(input("Precio: "))
            inv.añadir_producto(Producto(id_p, nom, can, pre))

        elif op == "2":
            inv.eliminar_producto(input("ID a borrar: "))

        elif op == "3":
            id_p = input("ID a editar: ")
            c = int(input("Nueva cantidad: "))
            p = float(input("Nuevo precio: "))
            inv.actualizar_producto(id_p, c, p)

        elif op == "4":
            res = inv.buscar_producto(input("Nombre: "))
            for r in res: print(r)

        elif op == "5":
            inv.mostrar_todos()

        elif op == "6":
            break


if __name__ == "__main__":
    ejecutar()