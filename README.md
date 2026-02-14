# 📦 Sistema de Gestión de Inventarios

Este proyecto es una aplicación de consola desarrollada en **Python** para gestionar el inventario de una tienda. Permite realizar operaciones CRUD (Crear, Leer, Actualizar, Eliminar) aplicando los fundamentos de la **Programación Orientada a Objetos (POO)**.

## 🚀 Funcionalidades
* **Añadir productos:** Registro de nuevos artículos con ID único.
* **Eliminar productos:** Remoción de artículos mediante su identificador.
* **Actualizar:** Modificación de stock y precios de productos existentes.
* **Buscar:** Localización de productos por coincidencia de nombre.
* **Listar:** Visualización completa de todos los productos en stock.

## 🛠️ Estructura del Proyecto
Siguiendo los requisitos de modularización, el sistema se organiza de la siguiente manera:

* `modelos/`: Contiene la clase `Producto` (Entidad principal con encapsulamiento).
* `servicios/`: Contiene la clase `Inventario` (Lógica de negocio y gestión de datos).
* `main.py`: Punto de entrada del programa e interfaz de usuario.

