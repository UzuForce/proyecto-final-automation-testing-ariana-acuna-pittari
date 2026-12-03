"""Pruebas de login: casos positivos y negativos parametrizados desde datos/usuarios.json."""
import pytest

from utils.data_loader import cargar_json

USUARIOS = cargar_json("usuarios.json")

pytestmark = pytest.mark.ui


@pytest.mark.parametrize("datos", USUARIOS["validos"], ids=lambda d: d["id"])
def test_login_exitoso(login_page, datos):
    inventario = login_page.login_exitoso(datos["usuario"], datos["password"])

    assert "/inventory.html" in inventario.url_actual
    assert inventario.titulo() == "Products"
    assert inventario.texto(inventario.LOGO) == "Swag Labs"


@pytest.mark.negativo
@pytest.mark.parametrize("datos", USUARIOS["invalidos"], ids=lambda d: d["id"])
def test_login_invalido_muestra_error(login_page, datos):
    login_page.login(datos["usuario"], datos["password"])

    assert datos["error_esperado"] in login_page.mensaje_error()
    assert "/inventory.html" not in login_page.url_actual, "No debería haber entrado al inventario"
