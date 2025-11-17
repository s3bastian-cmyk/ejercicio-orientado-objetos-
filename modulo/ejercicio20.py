class Usuario:
    def __init__(self, nombre, contraseña):
        self.nombre = nombre
        self.__contraseña = self.__encriptar(contraseña) 
    def __encriptar(self, texto):
        return ''.join(chr(ord(c) + 3) for c in texto)
    def verificar_contraseña(self, intento):
        return self.__encriptar(intento) == self.__contraseña
usuario = Usuario("ana", "secreto123")
print(usuario.verificar_contraseña("secreto123"))  