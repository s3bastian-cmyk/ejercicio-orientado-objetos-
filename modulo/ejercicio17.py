class CuentaBanco:
    def __init__(self, titular, saldo=0):
        self.titular = titular
        self.saldo = saldo
    def obtener_saldo(self):
        return self.saldo
    def esta_activa(self):
        return self.saldo > 0
    def calcular_interes(self, tasa):
        return self.saldo * (tasa / 100)
cuenta = CuentaBanco("Ana", 1000)
saldo_actual = cuenta.obtener_saldo()
print(f"Saldo: ${saldo_actual}")
if cuenta.esta_activa():
    interes = cuenta.calcular_interes(5)
    print(f"Interés anual (5%): ${interes}")