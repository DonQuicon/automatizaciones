# Automatizaciones en Python

Pequeños programas que automatizan tareas con archivos y carpetas. Solo usan la biblioteca estándar de Python 3, así que no hay que instalar nada más.

| Programa | Qué hace |
|---|---|
| `Organizador_PDF.py` | Cada 5 segundos mueve los PDF de una carpeta a otra |
| `Cambios_carpeta.py` | Cada 5 segundos avisa de los archivos nuevos o eliminados en su carpeta |
| `File_Log.py` | Vigila un archivo de texto y anota en `log.txt` cada línea añadida, modificada o eliminada |
| `Search_log.py` | Usa `log.txt` para devolver las líneas del archivo a una fecha y hora anteriores |

Los tres primeros siguen funcionando hasta que se paran con `Ctrl + C`. `Search_log.py` se ejecuta una vez, cuando se necesita.

## Organizador de PDF

```bash
python Organizador_PDF.py
```

**Atención:** mueve los archivos nada más arrancar. Por defecto pasa los PDF de `Downloads` a `Documents/Pdfs`, dentro de la carpeta del usuario.

Para usar otras carpetas, crea un archivo `rutas_locales.py` junto al programa:

```python
carpeta_origen = r"C:\ruta\de\origen"
carpeta_final = r"C:\ruta\de\destino"
```

## Registro y restauración de un archivo

1. Ejecuta `python File_Log.py` e indica el archivo de texto que quieres vigilar.
2. Edita y guarda el archivo: los cambios quedan anotados en `log.txt`.
3. Para volver atrás, ejecuta `python Search_log.py` e indica el archivo, la fecha (`DD-MM-AAAA`) y la hora (`HH:MM:SS`).

Antes de cambiar nada, `Search_log.py` guarda una copia del archivo en `save.txt`.

Limitaciones: el registro separa los campos con `;`, así que no admite líneas que contengan ese carácter. Al restaurar se recupera el texto de las líneas, pero las que se añadieron después quedan vacías en vez de desaparecer.

## Autor

José Enrique Castillo Goñi, [DonQuicon](https://github.com/DonQuicon)
