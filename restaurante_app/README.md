# Sistema Básico de Gestión de Restaurante (`restaurante_app`)

**Autor:** Emily Ruiz  
**Asignatura:** Programación Orientada a Objetos (Semana 4)

## Descripción del sistema
Proyecto modular en Python que modela entidades básicas de un restaurante (`Producto` y `Cliente`) y centraliza las operaciones de registro y consulta en la clase `Restaurante`, ejecutándose desde `main.py`.

## Estructura del proyecto
- `restaurante_app/modelos/producto.py`: define la clase `Producto`.
- `restaurante_app/modelos/cliente.py`: define la clase `Cliente`.
- `restaurante_app/servicios/restaurante.py`: define la clase `Restaurante` para gestionar colecciones.
- `restaurante_app/main.py`: punto de entrada que instancia objetos y demuestra el funcionamiento.

## Cómo ejecutar
Desde la carpeta `restaurante_app`:
```bash
python main.py
