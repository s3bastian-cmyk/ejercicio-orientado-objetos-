from datetime import datetime
class Automovil:
    def __init__(self, marca, modelo, año, color="Blanco", kilometraje=0):
        if not marca or marca.strip() == "":
            raise ValueError("La marca es obligatoria")
        if not modelo or modelo.strip() == "":
            raise ValueError("El modelo es obligatorio")
        año_actual = datetime.now().year
        if not isinstance(año, int):
            raise TypeError("El año debe ser un número entero")
        if año < 1900 or año > año_actual + 1:
            raise ValueError(f"El año debe estar entre 1900 y {año_actual + 1}")
        if not isinstance(kilometraje, (int, float)):
            raise TypeError("El kilometraje debe ser un número")
        if kilometraje < 0:
            raise ValueError("El kilometraje no puede ser negativo")
        self.marca = marca.strip()
        self.modelo = modelo.strip()
        self.año = año
        self.color = color.strip()
        self.kilometraje = kilometraje
        self.encendido = False
    def __str__(self):
        return f"{self.marca} {self.modelo} {self.año} ({self.color}) - {self.kilometraje} km"
    def encender(self):
        if not self.encendido:
            self.encendido = True
            return f"El {self.marca} {self.modelo} está encendido"
        return "Ya está encendido"
    def apagar(self):
        if self.encendido:
            self.encendido = False
            return f"El {self.marca} {self.modelo} está apagado"
        return "Ya está apagado"
auto1 = Automovil("Toyota", "Corolla", 2020, "Rojo", 45000)
auto2 = Automovil("Honda", "Civic", 2022, "Azul")
auto3 = Automovil("Ford", "Mustang", 2023)
print("Automóviles creados:")
print(f"1. {auto1}")
print(f"2. {auto2}")
print(f"3. {auto3}")
print(f"\n{auto1.encender()}")
print(f"{auto1.apagar()}")
print("\nIntentando crear automóvil inválido...")
try:
    auto_invalido = Automovil("", "Modelo", 2020)
except ValueError as e:
    print(f"Error capturado: {e}")

try:
    auto_invalido = Automovil("Marca", "Modelo", 1800)
except ValueError as e:
    print(f"Error capturado: {e}")