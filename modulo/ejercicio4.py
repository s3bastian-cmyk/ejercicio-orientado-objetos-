class Perro:
    def __init__(self, nombre, edad=0, color="marrón", energia=100):
        self.nombre = nombre
        self.edad = edad
        self.color = color
        self.energia = energia

    def ladrar(self):
        if self.energia >= 10:
            self.energia -= 10
            return "¡Guau guau!"
        else:
            return "El perro está demasiado cansado para ladrar."

    def comer(self, comida):
        self.energia += comida
        return f"{self.nombre} ha comido y ahora tiene {self.energia} de energía."

    def jugar(self, tiempo):
        if self.energia >= tiempo * 5:
            self.energia -= tiempo * 5
            return f"{self.nombre} ha jugado por {tiempo} minutos y ahora tiene {self.energia} de energía."
        else:
            return f"{self.nombre} está demasiado cansado para jugar tanto tiempo."
