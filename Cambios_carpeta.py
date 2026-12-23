import os
import time

# Vigila la carpeta donde está este programa
carpeta = os.path.dirname(os.path.abspath(__file__))
archivos_anteriores = set()

def cambio():
    global archivos_anteriores

    archivos = os.listdir(carpeta)
    archivos_actuales = set(archivos)

    nuevo = archivos_actuales - archivos_anteriores
    eliminados = archivos_anteriores - archivos_actuales

    for archivo in nuevo:
        print("Nuevo archivo detectado:", archivo)
    for archivo in eliminados:
        print("Archivo eliminado:", archivo)

    archivos_anteriores = archivos_actuales

while True:
    try:
        cambio()
    except Exception as e:
        print("Error: ", e)

    time.sleep(5)

