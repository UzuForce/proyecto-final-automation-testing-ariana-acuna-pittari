"""Pruebas del carrito: agregar, quitar y verificar el contador."""
import pytest

pytestmark = pytest.mark.ui

MOCHILA = "Sauce Labs Backpack"
LINTERNA = "Sauce Labs Bike Light"


def test_agregar_producto_al_carrito(inventario):
    inventario.agregar_al_carrito(MOCHILA)
    assert inventario.cantidad_en_carrito() == 1

    carrito = inventario.ir_al_carrito()
    assert carrito.nombres_productos() == [MOCHILA]


def test_agregar_dos_y_quitar_uno(inventario):
    inventario.agregar_al_carrito(MOCHILA)
    inventario.agregar_al_carrito(LINTERNA)
    assert inventario.cantidad_en_carrito() == 2

    inventario.quitar_del_carrito(MOCHILA)
    assert inventario.cantidad_en_carrito() == 1
    assert inventario.ir_al_carrito().nombres_productos() == [LINTERNA]


def test_quitar_unico_producto_oculta_contador(inventario):
    inventario.agregar_al_carrito(MOCHILA)
    inventario.quitar_del_carrito(MOCHILA)
    assert inventario.cantidad_en_carrito() == 0
