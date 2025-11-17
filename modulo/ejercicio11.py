class Producto:
    def __init__(self, nombre, precio, stock=0, categoria="General"):
        if not nombre or len(nombre.strip()) == 0:
            raise ValueError("El nombre del producto es obligatorio")
        if not isinstance(precio, (int, float)):
            raise TypeError("El precio debe ser un número")
        if precio < 0:
            raise ValueError("El precio no puede ser negativo")
        if not isinstance(stock, int):
            raise TypeError("El stock debe ser un número entero")
        if stock < 0:
            raise ValueError("El stock no puede ser negativo")
        self.nombre = nombre.strip()
        self.precio = round(precio, 2)
        self.stock = stock
        self.categoria = categoria
        self.activo = True

    def __str__(self):
        estado = "Disponible" if self.stock > 0 else "Agotado"
        return f"{self.nombre} - ${self.precio} ({estado})"