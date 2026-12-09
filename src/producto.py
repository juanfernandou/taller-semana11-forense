class Producto:
            def __init__(self, codigo: str, nombre: str, precio: float, stock: int) -> None:
                if precio <= 0:
                    raise ValueError("El precio debe ser mayor a cero.")
                if stock < 0:
                    raise ValueError("El stock no puede ser negativo.")
                self.codigo = codigo
                self.nombre = nombre
                self.precio = float(precio)
                self.stock = int(stock)
