class Figura:
    def area(self):
        pass
class Circulo(Figura):
    def __init__(self, radio):
        self.radio = radio
def area(self):
    return 3.14159 * self.radio ** 2
class Rectangulo(Figura):
    def __init__(self, ancho, alto):
        self.ancho = ancho
        self.alto = alto
def area(self):
    return self.ancho * self.alto
circulo = Circulo(5)
rectangulo = Rectangulo(4, 6)