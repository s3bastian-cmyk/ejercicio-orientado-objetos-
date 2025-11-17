class Perro:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad

    def ladrar(self):
        return "¡Guau guau!"
print("Clase Perro creada exitosamente")
print(f"El tipo es: {type(Perro)}") 
print(f"El nombre es: {Perro.__name__}") 