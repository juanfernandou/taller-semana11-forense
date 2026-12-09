from src.producto import Producto


        class CarritoCompras:
            def __init__(self, cliente: str) -> None:
                self.cliente = cliente
                self._items: list[tuple[Producto, int]] = []
                self._descuento: float = 0.0

            def agregar_producto(self, producto: Producto, cantidad: int) -> None:
                if cantidad <= 0:
                    raise ValueError("La cantidad debe ser positiva.")
                if cantidad > producto.stock:
                    raise ValueError("Stock insuficiente.")
                self._items.append((producto, cantidad))

            def aplicar_cupon(self, codigo: str) -> None:
                cupones = {"ESTUDIANTE10": 0.10, "TI20": 0.20}
                if codigo not in cupones:
                    raise ValueError("Cupón no válido.")
                self._descuento = cupones[codigo]

            def calcular_total(self) -> float:
                subtotal = sum(prod.precio * cant for prod, cant in self._items)
                total = subtotal * (1 - self._descuento)
                return round(total, 2)

            def generar_resumen(self) -> str:
                return f"Cliente: {self.cliente} | Ítems: {len(self._items)} | Total: ${self.calcular_total():.2f}"
