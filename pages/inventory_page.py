"""Page Object del listado de productos (inventario)."""
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select

from pages.header_component import HeaderComponent


class InventoryPage(HeaderComponent):
    RUTA = "inventory.html"

    TITULO = (By.CLASS_NAME, "title")
    ITEMS = (By.CLASS_NAME, "inventory_item")
    NOMBRES = (By.CLASS_NAME, "inventory_item_name")
    PRECIOS = (By.CLASS_NAME, "inventory_item_price")
    SELECTOR_ORDEN = (By.CLASS_NAME, "product_sort_container")
    BOTON_ITEM = (By.TAG_NAME, "button")

    def titulo(self):
        return self.texto(self.TITULO)

    def cantidad_productos(self):
        return len(self.buscar_todos(self.ITEMS))

    def nombres_productos(self):
        return [e.text for e in self.buscar_todos(self.NOMBRES)]

    def precios_productos(self):
        return [float(e.text.replace("$", "")) for e in self.buscar_todos(self.PRECIOS)]

    def ordenar_por(self, valor):
        """valor: 'az', 'za', 'lohi' o 'hilo'."""
        self.logger.info("Ordenando productos por '%s'", valor)
        Select(self.buscar(self.SELECTOR_ORDEN)).select_by_value(valor)

    def _item_por_nombre(self, nombre):
        for item in self.buscar_todos(self.ITEMS):
            if item.find_element(*self.NOMBRES).text == nombre:
                return item
        raise AssertionError(f"No existe el producto '{nombre}' en el inventario")

    def agregar_al_carrito(self, nombre):
        self.logger.info("Agregando al carrito: %s", nombre)
        boton = self._item_por_nombre(nombre).find_element(*self.BOTON_ITEM)
        assert boton.text == "Add to cart", f"'{nombre}' ya estaba en el carrito"
        boton.click()

    def quitar_del_carrito(self, nombre):
        self.logger.info("Quitando del carrito: %s", nombre)
        boton = self._item_por_nombre(nombre).find_element(*self.BOTON_ITEM)
        assert boton.text == "Remove", f"'{nombre}' no estaba en el carrito"
        boton.click()

    def abrir_detalle(self, nombre):
        from pages.product_page import ProductPage

        self.logger.info("Abriendo detalle de: %s", nombre)
        self._item_por_nombre(nombre).find_element(*self.NOMBRES).click()
        self.esperar_url(ProductPage.RUTA)
        return ProductPage(self.driver)
