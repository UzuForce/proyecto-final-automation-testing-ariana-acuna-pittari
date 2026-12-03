"""Lectura de datos de prueba desde archivos externos (JSON y CSV)."""
import csv
import json
import os

from utils.config import CARPETA_DATOS


def cargar_json(nombre_archivo):
    """Devuelve el contenido de datos/<nombre_archivo> como objeto Python."""
    ruta = os.path.join(CARPETA_DATOS, nombre_archivo)
    with open(ruta, encoding="utf-8") as archivo:
        return json.load(archivo)


def cargar_csv(nombre_archivo):
    """Devuelve las filas de datos/<nombre_archivo> como lista de diccionarios."""
    ruta = os.path.join(CARPETA_DATOS, nombre_archivo)
    with open(ruta, encoding="utf-8", newline="") as archivo:
        return list(csv.DictReader(archivo))
