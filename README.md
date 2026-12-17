# Sistema de Inventario de Equipos

Proyecto final de Python (Programación Orientada a Objetos).

## Integrantes

- Estaban Gutierrez
- Derek Benitez
- Alexandra Roja

## Descripción

Programa de consola para administrar un inventario de equipos. Permite registrar, consultar, buscar, modificar y eliminar equipos, generar un resumen de cantidades y guardar la información en un archivo CSV para recuperarla la próxima vez que se ejecute.

## Estructura del proyecto

| Archivo | Descripción |
|---|---|
| `main.py` | Menú principal, lectura y validación de entradas. Punto de entrada del programa. |
| `inventory.py` | Clase `Inventory`: maneja el diccionario de equipos, el resumen y el guardado/carga en CSV. |
| `equipment.py` | Clase `Equipment`: representa un equipo (ID, marca, modelo, cantidad). |
| `inventory.csv` | Archivo de datos. Se crea automáticamente al registrar el primer equipo. |

## Cómo ejecutar

Requiere Python 3.8 o superior y no necesita librerías externas.

```bash
python main.py
```

## Menú de opciones

1. **Registrar equipo**: pide ID, marca, modelo y cantidad.
2. **Ver inventario**: muestra todos los equipos registrados.
3. **Buscar equipo por ID**
4. **Editar equipo**: modifica marca, modelo y cantidad de un ID existente.
5. **Eliminar equipo**
6. **Ver resumen**: total de registros, total de unidades, cantidad máxima y mínima.
7. **Salir**: guarda los datos y cierra el programa.

## Persistencia de datos

- Los datos se guardan en `inventory.csv` (columnas: `equipment_id, brand, model, quantity`).
- Se cargan automáticamente al iniciar el programa.
- Se guardan después de cada registro, edición o eliminación, y también al salir.
- Si el archivo no existe, el programa inicia con el inventario vacío.
- Si el CSV tiene filas inválidas (cantidad no numérica o negativa, columnas incorrectas o ID repetido), se omiten y se muestra un aviso.

## Validaciones

- Los campos de texto no pueden estar vacíos.
- El ID solo acepta letras, números, `-` y `_` (sin espacios) y se guarda en mayúsculas.
- No se permiten IDs duplicados.
- La cantidad debe ser un número entero mayor o igual a 0.
- Las opciones del menú deben ser números válidos.
- Los errores al leer o escribir el archivo se manejan sin cerrar el programa.

## Conceptos de Python utilizados

Variables, condicionales, ciclos, diccionarios, listas, clases y objetos, manejo de excepciones y manejo de archivos con el módulo `csv`.
