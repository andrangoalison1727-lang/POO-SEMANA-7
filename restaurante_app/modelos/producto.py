class Producto:
    def __init__(self, nombre: str, precio: float, categoria: str):
        self.nombre = nombre
        self.precio = precio
        self.categoria = categoria
    # 1. Uso de decoradores para implementar propiedades y validaciones en la clase Producto
    @property
    def precio(self) -> float:
        return self._precio

    @precio.setter
    def precio(self, value: float):
        if value <= 0:
            raise ValueError("El precio debe ser mayor que cero.")
        self._precio = value

    @property
    def nombre(self) -> str:
        return self._nombre

    @nombre.setter
    def nombre(self, value: str):
        if not value:
            raise ValueError("El nombre no puede estar vacío.")
        self._nombre = value

    @property
    def categoria(self) -> str:
        return self._categoria

    @categoria.setter
    def categoria(self, value: str):
        if not value:
            raise ValueError("La categoría no puede estar vacía.")
        self._categoria = value
    # 2. Uso del método mostrar_informacion para la clase Producto
    def mostrar_informacion(self) -> str:
        return (f"Producto: {self.nombre}, Precio: ${self.precio:.2f}, Categoría: {self.categoria}")