class Animal:
    pass
class Mamifero(Animal):
    pass
class Perro(Mamifero):
    pass
print(issubclass(Perro, Mamifero))  
print(issubclass(Perro, Animal))    
print(issubclass(Mamifero, Animal)) 
print(issubclass(Animal, Perro))    
print(issubclass(Perro, Perro)) 
def crear_sonido(clase_animal):
    if issubclass(clase_animal, Animal):
        print("Creando sonido de animal")
    else:
        raise TypeError("Debe heredar de Animal")
crear_sonido(Perro) 