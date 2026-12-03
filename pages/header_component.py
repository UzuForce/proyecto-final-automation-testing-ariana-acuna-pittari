"""Componente compartido del encabezado: menú lateral e ícono del carrito."""
from selenium.webdriver.common.by import By

from pages.base_page import BasePage


class HeaderComponent(BasePage):
    LOGO = (By.CLASS_NAME, "app_logo")
    BOTON_MENU = (By.ID, "react-burger-menu-btn")
    LINK_LOGOUT = (By.ID, "logout_sidebar_link")
    LINK_CARRITO = (By.CLASS_NAME, "shopping_cart_link")
    CONTADOR_CARRITO = (By.CLASS_NAME, "shopping_cart_badge")

    def cantidad_en_carrito(self):
        """Número del contador del carrito (0 si no se muestra)."""
        badges = self.buscar_todos(self.CONTADOR_CARRITO)
        return int(badges[0].text) if badges else 0

    def ir_al_carrito(self):
        from pages.cart_page import CartPage

        self.click(self.LINK_CARRITO)
        self.esperar_url(CartPage.RUTA)
        return CartPage(self.driver)

    def logout(self):
        from pages.login_page import LoginPage

        self.click(self.BOTON_MENU)
        self.click(self.LINK_LOGOUT)
        return LoginPage(self.driver)
