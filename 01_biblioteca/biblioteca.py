class Libro:
    def __init__(self, titulo: str, autor: str, anio: int):
        self.titulo = titulo
        self.autor = autor
        self.anio = anio
        self._disponible = True

    def prestar(self) -> bool:
        """Marca el libro como no disponible si está disponible. Devuelve True si tuvo éxito."""
        if self._disponible:
            self._disponible = False
            return True
        return False

    def devolver(self) -> None:
        """Marca el libro como disponible nuevamente."""
        self._disponible = True

    def mostrar_info(self) -> str:
        """Devuelve una cadena con el título, autor y estado actual del libro."""
        estado = "Disponible" if self._disponible else "Prestado"
        return f"'{self.titulo}' por {self.autor} ({self.anio}) - Estado: {estado}"


class Biblioteca:
    def __init__(self):
        self.libros = []

    def agregar_libro(self, libro: Libro) -> None:
        """Agrega un objeto Libro a la colección de la biblioteca."""
        self.libros.append(libro)

    def buscar_por_titulo(self, titulo: str) -> Libro | None:
        """Busca un libro por su título (sin distinguir mayúsculas/minúsculas) y lo devuelve, o None si no existe."""
        for libro in self.libros:
            if libro.titulo.lower() == titulo.lower():
                return libro
        return None

    def listar_disponibles(self) -> list[Libro]:
        """Devuelve una lista con los objetos Libro que se encuentran disponibles."""
        # Utilizamos mostrar_info() para no romper el encapsulamiento de _disponible desde fuera de Libro
        return [libro for libro in self.libros if "Estado: Disponible" in libro.mostrar_info()]

    def prestar_por_titulo(self, titulo: str) -> bool:
        """Busca un libro por título e intenta prestarlo. Devuelve False si no existe o ya está prestado."""
        libro = self.buscar_por_titulo(titulo)
        if libro is not None:
            return libro.prestar()
        return False