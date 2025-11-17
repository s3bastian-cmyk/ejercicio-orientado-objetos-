class Usuario:
    def __init__(self, nombre, **datos_extra):
        self.nombre = nombre
        self.datos = datos_extra
    def mostrar_info(self):
        print(f"Usuario: {self.nombre}")
        for clave, valor in self.datos.items():
            print(f"  {clave}: {valor}")
user1 = Usuario("Ana", edad=25, ciudad="Madrid", premium=True)
user2 = Usuario("Carlos", edad=30, email="carlos@email.com")

user1.mostrar_info()