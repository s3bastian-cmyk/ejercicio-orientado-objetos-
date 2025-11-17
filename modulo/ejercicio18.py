class Rectangulo:
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
    def calcular_area(self):
        return self.ancho * self.alto
    def calcular_perimetro(self):
        return 2 * (self.ancho + self.alto)
    def es_cuadrado(self):
        return self.ancho == self.alto
    def comparar_con(self, otro_rectangulo):
        area1 = self.calcular_area()
        area2 = otro_rectangulo.calcular_area()
        if area1 > area2:
            return 
        elif area1 < area2:
            return 
        else:
            return
rect1 = Rectangulo(5, 5)
rect2 = Rectangulo(4, 6)
print(f"Área rect1: {rect1.calcular_area()}")
print(f"¿Es cuadrado? {rect1.es_cuadrado()}")
print(rect1.comparar_con(rect2))