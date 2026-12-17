# Sistema de Inventario de Equipos

Programa en consola desarrollado en Python con Programación Orientada a Objetos (POO). Permite administrar el inventario de equipos tecnológicos (computadoras, laptops, routers, switches, etc.): registrarlos, consultarlos, modificarlos, eliminarlos y guardar la información en un archivo CSV.

Proyecto final del curso de programación — Universidad del Istmo.

## Integrantes

- Esteban Gutierrez
- Derek Benitez
- Alexandra Rojas

## Requisitos

- Python 3.8 o superior
- No requiere instalar librerías externas

## Cómo ejecutar el programa

1. Descarga o clona este repositorio y deja todos los archivos en la misma carpeta.
2. Abre una terminal en esa carpeta.
3. Ejecuta:

```
python main.py
```

En algunos sistemas el comando es `python3 main.py`.

Si el archivo `inventory.csv` no existe, el programa lo crea automáticamente al guardar. Si ya existe, carga los datos guardados al iniciar.

## Estructura del proyecto

| Archivo | Descripción |
|---|---|
| `main.py` | Archivo principal. Contiene el menú y coordina las operaciones usando los objetos de las clases. |
| `equipment.py` | Clase `Equipment`: representa un equipo (código, nombre, categoría, precio y cantidad) y sus operaciones. |
| `inventory.py` | Clase `Inventory`: administra la colección de equipos (registrar, buscar, actualizar, eliminar, resumen, guardar y cargar). |
| `inventory.csv` | Archivo de datos donde se almacena el inventario. |

## Clases

### Equipment

Representa un equipo individual.

- **Atributos:** `code`, `name`, `category`, `price`, `quantity`
- **Métodos:** agregar unidades, retirar unidades, mostrar información, calcular el valor del equipo y convertirlo a una línea para guardarlo en el archivo.

### Inventory

Administra todos los equipos registrados.

- **Atributos:** diccionario de equipos y nombre del archivo de datos.
- **Métodos:** registrar, buscar por código, actualizar, eliminar, mostrar todos, generar resumen, guardar en archivo y cargar desde archivo.

## Funcionalidades del menú

1. Registrar equipo
2. Buscar equipo por código
3. Actualizar equipo
4. Eliminar equipo
5. Mostrar inventario completo
6. Ver resumen (cantidad total de equipos y valor total)
7. Guardar inventario
8. Salir

> Las opciones pueden variar según la versión final del proyecto.

## Validaciones

- No se aceptan códigos repetidos.
- Los precios y cantidades deben ser números válidos y no negativos.
- No se puede retirar más unidades de las disponibles.
- Si el usuario ingresa una opción incorrecta, el programa lo indica y vuelve a mostrar el menú.

## Ejemplo de uso

```
INVENTORY SYSTEM

1. Register equipment
2. Search equipment
...

Select an option: 1
Code: PC001
Name: Laptop Dell
Category: Laptop
Price: 650.00
Quantity: 5
Equipment registered.
```

## Estado del proyecto

En desarrollo.
