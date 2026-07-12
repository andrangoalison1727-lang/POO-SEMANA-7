from modelos.producto import Producto
from modelos.cliente import Cliente

class Restaurante:
    def __init__(self):
        self.productos = []
        self.clientes = []
    #1. Implementación de métodos para agregar, listar y buscar productos 
    def agregar_producto(self, producto: Producto):
        self.productos.append(producto)

    def listar_productos(self):
        return self.productos
    
    def buscar_producto(self, nombre: str):
        for producto in self.productos:
            if producto.nombre == nombre:
                return producto
        return None
    #2. Implementación de métodos para agregar, listar y buscar clientes
    def agregar_cliente(self, cliente: Cliente):
        self.clientes.append(cliente)

    def listar_clientes(self):
        return self.clientes
    
    def buscar_cliente(self, nombre: str):
        for cliente in self.clientes:
            if cliente.nombre == nombre:
                return cliente
        return None
    



