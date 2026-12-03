"""Flujo completo de compra (login -> carrito -> checkout) parametrizado desde datos/checkout.csv."""
import pytest

from utils.data_loader import cargar_csv

CASOS = cargar_csv("checkout.csv")
CASOS_OK = [c for c in CASOS if not c["error_esperado"]]
CASOS_ERROR = [c for c in CASOS if c["error_esperado"]]

pytestmark = pytest.mark.ui


def _preparar_checkout(inventario, productos):
    for producto in productos:
        inventario.agregar_al_carrito(producto)
    return inventario.ir_al_carrito().ir_al_checkout()


@pytest.mark.parametrize("caso", CASOS_OK, ids=lambda c: c["caso"])
def test_compra_completa(inventario, caso):
    productos = caso["productos"].split("|")
    precios_listado = dict(zip(inventario.nombres_productos(), inventario.precios_productos()))

    checkout = _preparar_checkout(inventario, productos)
    resumen = checkout.continuar_a_resumen(caso["nombre"], caso["apellido"], caso["codigo_postal"])

    # El resumen muestra los productos elegidos y el subtotal correcto
    assert sorted(resumen.nombres_productos()) == sorted(productos)
    esperado = round(sum(precios_listado[p] for p in productos), 2)
    assert resumen.subtotal() == esperado

    confirmacion = resumen.finalizar()
    assert confirmacion.mensaje_confirmacion() == "Thank you for your order!"
    assert confirmacion.cantidad_en_carrito() == 0


@pytest.mark.negativo
@pytest.mark.parametrize("caso", CASOS_ERROR, ids=lambda c: c["caso"])
def test_checkout_con_datos_incompletos(inventario, caso):
    checkout = _preparar_checkout(inventario, caso["productos"].split("|"))
    checkout.completar_datos(caso["nombre"], caso["apellido"], caso["codigo_postal"])

    assert caso["error_esperado"] in checkout.mensaje_error()
    assert checkout.RUTA in checkout.url_actual, "No debería avanzar al resumen"
