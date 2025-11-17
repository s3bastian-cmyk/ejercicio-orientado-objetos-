class Persona:
    def __init__(self, nombre, edad, identificacion):
        if not nombre or nombre.strip() == "":
            raise ValueError("El nombre es obligatorio")
        if edad < 18:
            raise ValueError("Debe ser mayor de edad")
        self.nombre = nombre.strip()
        self.edad = edad
        self.identificacion = identificacion
    def mostrar_info(self):
        print(f"{'='*50}")
        print(f"Nombre: {self.nombre}")
        print(f"Edad: {self.edad} años")
        print(f"ID: {self.identificacion}")
        print(f"{'='*50}")
persona = Persona("Ana Gómez", 28, "A12345678")
persona.mostrar_info()
