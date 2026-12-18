from modelos.cliente import Cliente
from modelos.producto import Producto
from servicios.restaurante import Restaurante


def main() -> None:
    # Crear instancia del servicio principal
    restaurante = Restaurante("Sabores de la Casa")

    # Crear objetos de modelo (productos)
    p1 = Producto("P01", "Arroz con pollo", 5.50)
    p2 = Producto("P02", "Jugo de maracuyá", 1.75)
    p3 = Producto("P03", "Encebollado", 4.50, disponible=False)

    # Registrar productos en el restaurante
    restaurante.agregar_producto(p1)
    restaurante.agregar_producto(p2)
    restaurante.agregar_producto(p3)

    # Crear objetos de modelo (clientes)
    c1 = Cliente("1600123456", "Emily Ruiz", "0991112233")
    c2 = Cliente("1600654321", "Luis Espin", "0984445566")

    # Registrar clientes en el restaurante
    restaurante.agregar_cliente(c1)
    restaurante.agregar_cliente(c2)

    # Demostración de métodos y actualización de estado
    restaurante.listar_productos()
    p3.cambiar_disponibilidad(True)
    print("\nSe actualizó la disponibilidad de P03:")
    print(f"  {restaurante.buscar_producto('P03')}")

    restaurante.listar_clientes()


if __name__ == "__main__":
    main()
