# Bitácora del laboratorio

1. ¿Qué breakpoint colocaste y qué valores de `cantidad` y `_stock` observaste?
2. ¿Cuál era la condición defectuosa de `inventario_con_error.py`? ¿Por qué permitía un stock negativo?
3. ¿Cómo comprobaste que tu corrección funciona, incluido el caso límite de vender exactamente el stock?
4. Describe una prueba pytest que falló, qué significó y cómo la resolviste.
5. ¿Qué hace `from producto import Producto` y desde qué carpeta ejecutaste el programa?

Respuestas:
1. Breakpoint y valores: Coloqué el breakpoint en la línea [N] (dentro del método vender(), justo antes del if). En el depurador observé cantidad = [X] y _stock = [Y].

2. Condición defectuosa: La condición era [copiar el if erróneo, ej: if self._stock > 0:] (o restaba antes de validar). Permitía stock negativo porque no verificaba que cantidad <= self._stock antes de realizar la resta.

3. Comprobación y caso límite: Corregí la validación a if cantidad > self._stock: (rechazando la operación) y probé vender exactamente el total disponible (cantidad == _stock), verificando que el stock quedara en 0 sin bloquearse ni pasar a negativo.

4. Prueba pytest fallida: Falló el test [nombre_del_test] con AssertionError (o DID NOT RAISE), lo que significaba que el método aceptaba valores inválidos en lugar de bloquearlos/lanzar excepción. Lo resolví corrigiendo la validación previa en el método y reejecutando pytest.

5. Importación y carpeta: from producto import Producto busca el archivo producto.py en la ruta actual e importa únicamente la clase Producto al archivo actual. Ejecuté el programa desde la carpeta raíz [nombre_de_tu_carpeta], donde estaban todos los .py juntos.