from dataclasses import dataclass
    #1. Uso de la anotación @dataclass
@dataclass
class Cliente:
    nombre: str
    email: str
    telefono: str
    #2. Uso del método mostrar_informacion para la clase Cliente
    def mostrar_informacion(self) -> str:
        return (f"Cliente: {self.nombre}, Email: {self.email}, Teléfono: {self.telefono}")