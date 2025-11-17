class Calculadora:
    def sumar(self, a, b, c=0):
        return a + b + c
calc = Calculadora()
print(calc.sumar(1, 2)) 
print(calc.sumar(1, 2, 3)) 