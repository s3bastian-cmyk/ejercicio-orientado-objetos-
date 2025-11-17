class Carrito:
    def __init__(self, cliente, *productos):
        self.cliente = cliente
        self.productos = list(productos)
    def total_items(self):
        return len(self.productos)
carrito1 = Carrito("Ana", "Laptop", "Mouse")
carrito2 = Carrito("Luis", "Libro")
carrito3 = Carrito("María", "TV", "Sofa", "Mesa", "Silla")

print(f"{carrito1.cliente}: {carrito1.total_items()} items")
print(f"{carrito3.cliente}: {carrito3.total_items()} items")