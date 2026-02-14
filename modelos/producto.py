class Producto:
    def __init__(self, id_producto, nombre, cantidad, precio):
        # Atributos privados 
        self.__id = id_producto
        self.__nombre = nombre
        self.__cantidad = cantidad
        self.__precio = precio

    # Getters y Setters requeridos 
    @property
    def id(self): return self.__id

    @property
    def nombre(self): return self.__nombre

    @property
    def cantidad(self): return self.__cantidad
    
    @cantidad.setter
    def cantidad(self, valor): self.__cantidad = valor

    @property
    def precio(self): return self.__precio
    
    @precio.setter
    def precio(self, valor): self.__precio = valor

    def __str__(self):
        return f"🆔 ID: {self.__id} | 📦 {self.__nombre} | 🔢 Stock: {self.__cantidad} | 💰 Precio: ${self.__precio:.2f}"