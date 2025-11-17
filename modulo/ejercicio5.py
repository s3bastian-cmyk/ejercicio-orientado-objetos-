class Persona:
    def __init__(self, nombre_recibido):
        self.nombre = nombre_recibido
    def saludar(self):
        print(f"Hola, soy {self.nombre}")
    persona1 = ("Ana")
    persona2 = ("Carlos")
    persona1.saludar() 
    persona2.saludar() 