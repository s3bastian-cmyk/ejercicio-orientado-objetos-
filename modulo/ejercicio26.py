class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def comer(self):
        print(f"{self.nombre} está comiendo")
    def dormir(self):
        print(f"{self.nombre} está durmiendo")
class Perro(Animal):
    def ladrar(self):
        print(f"{self.nombre}: ¡Guau guau!")
    def mover_cola(self):
        print(f"{self.nombre} mueve la cola felizmente")
class Gato(Animal):
    def maullar(self):
        print(f"{self.nombre}: ¡Miau!")
    def ronronear(self):
        print(f"{self.nombre} está ronroneando")
class Pajaro(Animal):
    def __init__(self, nombre, edad, puede_volar=True):
        super().__init__(nombre, edad)  
        self.puede_volar = puede_volar
    def cantar(self):
        print(f"{self.nombre}: ¡Pío pío!")
    def volar(self):
        if self.puede_volar:
            print(f"{self.nombre} está volando")
        else:
            print(f"{self.nombre} no puede volar")
perro = Perro("Max", 5)
gato = Gato("Luna", 3)
pajaro = Pajaro("Piolín", 1)
perro.comer()
gato.comer()
pajaro.comer()
perro.ladrar()
perro.mover_cola()
gato.maullar()
gato.ronronear()
pajaro.cantar()
pajaro.volar()