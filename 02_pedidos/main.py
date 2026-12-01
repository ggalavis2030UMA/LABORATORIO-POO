"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
from producto import Producto
from pedido import Pedido


if __name__ == "__main__":
    laptop = Producto("Laptop Pro 14", 1250.00)
    raton = Producto("Ratón Inalámbrico", 35.50)
    
    pedido = Pedido("Ana Martínez")
    pedido.agregar_producto(laptop)
    pedido.agregar_producto(raton)

    print(f"Total calculado: ${pedido.calcular_total():.2f}\n")
    print(pedido.mostrar_resumen())