class Persona:
    def __init__(self, nombre, edad):
        if not nombre or nombre.strip() == "":
            raise ValueError("El nombre no puede estar vacío")
        if not isinstance(edad, int):
            raise TypeError("La edad debe ser un número entero")
        if edad < 0:
            raise ValueError("La edad no puede ser negativa")
        if edad > 150:
            raise ValueError("La edad no puede ser mayor a 150 años")
        self.nombre = nombre.strip()
        self.edad = edad
   