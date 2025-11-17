class Animal:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
        self.energia = 100
class Perro(Animal):
    def __init__(self, nombre, edad, raza):
        super().__init__(nombre, edad)
        self.raza = raza
perro = Perro("Max", 5, "Labrador")
print(perro.nombre) 
print(perro.edad)  
print(perro.energia) 
print(perro.raza)    