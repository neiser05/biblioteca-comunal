# Sistema de Biblioteca Comunal

## Estructura del proyecto

```text
Biblioteca_Comunal/
├── datos/
│   └── README.txt
├── logica_negocio/
│   ├── __init__.py
│   └── README.txt
├── presentacion/
│   ├── __init__.py
│   └── README.txt
├── main.py
└── README.md
```

## Descripción

Proyecto de gestión de una biblioteca basado exclusivamente en el código
proporcionado. Permite administrar libros y socios, realizar préstamos y
devoluciones, calcular multas por retraso, consultar movimientos y ordenar
libros mediante los métodos burbuja y selección.

## Requisitos

- Python 3
- No requiere instalar bibliotecas externas.

## Ejecución

Desde una terminal, ingresar a la carpeta `Biblioteca_Comunal` y ejecutar:

```bash
python main.py
```

## Archivos de datos

El programa utiliza los nombres `libros.txt`, `socios.txt` y
`movimientos.txt`. Según el código original, se guardan en el directorio
actual desde el que se ejecuta `main.py`. Se generan o actualizan durante
el uso del sistema.

## Nota sobre la conservación del código

El contenido original se mantiene íntegro en `main.py`. La organización en
carpetas documenta las áreas de datos, lógica de negocio y presentación sin
inventar funciones ni modificar el funcionamiento del programa. La
presentación existente es por consola, no gráfica.
