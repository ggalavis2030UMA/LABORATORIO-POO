"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
import pytest
from producto import Producto
from pedido import Pedido


def test_total_de_dos_productos():
    pedido = Pedido("Carlos Gómez")
    p1 = Producto("Teclado Mecánico", 80.00)
    p2 = Producto("Monitor 24 pulgadas", 199.99)

    pedido.agregar_producto(p1)
    pedido.agregar_producto(p2)

    assert pedido.calcular_total() == pytest.approx(279.99)


def test_pedido_vacio():
    pedido = Pedido("Lucía Fernández")

    assert pedido.calcular_total() == 0.0
    assert "El pedido no tiene productos." in pedido.mostrar_resumen()


def test_rechazo_de_tipo_incorrecto():
    pedido = Pedido("Elena Ruiz")

    with pytest.raises(TypeError):
        pedido.agregar_producto("No soy un objeto Producto")

    with pytest.raises(TypeError):
        pedido.agregar_producto({"nombre": "Libro", "precio": 20})


def test_producto_precio_invalido():
    with pytest.raises(ValueError):
        Producto("Cable USB", 0)

    with pytest.raises(ValueError):
        Producto("Adaptador", -15.50)