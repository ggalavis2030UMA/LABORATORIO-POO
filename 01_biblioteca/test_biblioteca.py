from biblioteca import Libro, Biblioteca

def test_busqueda_inexistente():
    b = Biblioteca()
    assert b.buscar_por_titulo("X") is None