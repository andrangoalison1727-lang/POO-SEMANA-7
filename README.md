# Sistema de Gestión de Restaurante (restaurante_app)

**Estudiante:** Andrango Nieto Alison Dayana  
**Asignatura:** Programación Orientada a Objetos

---

## Descripción del sistema

Este proyecto corresponde a una mejora del sistema `restaurante_app` desarrollado anteriormente. En esta versión se aplicaron nuevos conceptos de Programación Orientada a Objetos en Python, como el uso de constructores, decoradores, encapsulamiento y una arquitectura modular organizada por capas.

El sistema permite gestionar las operaciones básicas de un restaurante mediante un menú interactivo ejecutado desde consola. La aplicación permite registrar productos y clientes utilizando información ingresada directamente por el usuario.

Para los productos se registran datos como nombre, precio y categoría. En el caso de los clientes se almacenan datos como nombre, correo electrónico y teléfono. Además, el sistema permite agregar, listar y buscar productos y clientes registrados.

A diferencia de trabajar con objetos creados directamente dentro del código, esta implementación permite crear objetos dinámicamente a partir de los datos ingresados mediante `input()`, logrando una aplicación más cercana al funcionamiento de un sistema real.

---

## Estructura del proyecto

```text
Repositorio GitHub
├── restaurante_app/
│   ├── modelos/
│   │   ├── __init__.py
│   │   ├── producto.py
│   │   └── cliente.py
│   │
│   ├── servicios/
│   │   ├── __init__.py
│   │   └── restaurante.py
│   │
│   └── main.py
│
└── README.md
```

La estructura del proyecto se encuentra organizada mediante una arquitectura modular.

La carpeta `modelos` contiene las clases principales del sistema:

- `producto.py`: contiene la clase `Producto`, encargada de representar los productos del restaurante.
- `cliente.py`: contiene la clase `Cliente`, encargada de almacenar la información de los clientes registrados.

La carpeta `servicios` contiene:

- `restaurante.py`: incluye la clase `Restaurante`, encargada de administrar las listas de productos y clientes, además de proporcionar métodos para agregar, listar y buscar información.

El archivo `main.py` es el punto de entrada del programa y contiene el menú interactivo que permite la interacción del usuario con el sistema.

---

## Uso del constructor en la clase Producto

La clase `Producto` utiliza el constructor tradicional `__init__()` para inicializar los atributos principales del objeto.

Este constructor recibe los datos ingresados por el usuario, como el nombre, precio y categoría del producto, permitiendo transformar la información obtenida desde consola en un objeto que posteriormente puede ser almacenado dentro del sistema.

---

## Uso de @property y @setter en la clase Producto

En la clase `Producto` se implementaron los decoradores `@property` y `@setter` para aplicar encapsulamiento y controlar el acceso a los atributos.

El decorador `@property` permite acceder a los valores de los atributos de manera controlada, mientras que `@setter` permite modificar dichos valores aplicando validaciones antes de almacenarlos.

Mediante estas validaciones se evita el ingreso de datos incorrectos, como nombres o categorías vacías y precios menores o iguales a cero, permitiendo mantener una mejor integridad de la información.

---

## Uso de @dataclass en la clase Cliente

La clase `Cliente` fue implementada utilizando el decorador `@dataclass` de Python.

Este decorador permite crear clases enfocadas en almacenar información de una forma más sencilla, generando automáticamente métodos como el constructor y facilitando la creación de objetos.

En esta clase se almacenan los datos principales del cliente:

- Nombre.
- Correo electrónico.
- Teléfono.

El uso de `@dataclass` permite mantener un código más limpio, organizado y fácil de administrar.

---

## Clase Restaurante como servicio

La clase `Restaurante` funciona como una capa de servicio encargada de administrar los registros del sistema.

Esta clase contiene listas para almacenar productos y clientes, además de métodos para gestionar la información:

### Productos:
- Registrar productos.
- Listar productos.
- Buscar productos por nombre.

### Clientes:
- Registrar clientes.
- Listar clientes.
- Buscar clientes por nombre.

De esta manera, los objetos creados mediante los constructores pueden ser almacenados y consultados dentro de la aplicación.

---

## Menú interactivo

El archivo `main.py` contiene el menú interactivo del sistema, permitiendo al usuario realizar diferentes acciones mediante opciones seleccionadas desde consola.

```text
========================================
      SISTEMA DE RESTAURANTE
========================================
1. Registrar Producto
2. Listar Productos
3. Buscar Producto
----------------------------------------
4. Registrar Cliente
5. Listar Clientes
6. Buscar Cliente
----------------------------------------
7. Salir
```

Cada opción del menú ejecuta una función específica para registrar, listar o buscar información dentro del sistema.

El programa permanece ejecutándose hasta que el usuario selecciona la opción de salir.

---

## Reflexión

La creación de objetos a partir de datos ingresados por el usuario permite desarrollar aplicaciones más dinámicas, ya que la información no depende únicamente de valores definidos dentro del código.

Además, la aplicación de constructores, decoradores, encapsulamiento y una estructura modular permite crear programas más organizados, fáciles de comprender y mantener.

Este proyecto permitió comprender la importancia de la Programación Orientada a Objetos, ya que estos conceptos ayudan a desarrollar sistemas más cercanos a aplicaciones reales, donde los datos pueden ser ingresados, almacenados y gestionados de manera eficiente.