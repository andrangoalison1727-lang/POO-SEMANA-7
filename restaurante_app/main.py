from modelos.producto import Producto
from modelos.cliente import Cliente
from servicios.restaurante import Restaurante

def mostrar_menu():
    print("\n" + "=" * 40)
    print("      SISTEMA DE RESTAURANTE")
    print("=" * 40)
    print("1. Registrar Producto")
    print("2. Listar Productos")
    print("3. Buscar Producto")
    print("-" * 40)
    print("4. Registrar Cliente")
    print("5. Listar Clientes")
    print("6. Buscar Cliente")
    print("-" * 40)
    print("7. Salir")

    #1. Funciones para registrar, listar y buscar productos 
def registrar_producto(restaurante: Restaurante):
    print("\nRegistrar Producto")
    nombre = input("Nombre del producto: ")
    precio = float(input("Precio del producto: "))
    categoria = input("Categoría del producto: ")

    producto = Producto(nombre, precio, categoria)

    restaurante.agregar_producto(producto)
    print("\nProducto registrado correctamente.")

def listar_productos(restaurante: Restaurante):
    print("\nLista de Productos")
    productos = restaurante.listar_productos()
    if not productos:
        print("No existen productos registrados.")
    else:
        for producto in productos:
            print(producto.mostrar_informacion())

def buscar_producto(restaurante: Restaurante):
    print("\nBuscar Producto")
    nombre_producto = input("Ingrese el nombre del producto que desea buscar: ")
    producto = restaurante.buscar_producto(nombre_producto)
    if producto:
        print("\nProducto encontrado:")
        print(producto.mostrar_informacion())
    else:
        print("\nProducto no encontrado.")
    
    #2. Funciones para registrar, listar y buscar clientes

def registrar_cliente(restaurante: Restaurante):
    print("\nRegistrar Cliente")
    nombre = input("Nombre del cliente: ")
    email = input("Email del cliente: ")
    telefono = input("Teléfono del cliente: ")

    cliente = Cliente(nombre, email, telefono)

    restaurante.agregar_cliente(cliente)
    print("\nCliente registrado correctamente.")

def listar_clientes(restaurante: Restaurante):
    print("\nLista de Clientes")
    clientes = restaurante.listar_clientes()
    if not clientes:
        print("El cliente no se encuentra registrado.")
    else:
        for cliente in clientes:
            print(cliente.mostrar_informacion())

def buscar_cliente(restaurante: Restaurante):
    print("\nBuscar Cliente")
    nombre_cliente = input("Ingrese el nombre del cliente que desea buscar: ")
    cliente = restaurante.buscar_cliente(nombre_cliente)
    if cliente:
        print("\nCliente encontrado:")
        print(cliente.mostrar_informacion())
    else:
        print("\nCliente no encontrado.")

    #3. Función principal para ejecutar el programa
def main():
    restaurante = Restaurante()

    while True:
        mostrar_menu()
        opcion = input("\nSeleccione una opcion: ")
        
        if opcion == "1":
            registrar_producto(restaurante)
        elif opcion == "2":
            listar_productos(restaurante)
        elif opcion == "3":
            buscar_producto(restaurante)
        elif opcion == "4":
            registrar_cliente(restaurante)
        elif opcion == "5":
            listar_clientes(restaurante)
        elif opcion == "6":
            buscar_cliente(restaurante)
        elif opcion == "7":
            print("\nSesión finalizada. ¡Buen día!")
            break
        else:
            print("\nLo siento, esa opción no está disponible. Por favor, intente de nuevo.")
        
if __name__ == "__main__":
    main()