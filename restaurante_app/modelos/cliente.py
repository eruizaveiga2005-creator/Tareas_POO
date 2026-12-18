class Cliente:
    """Representa a un cliente que realiza o consume pedidos en el restaurante."""

    def __init__(self, cedula: str, nombre: str, telefono: str):
        self.cedula = cedula
        self.nombre = nombre
        self.telefono = telefono

    def __str__(self) -> str:
        return f"{self.nombre} (ID: {self.cedula} | Tel: {self.telefono})"
