class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.energia = 100
    def comer(self):
        print(f"{self.nombre} está comiendo")
        self.energia = min(100, self.energia + 20)
    def dormir(self):
        print(f"{self.nombre} está durmiendo")
        self.energia = 100
    def hacer_sonido(self):
        print(f"{self.nombre} hace un sonido")
class Perro(Animal):
    def hacer_sonido(self):
        print(f"{self.nombre}: ¡Guau guau!")
    def ladrar(self):
        print(f"{self.nombre}: ¡Guau guau!")
        self.energia -= 5
    def traer_pelota(self):
        print(f"{self.nombre} está trayendo la pelota")
        self.energia -= 10
mi_perro = Perro("Firulais", 3)
mi_perro.comer()
mi_perro.dormir()
mi_perro.hacer_sonido()
mi_perro.ladrar()
mi_perro.traer_pelota()
print(f"Nombre: {mi_perro.nombre}")
print(f"Edad: {mi_perro.edad}")
print(f"Energía: {mi_perro.energia}")
