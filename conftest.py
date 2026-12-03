"""Configuración global de pytest: fixtures, capturas ante fallos y datos del reporte HTML."""
import logging
import os
import re
from datetime import datetime

import pytest
from selenium import webdriver

from pages.login_page import LoginPage
from utils.api_client import ApiClient
from utils.config import CARPETA_CAPTURAS, CARPETA_REPORTES, HEADLESS

logger = logging.getLogger("framework")


# ---------------------------------------------------------------- Fixtures UI
@pytest.fixture
def driver(request):
    """Abre un Chrome nuevo por test para que las pruebas sean independientes."""
    opciones = webdriver.ChromeOptions()
    if HEADLESS:
        opciones.add_argument("--headless=new")
        opciones.add_argument("--no-sandbox")
        opciones.add_argument("--disable-dev-shm-usage")
    opciones.add_argument("--window-size=1920,1080")
    # Evita el popup de "contraseña filtrada" de Chrome que tapa la página
    opciones.add_experimental_option(
        "prefs", {"credentials_enable_service": False, "profile.password_manager_leak_detection": False}
    )

    logger.info("Iniciando navegador para %s", request.node.name)
    drv = webdriver.Chrome(options=opciones)
    request.node.driver = drv  # lo usa el hook de capturas
    yield drv
    logger.info("Cerrando navegador de %s", request.node.name)
    drv.quit()


@pytest.fixture
def login_page(driver):
    return LoginPage(driver).abrir()


@pytest.fixture
def inventario(login_page):
    """Sesión iniciada con standard_user: devuelve la InventoryPage."""
    return login_page.login_exitoso("standard_user", "secret_sauce")


# --------------------------------------------------------------- Fixtures API
@pytest.fixture(scope="session")
def api():
    cliente = ApiClient()
    yield cliente
    cliente.cerrar()


# ------------------------------------------------------ Capturas y reporte
def _nombre_captura(nombre_test):
    """fallo_<test>_<AAAAMMDD_HHMMSS>.png sin caracteres inválidos para archivos."""
    limpio = re.sub(r"[^\w\-]", "_", nombre_test)
    marca = datetime.now().strftime("%Y%m%d_%H%M%S")
    return f"fallo_{limpio}_{marca}.png"


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):
    """Si un test de UI falla, guarda una captura y la adjunta al reporte HTML."""
    resultado = yield
    reporte = resultado.get_result()
    drv = getattr(item, "driver", None)

    if reporte.when in ("setup", "call") and reporte.failed and drv:
        os.makedirs(CARPETA_CAPTURAS, exist_ok=True)
        ruta = os.path.join(CARPETA_CAPTURAS, _nombre_captura(item.name))
        try:
            drv.save_screenshot(ruta)
            logger.error("Test fallido: %s | URL: %s | Captura: %s", item.nodeid, drv.current_url, ruta)
            html_plugin = item.config.pluginmanager.getplugin("html")
            if html_plugin:
                extras = getattr(reporte, "extras", [])
                extras.append(html_plugin.extras.png(drv.get_screenshot_as_base64(), "Captura del fallo"))
                extras.append(html_plugin.extras.url(drv.current_url, "URL al fallar"))
                reporte.extras = extras
        except Exception as error:  # el navegador pudo haberse cerrado
            logger.warning("No se pudo tomar la captura de %s: %s", item.name, error)


def pytest_runtest_logstart(nodeid, location):
    logger.info("===== INICIO %s", nodeid)


def pytest_runtest_logreport(report):
    if report.when == "call" or (report.when == "setup" and not report.passed):
        logger.info("===== FIN %s -> %s (%.2fs)", report.nodeid, report.outcome.upper(), report.duration)


def pytest_configure(config):
    os.makedirs(CARPETA_REPORTES, exist_ok=True)


def pytest_html_report_title(report):
    report.title = "Reporte de pruebas - Framework de Automatización"
