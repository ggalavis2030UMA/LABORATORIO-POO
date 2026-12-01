"""Implementación individual: consulta Instrucciones.md y escribe todo el código desde cero."""
class Producto:
    def __init__(self, nombre: str, precio: float):
        if precio <= 0:
            raise ValueError("El precio del producto debe ser mayor que 0.")
        self.nombre = nombre
        self.precio = float(precio)

    def mostrar_info(self) -> str:
        return f"{self.nombre} - ${self.precio:.2f}"