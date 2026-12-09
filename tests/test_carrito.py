import pytest
        from src.producto import Producto
        from src.carrito import CarritoCompras


        def test_total_sin_descuento():
            p1 = Producto("P01", "Laptop", 1000.0, 5)
            p2 = Producto("P02", "Mouse", 25.0, 10)
            carrito = CarritoCompras("Ana")
            carrito.agregar_producto(p1, 1)
            carrito.agregar_producto(p2, 2)
            assert carrito.calcular_total() == 1050.00


        def test_aplicar_cupon_valido():
            p1 = Producto("P01", "Monitor", 200.0, 4)
            carrito = CarritoCompras("Luis")
            carrito.agregar_producto(p1, 2)
            carrito.aplicar_cupon("TI20")
            assert carrito.calcular_total() == 320.00


        def test_aislamiento_entre_carritos():
            p1 = Producto("P01", "Teclado", 50.0, 10)
            c1 = CarritoCompras("Carlos")
            c2 = CarritoCompras("María")
            c1.agregar_producto(p1, 2)
            assert c2.calcular_total() == 0.00


        def test_stock_insuficiente_lanza_error():
            p1 = Producto("P01", "SSD", 80.0, 2)
            carrito = CarritoCompras("Sofía")
            with pytest.raises(ValueError):
                carrito.agregar_producto(p1, 5)
