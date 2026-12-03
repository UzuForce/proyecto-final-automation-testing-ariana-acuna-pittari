"""Configuración central del framework (URLs, tiempos de espera y rutas)."""
import os

# URLs de los sistemas bajo prueba
BASE_URL_UI = "https://www.saucedemo.com/"
BASE_URL_API = "https://jsonplaceholder.typicode.com"

# Tiempos de espera (segundos)
TIMEOUT_UI = 10
TIMEOUT_API = 15

# Rutas del proyecto
RAIZ_PROYECTO = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))
CARPETA_DATOS = os.path.join(RAIZ_PROYECTO, "datos")
CARPETA_REPORTES = os.path.join(RAIZ_PROYECTO, "reports")
CARPETA_CAPTURAS = os.path.join(CARPETA_REPORTES, "screenshots")

# Ejecución sin ventana (HEADLESS=1), útil en CI
HEADLESS = os.environ.get("HEADLESS") == "1"
