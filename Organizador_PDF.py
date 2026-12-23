import os
import shutil
import time

try:
    # Rutas propias, en un archivo que no se sube a GitHub
    from rutas_locales import carpeta_origen, carpeta_final
except ImportError:
    carpeta_origen = os.path.join(os.path.expanduser("~"), "Downloads")
    carpeta_final = os.path.join(os.path.expanduser("~"), "Documents", "Pdfs")

def mover():
    if not os.path.exists(carpeta_final):
        os.makedirs(carpeta_final)

    archivos = os.listdir(carpeta_origen)

    for archivo in archivos:
        if archivo.lower().endswith(".pdf"):
            ruta_origen = os.path.join(carpeta_origen, archivo)
            ruta_final = os.path.join(carpeta_final, archivo)

            shutil.move(ruta_origen, ruta_final)
            print(f"Movido: {archivo}")

while True:
    try:
        mover()
    except Exception as e:
        print("Error: ", e)

    time.sleep(5)
