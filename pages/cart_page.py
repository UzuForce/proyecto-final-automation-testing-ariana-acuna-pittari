"""Page Object del carrito de compras."""
from selenium.webdriver.common.by import By

from pages.header_component import HeaderComponent


class CartPage(HeaderComponent):
    RUTA = "cart.html"

    NOMBRES = (By.CSS_SELECTOR, ".cart_item .inventory_item_name")
    BOTON_CHECKOUT = (By.ID, "checkout")

    def nombres_productos(self):
        return [e.text for e in self.buscar_todos(self.NOMBRES)]

    def ir_al_checkout(self):
        from pages.checkout_page import CheckoutPage

        self.click(self.BOTON_CHECKOUT)
        self.esperar_url(CheckoutPage.RUTA)
        return CheckoutPage(self.driver)
