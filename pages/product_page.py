"""Page Object del detalle de un producto."""
from selenium.webdriver.common.by import By

from pages.header_component import HeaderComponent


class ProductPage(HeaderComponent):
    RUTA = "inventory-item.html"

    NOMBRE = (By.CLASS_NAME, "inventory_details_name")
    PRECIO = (By.CLASS_NAME, "inventory_details_price")
    BOTON_VOLVER = (By.ID, "back-to-products")

    def nombre(self):
        return self.texto(self.NOMBRE)

    def precio(self):
        return float(self.texto(self.PRECIO).replace("$", ""))

    def volver_al_inventario(self):
        from pages.inventory_page import InventoryPage

        self.click(self.BOTON_VOLVER)
        self.esperar_url(InventoryPage.RUTA)
        return InventoryPage(self.driver)
