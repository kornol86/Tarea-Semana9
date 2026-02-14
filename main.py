from modelos.producto import Producto
from servicios.inventario import Inventario

def ejecutar_menu():
    mi_inventario = Inventario()
    
    while True:
        print("\n--- 🛒 TIENDA EL DUENDE 🛒 ---")

        print("BIENVENIDO QUE DESEA HACER HOY?")
        print("----------------------------------")
        print("1. ➕ Añadir producto")
        print("2. 🗑️ Eliminar producto")
        print("3. 📝 Actualizar producto")
        print("4. 🔍 Buscar producto")
        print("5. 📋 Listar inventario")
        print("6. 🚪 Salir")
        
        opcion = input("\n👉 Seleccione una opción: ")

        if opcion == "1":
            try:
                id_p = int(input("Ingrese ID único: "))
                nom = input("Nombre del producto: ")
                can = int(input("Cantidad inicial: "))
                pre = float(input("Precio unitario: "))
                nuevo = Producto(id_p, nom, can, pre)
                mi_inventario.añadir_producto(nuevo)
            except ValueError:
                print("⚠️ Error: Ingrese valores numéricos válidos.")

        elif opcion == "2":
            try:
                id_p = int(input("ID del producto a eliminar: "))
                mi_inventario.eliminar_producto(id_p)
            except ValueError:
                print("⚠️ ID inválido.")

        elif opcion == "3":
            try:
                id_p = int(input("ID del producto a modificar: "))
                print("(Deje en blanco si no desea cambiar el valor)")
                c_str = input("Nueva cantidad: ")
                p_str = input("Nuevo precio: ")
                
                can = int(c_str) if c_str else None
                pre = float(p_str) if p_str else None
                mi_inventario.actualizar_producto(id_p, can, pre)
            except ValueError:
                print("⚠️ Datos de actualización incorrectos.")

        elif opcion == "4":
            nom = input("Nombre a buscar: ")
            resultados = mi_inventario.buscar_por_nombre(nom)
            if resultados:
                print(f"\n🔎 Resultados para '{nom}':")
                for r in resultados: print(r)
            else:
                print("🤷 No hay coincidencias.")

        elif opcion == "5":
            todos = mi_inventario.listar_todo()
            if todos:
                print("\n📋 INVENTARIO ACTUAL:")
                for p in todos: print(p)
            else:
                print("📂 El inventario está vacío.")

        elif opcion == "6":
            print("👋 ¡Gracias por usar el sistema! VUELVA PRONTO Saliendo...")
            break
        else:
            print("🚫 Opción no válida, vuelva a intentar")

if __name__ == "__main__":
    ejecutar_menu()