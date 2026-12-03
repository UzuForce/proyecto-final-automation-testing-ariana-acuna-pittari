"""Pruebas de sesión: logout y acceso a páginas protegidas sin login."""
import pytest

from pages.inventory_page import InventoryPage
from pages.login_page import LoginPage

pytestmark = pytest.mark.ui


def test_logout_vuelve_al_login(inventario):
    login = inventario.logout()
    assert login.boton_login_visible(), "No volvió a la pantalla de login"


@pytest.mark.negativo
def test_acceso_al_inventario_sin_login(driver):
    InventoryPage(driver).abrir()

    mensaje = LoginPage(driver).mensaje_error()
    assert "only access '/inventory.html' when you are logged in" in mensaje
