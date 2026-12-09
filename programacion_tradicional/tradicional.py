# Sistema de gestión de mascotas - Programación Tradicional
# Usa solo variables y funciones (sin clases ni objetos)


def registrar_mascota():
    """Pide los datos por teclado y los devuelve."""
    print("=== Registro de mascota ===")
    nombre = input("Nombre: ").strip()
    especie = input("Especie: ").strip()

    # Se repite la pregunta hasta que la edad sea un número entero
    edad = input("Edad (años): ").strip()
    while not edad.isdecimal():
        print("Ingrese un número entero, por ejemplo 3.")
        edad = input("Edad (años): ").strip()

    return nombre, especie, int(edad)


def mostrar_informacion(nombre, especie, edad):
    """Muestra la información registrada de forma organizada."""
    print("\n=== Información de la mascota ===")
    print(f"Nombre : {nombre}")
    print(f"Especie: {especie}")
    print(f"Edad   : {edad} año(s)")


# Programa principal
nombre, especie, edad = registrar_mascota()
mostrar_informacion(nombre, especie, edad)
