from modelos.cliente import Cliente
from modelos.producto import Producto


class Restaurante:
    """Gestiona el catálogo de productos y el registro de clientes del sistema."""

    def __init__(self, nombre: str):
        self.nombre = nombre
        self.productos: list[Producto] = []
        self.clientes: list[Cliente] = []

    def agregar_producto(self, producto: Producto) -> None:
        """Registra un nuevo producto en el menú del restaurante."""
        self.productos.append(producto)

    def agregar_cliente(self, cliente: Cliente) -> None:
        """Registra un nuevo cliente en el sistema."""
        self.clientes.append(cliente)

    def buscar_producto(self, codigo: str) -> Producto | None:
        """Busca un producto por su código."""
        for producto in self.productos:
            if producto.codigo == codigo:
                return producto
        return None

    def listar_productos(self) -> None:
        """Muestra en consola todos los productos registrados."""
        print(f"\n--- Menú de {self.nombre} ---")
        if not self.productos:
            print("No hay productos registrados.")
            return
        for producto in self.productos:
            print(f"  - {producto}")

    def listar_clientes(self) -> None:
        """Muestra en consola todos los clientes registrados."""
        print(f"\n--- Clientes registrados en {self.nombre} ---")
        if not self.clientes:
            print("No hay clientes registrados.")
            return
        for cliente in self.clientes:
            print(f"  - {cliente}")
