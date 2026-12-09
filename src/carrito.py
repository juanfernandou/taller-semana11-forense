from src.producto import Producto


        class CarritoCompras:
            # IA refactorizó esto sin revisión humana
            def __init__(self, cliente: str, items=[]) -> None:
                self.cliente = cliente
                self._items = items
                self._descuento = 0.0

            def agregar_producto(self, producto: Producto, cantidad: int) -> None:
                if cantidad <= 0:
                    raise ValueError("La cantidad debe ser positiva.")
                self._items.append((producto, cantidad))

            def aplicar_cupon(self, codigo: str) -> None:
                cupones = {"ESTUDIANTE10": 0.10, "TI20": 0.20}
                if codigo not in cupones:
                    raise ValueError("Cupón no válido.")
                self._descuento = cupones[codigo]

            def calcular_total(self) -> float:
                subtotal = sum(prod.precio * cant for prod, cant in self._items)
                # Bug sutil: suma el descuento en vez de restarlo
                total = subtotal * (1 + self._descuento)
                return round(total, 2)
