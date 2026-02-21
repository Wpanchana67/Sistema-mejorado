# servicios/inventario.py
from modelos.producto import Producto

class Inventario:
    def __init__(self):
        self.productos = []
        self.archivo = "inventario.txt"
        self.cargar_desde_archivo() # Carga automática al iniciar

    def guardar_en_archivo(self):
        """Guarda la lista de productos en el archivo de texto."""
        try:
            with open(self.archivo, "w") as f:
                for p in self.productos:
                    # Guardamos los datos separados por comas
                    linea = f"{p.get_id()},{p.get_nombre()},{p.get_cantidad()},{p.get_precio()}\n"
                    f.write(linea)
            print("💾 Datos sincronizados en el archivo correctamente.")
        except PermissionError:
            print("❌ Error: No tienes permisos para escribir en el archivo.")
        except Exception as e:
            print(f"❌ Error inesperado al guardar: {e}")

    def cargar_desde_archivo(self):
        """Lee el archivo al iniciar el programa."""
        try:
            with open(self.archivo, "r") as f:
                for linea in f:
                    datos = linea.strip().split(",")
                    if len(datos) == 4:
                        p = Producto(datos[0], datos[1], int(datos[2]), float(datos[3]))
                        self.productos.append(p)
            print("📂 Inventario cargado desde el archivo.")
        except FileNotFoundError:
            # Si no existe, lo creamos vacío
            print("⚠️ Archivo no encontrado. Se creará uno nuevo al añadir productos.")
            open(self.archivo, "w").close()
        except Exception as e:
            print(f"❌ Error al cargar archivo: {e}")

    def añadir_producto(self, producto):
        for p in self.productos:
            if str(p.get_id()) == str(producto.get_id()):
                print("❌ Error: ID repetido.")
                return False
        self.productos.append(producto)
        self.guardar_en_archivo() # Guardar cambio
        print("✅ Producto añadido al archivo.")
        return True

    def eliminar_producto(self, id_producto):
        for p in self.productos:
            if str(p.get_id()) == str(id_producto):
                self.productos.remove(p)
                self.guardar_en_archivo() # Guardar cambio
                return True
        print("❌ Producto no encontrado.")
        return False

    def actualizar_producto(self, id_producto, nueva_cant, nuevo_pre):
        for p in self.productos:
            if str(p.get_id()) == str(id_producto):
                p.set_cantidad(nueva_cant)
                p.set_precio(nuevo_pre)
                self.guardar_en_archivo() # Guardar cambio
                return True
        return False

    def mostrar_todos(self):
        if not self.productos: print("Inventario vacío.")
        for p in self.productos: print(p)