class Perro:
    def __init__(self, nombre, raza, edad):
        self.nombre = nombre
        self.raza = raza
        self.edad = edad
        self.energia = 100
        self.felicidad = 50
    def ladrar(self):
        if self.energia >= 5:
            print(f"{self.nombre}: ¡Guau guau!")
            self.energia -= 5
            return True
        else:
            print(f"{self.nombre} está muy cansado para ladrar")
            return False
    def jugar(self, minutos):
        costo_energia = minutos * 2
        if self.energia >= costo_energia:
            self.energia -= costo_energia
            self.felicidad = min(100, self.felicidad + minutos)
            print(f"{self.nombre} jugó por {minutos} minutos")
            print(f" Energía: -{costo_energia} | Felicidad: +{minutos}")
            return True
        else:
            print(f"{self.nombre} está muy cansado para jugar")
            return False
    def comer(self, cantidad_comida):
        energia_ganada = cantidad_comida * 10
        self.energia = min(100, self.energia + energia_ganada)
        print(f"{self.nombre} comió. Energía restaurada: +{energia_ganada}")
    def dormir(self, horas):
        self.energia = 100
        print(f"{self.nombre} durmió {horas} horas. Energía al 100%")
    def presentarse(self):
        print(f"\n{'=' * 50}")
        print(f"Hola, soy {self.nombre}")
        print(f"Raza: {self.raza}")
        print(f"Edad: {self.edad} años")
        print(f"Energía: {self.energia}%")
        print(f"Felicidad: {self.felicidad}%")
        print(f"{'=' * 50}\n")
rex = Perro("Rex", "Labrador", 3)
rex.presentarse()
rex.ladrar()
rex.jugar(10)
rex.ladrar()
rex.comer(2)
rex.jugar(15)
rex.presentarse()
rex.dormir(8)
rex.presentarse()