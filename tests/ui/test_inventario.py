"""Pruebas de navegación por el catálogo: listado, orden y detalle de producto."""
import pytest

pytestmark = pytest.mark.ui


def test_inventario_muestra_productos_y_controles(inventario):
    assert inventario.titulo() == "Products"
    assert inventario.cantidad_productos() == 6
    assert inventario.esta_visible(inventario.BOTON_MENU), "Falta el menú"
    assert inventario.esta_visible(inventario.SELECTOR_ORDEN), "Falta el filtro"
    assert inventario.esta_visible(inventario.LINK_CARRITO), "Falta el carrito"


@pytest.mark.parametrize(
    "orden, clave, descendente",
    [("lohi", "precio", False), ("hilo", "precio", True), ("az", "nombre", False), ("za", "nombre", True)],
)
def test_ordenar_productos(inventario, orden, clave, descendente):
    inventario.ordenar_por(orden)

    valores = inventario.precios_productos() if clave == "precio" else inventario.nombres_productos()
    assert valores == sorted(valores, reverse=descendente)


def test_detalle_de_producto_coincide_con_listado(inventario):
    nombre = inventario.nombres_productos()[0]
    precio = inventario.precios_productos()[0]

    detalle = inventario.abrir_detalle(nombre)
    assert detalle.nombre() == nombre
    assert detalle.precio() == precio

    inventario = detalle.volver_al_inventario()
    assert inventario.titulo() == "Products"
