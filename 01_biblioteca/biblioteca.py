class Libro:
    def __init__(self, titulo: str, autor: str, anio: int):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self) -> bool:
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self) -> None:
        self._disponible = True

    def mostrar_info(self) -> str:
        estado = "Disponible" if self._disponible else "Prestado"
        return f"'{self.titulo}' por {self.autor} ({self.anio}) - Estado: {estado}"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro: Libro) -> None:
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo: str) -> Libro | None:
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def listar_disponibles(self) -> list[Libro]:
        return [libro for libro in self.libros if "Estado: Disponible" in libro.mostrar_info()]

    def prestar_por_titulo(self, titulo: str) -> bool:
        libro = self.buscar_por_titulo(titulo)
        if libro is not None:
            return libro.prestar()
        return False