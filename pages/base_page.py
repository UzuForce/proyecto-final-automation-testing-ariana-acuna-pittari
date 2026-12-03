"""Clase base de todas las páginas: acciones comunes con esperas explícitas y logging."""
import logging

from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import WebDriverWait

from utils.config import BASE_URL_UI, TIMEOUT_UI


class BasePage:
    """Encapsula el driver y las interacciones genéricas que usan todas las páginas."""

    # Ruta relativa a BASE_URL_UI; cada página la redefine
    RUTA = ""

    def __init__(self, driver):
        self.driver = driver
        self.espera = WebDriverWait(driver, TIMEOUT_UI)
        self.logger = logging.getLogger(self.__class__.__name__)

    def abrir(self):
        url = BASE_URL_UI + self.RUTA
        self.logger.info("Abriendo %s", url)
        self.driver.get(url)
        return self

    def buscar(self, locator):
        """Devuelve el elemento cuando es visible."""
        return self.espera.until(EC.visibility_of_element_located(locator))

    def buscar_todos(self, locator):
        """Devuelve todos los elementos que coinciden (lista vacía si no hay)."""
        return self.driver.find_elements(*locator)

    def click(self, locator):
        self.logger.info("Click en %s", locator)
        self.espera.until(EC.element_to_be_clickable(locator)).click()

    def escribir(self, locator, texto):
        self.logger.info("Escribiendo '%s' en %s", texto, locator)
        campo = self.buscar(locator)
        campo.clear()
        campo.send_keys(texto)

    def texto(self, locator):
        return self.buscar(locator).text

    def esta_visible(self, locator):
        elementos = self.buscar_todos(locator)
        return bool(elementos) and elementos[0].is_displayed()

    def esperar_url(self, fragmento):
        self.espera.until(EC.url_contains(fragmento))

    @property
    def url_actual(self):
        return self.driver.current_url
