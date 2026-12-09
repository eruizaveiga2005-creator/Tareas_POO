# Tarea Semana 3: Comparación entre Programación Tradicional y Programación Orientada a Objetos

**Estudiante:** (EMILY JALITZA RUIZ AVEIGA)
**Asignatura:** Programación Orientada a Objetos

## Descripción
Sistema pequeño de gestión de mascotas (nombre, especie y edad), resuelto en Python con dos enfoques.

## Estructura
```
├── programacion_tradicional/
│   └── tradicional.py
├── programacion_poo/
│   ├── main.py
│   └── mascota.py
└── README.md
```

## Cómo ejecutar
```
python programacion_tradicional/tradicional.py
python programacion_poo/main.py
```

## Comparación

| Aspecto | Tradicional | POO |
|---|---|---|
| Organización | Funciones y variables en un archivo | Clase `Mascota` y programa principal separados |
| Datos | Variables sueltas que se pasan a las funciones | Atributos dentro de cada objeto |
| Comportamiento | Funciones independientes | Métodos de la clase |
| Varias mascotas | Hay que manejar más variables o listas | Se crea un objeto por mascota |
| Datos de entrada | Por teclado | Definidos al crear los objetos en `main.py` |

## Reflexión
La programación tradicional es directa y sirve para problemas pequeños. La POO agrupa los datos y el comportamiento en un mismo lugar, lo que facilita reutilizar y ampliar el código. La abstracción se observa en que la clase `Mascota` toma solo las características relevantes para el problema.
