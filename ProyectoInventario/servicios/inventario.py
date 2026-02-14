from modelos.producto import Producto

class Inventario:
    def __init__(self):
        self.productos = []

    def añadir_producto(self, producto):
        for p in self.productos:
            if p.get_id() == producto.get_id():
                print("❌ Error: Ya existe ese ID.")
                return False
        self.productos.append(producto)
        print("✅ Producto añadido.")
        return True

    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if p.get_id() == id_producto:
                self.productos.remove(p)
                print("✅ Producto eliminado.")
                return True
        print("❌ No se encontró el ID.")
        return False

    def actualizar_producto(self, id_producto, nueva_cant, nuevo_pre):
        for p in self.productos:
            if p.get_id() == id_producto:
                p.set_cantidad(nueva_cant)
                p.set_precio(nuevo_pre)
                print("✅ Actualizado.")
                return True
        print("❌ No encontrado.")
        return False

    def buscar_producto(self, nombre):
        encontrados = [p for p in self.productos if nombre.lower() in p.get_nombre().lower()]
        return encontrados

    def mostrar_todos(self):
        if not self.productos:
            print("Inventario vacío.")
        for p in self.productos:
            print(p)