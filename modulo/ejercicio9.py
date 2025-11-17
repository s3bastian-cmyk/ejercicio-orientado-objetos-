class Perro:
    def __init__(self, nombre, edad, color):
        self.nombre = nombre
        self.edad = edad
        self.color = color
        self.energia = 100
        self.feliz = True
perro1 = Perro("Firulais", 3, "dorado")
perro2 = Perro("Bobby", 1, "negro")
perro3 = Perro("Lassie", 5, "marrón y blanco")
print(f"{perro1.nombre} tiene {perro1.edad} años") 
print(f"{perro2.nombre} tiene {perro2.edad} año") 
print(f"{perro3.nombre} tiene {perro3.edad} años") 