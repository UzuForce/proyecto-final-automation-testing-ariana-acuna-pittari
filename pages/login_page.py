"""Page Object de la pantalla de login de saucedemo.com."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class LoginPage(BasePage):
    RUTA = ""

    CAMPO_USUARIO = (By.ID, "user-name")
    CAMPO_PASSWORD = (By.ID, "password")
    BOTON_LOGIN = (By.ID, "login-button")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def login(self, usuario, password):
        """Completa el formulario y presiona Login (no valida el resultado)."""
        self.logger.info("Login con usuario '%s'", usuario)
        self.escribir(self.CAMPO_USUARIO, usuario)
        self.escribir(self.CAMPO_PASSWORD, password)
        self.click(self.BOTON_LOGIN)

    def login_exitoso(self, usuario, password):
        """Hace login y devuelve la página de inventario ya cargada."""
        from pages.inventory_page import InventoryPage

        self.login(usuario, password)
        self.esperar_url(InventoryPage.RUTA)
        return InventoryPage(self.driver)

    def mensaje_error(self):
        return self.texto(self.MENSAJE_ERROR)

    def boton_login_visible(self):
        return self.buscar(self.BOTON_LOGIN).is_displayed()
