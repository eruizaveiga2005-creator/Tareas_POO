# Definición de la clase Mascota


class Mascota:
    """Representa una mascota con sus datos básicos (abstracción)."""

    def __init__(self, nombre, especie, edad):
        # Atributos de cada objeto
        self.nombre = nombre
        self.especie = especie
        self.edad = edad

    def mostrar_informacion(self):
        """Muestra los datos de la mascota."""
        print(f"Nombre : {self.nombre}")
        print(f"Especie: {self.especie}")
        print(f"Edad   : {self.edad} año(s)")

    def hacer_sonido(self):
        """Muestra un sonido según la especie."""
        sonidos = {"perro": "¡Guau!", "gato": "¡Miau!", "pájaro": "¡Pío!"}
        sonido = sonidos.get(self.especie.lower(), "(sonido no registrado)")
        print(f"{self.nombre} dice: {sonido}")
