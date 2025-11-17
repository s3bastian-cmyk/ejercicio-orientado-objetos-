class Animal:
    def __init__(self, nombre):
        self.nombre = nombre
    def hacer_sonido(self):
        print(f"{self.nombre} hace un sonido")
    def presentarse(self):
        print(f"Hola, soy {self.nombre}")
        self.hacer_sonido()
class Perro(Animal):
    def hacer_sonido(self):
        print(f"{self.nombre}: ¡Guau guau!")
class Gato(Animal):
    def hacer_sonido(self):
        print(f"{self.nombre}: ¡Miau miau!")
class Vaca(Animal):
    def hacer_sonido(self):
        print(f"{self.nombre}: ¡Muuu!")
animales = [
    Animal("Genérico"),
    Perro("Max"),
    Gato("Luna"),
    Vaca("Lola")
]
for animal in animales:
    animal.presentarse()