class Persona:
    def __init__(self, nombre, edad):
        self.nombre = nombre
        self.edad = edad
    def presentarse(self):
        mensaje = (
            f"Hola, mi nombre es {self.nombre}.\n"
            f"Tengo {self.edad} años y estoy muy feliz de conocerte."
        )
        return mensaje