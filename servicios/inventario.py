import os
from modelos.producto import Producto

class Inventario:
    def __init__(self):
        # Una lista de productos como estructura principal [cite: 3]
        self.productos = []
        self.archivo_txt = "productos.txt"
        self.cargar_desde_archivo()

    def guardar_en_archivo(self):
        """Escribe todos los productos en el archivo de texto 💾"""
        try:
            with open(self.archivo_txt, "w", encoding="utf-8") as f:
                for p in self.productos:
                    # Guardamos los atributos: ID, Nombre, Cantidad, Precio [cite: 2]
                    f.write(f"{p.id}|{p.nombre}|{p.cantidad}|{p.precio}\n")
            print("💾 ¡Datos guardados en productos.txt con éxito!")
        except Exception as e:
            print(f"❌ Error al guardar el archivo: {e}")

    def cargar_desde_archivo(self):
        """Lee el archivo de texto y restaura los objetos Producto al iniciar 📂"""
        if not os.path.exists(self.archivo_txt):
            return

        try:
            with open(self.archivo_txt, "r", encoding="utf-8") as f:
                for linea in f:
                    partes = linea.strip().split("|")
                    if len(partes) == 4:
                        id_p = int(partes[0])
                        nom = partes[1]
                        cant = int(partes[2])
                        prec = float(partes[3])
                        # Reconstruimos el objeto usando el constructor [cite: 2]
                        self.productos.append(Producto(id_p, nom, cant, prec))
            print(f"📦 Se han cargado {len(self.productos)} productos desde el archivo.")
        except Exception as e:
            print(f"⚠️ Error al cargar los datos: {e}")

    def añadir_producto(self, producto):
        # Validar que el ID no esté repetido [cite: 4]
        if any(p.id == producto.id for p in self.productos):
            print("❌ Error: El ID ya existe.")
            return False
        
        self.productos.append(producto)
        self.guardar_en_archivo() # Guardado automático
        print("✅ Producto añadido y registrado en el archivo.")
        return True

    def eliminar_producto(self, id_buscar):
        # Eliminar producto por ID [cite: 4]
        inicial = len(self.productos)
        self.productos = [p for p in self.productos if p.id != id_buscar]
        
        if len(self.productos) < inicial:
            self.guardar_en_archivo()
            print(f"🗑️ Producto con ID {id_buscar} eliminado del archivo.")
            return True
        print("⚠️ No se encontró el ID.")
        return False

    def actualizar_producto(self, id_buscar, n_cant=None, n_prec=None):
        # Actualizar cantidad o precio por ID [cite: 5]
        for p in self.productos:
            if p.id == id_buscar:
                if n_cant is not None: p.cantidad = n_cant
                if n_prec is not None: p.precio = n_prec
                self.guardar_en_archivo()
                print("🔄 Información actualizada en el archivo de texto.")
                return True
        return False

    def buscar_por_nombre(self, nombre):
        # Buscar permitiendo coincidencias parciales [cite: 5]
        return [p for p in self.productos if nombre.lower() in p.nombre.lower()]

    def listar_todo(self):
        # Mostrar todos los productos registrados [cite: 6]
        return self.productos