class Perro:
    def __init__(self, nombre, energia=100):
        self.nombre = nombre
        self.energia = energia
    def ladrar(self):
        print(f"{self.nombre} dice: ¡Guau guau!")
        self.energia -= 5  
    def correr(self, distancia):
        if self.energia >= distancia:
            print(f"{self.nombre} corrió {distancia} metros")
            self.energia -= distancia
        else:
            print(f"{self.nombre} está muy cansado para correr")
    def dormir(self, horas):
        energia_recuperada = horas * 20
        self.energia = min(100, self.energia + energia_recuperada)
        print(f"{self.nombre} durmió {horas} horas y recuperó energía")
    def mostrar_estado(self):
        return f"{self.nombre} tiene {self.energia}% de energía"