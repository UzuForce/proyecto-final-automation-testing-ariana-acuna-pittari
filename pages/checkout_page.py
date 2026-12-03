"""Page Objects del checkout: datos del comprador, resumen y confirmación."""
from selenium.webdriver.common.by import By

from pages.header_component import HeaderComponent


class CheckoutPage(HeaderComponent):
    """Paso 1: formulario con los datos del comprador."""

    RUTA = "checkout-step-one.html"

    CAMPO_NOMBRE = (By.ID, "first-name")
    CAMPO_APELLIDO = (By.ID, "last-name")
    CAMPO_CODIGO_POSTAL = (By.ID, "postal-code")
    BOTON_CONTINUAR = (By.ID, "continue")
    MENSAJE_ERROR = (By.CSS_SELECTOR, "[data-test='error']")

    def completar_datos(self, nombre, apellido, codigo_postal):
        self.logger.info("Datos del comprador: %s %s (%s)", nombre, apellido, codigo_postal)
        self.escribir(self.CAMPO_NOMBRE, nombre)
        self.escribir(self.CAMPO_APELLIDO, apellido)
        self.escribir(self.CAMPO_CODIGO_POSTAL, codigo_postal)
        self.click(self.BOTON_CONTINUAR)

    def continuar_a_resumen(self, nombre, apellido, codigo_postal):
        self.completar_datos(nombre, apellido, codigo_postal)
        self.esperar_url(CheckoutOverviewPage.RUTA)
        return CheckoutOverviewPage(self.driver)

    def mensaje_error(self):
        return self.texto(self.MENSAJE_ERROR)


class CheckoutOverviewPage(HeaderComponent):
    """Paso 2: resumen de la compra con productos y totales."""

    RUTA = "checkout-step-two.html"

    NOMBRES = (By.CLASS_NAME, "inventory_item_name")
    PRECIOS = (By.CLASS_NAME, "inventory_item_price")
    SUBTOTAL = (By.CLASS_NAME, "summary_subtotal_label")
    BOTON_FINALIZAR = (By.ID, "finish")

    def nombres_productos(self):
        return [e.text for e in self.buscar_todos(self.NOMBRES)]

    def precios_productos(self):
        return [float(e.text.replace("$", "")) for e in self.buscar_todos(self.PRECIOS)]

    def subtotal(self):
        # Texto con formato "Item total: $39.98"
        return float(self.texto(self.SUBTOTAL).split("$")[1])

    def finalizar(self):
        self.click(self.BOTON_FINALIZAR)
        self.esperar_url(CheckoutCompletePage.RUTA)
        return CheckoutCompletePage(self.driver)


class CheckoutCompletePage(HeaderComponent):
    """Paso 3: confirmación de la orden."""

    RUTA = "checkout-complete.html"

    TITULO_CONFIRMACION = (By.CLASS_NAME, "complete-header")

    def mensaje_confirmacion(self):
        return self.texto(self.TITULO_CONFIRMACION)
