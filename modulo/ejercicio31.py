class Animal:
    pass
class Perro(Animal):
    pass
class Gato(Animal):
    pass
perro = Perro()
gato = Gato()
print(isinstance(perro, Perro))   
print(isinstance(perro, Animal))  
print(isinstance(perro, Gato))    
print(isinstance(gato, Gato))     
print(isinstance(gato, Animal))  
print(isinstance(gato, Perro))    
def alimentar_animal(animal):
    if isinstance(animal, Animal):
        print("Alimentando animal...")
    else:
        raise TypeError("Debe ser un Animal")
alimentar_animal(perro) 
