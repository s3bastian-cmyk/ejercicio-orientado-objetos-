class CuentaBancaria:
    def __init__(self, numero_cuenta, saldo_inicial=0):
        self.numero_cuenta = numero_cuenta
        self.saldo = saldo_inicial
    def depositar(self, monto):
        if monto <= 0:
            return "El monto a depositar debe ser mayor que cero."
        self.saldo += monto
        return (
            f"Depósito exitoso de ${monto}. "
            f"El nuevo saldo de la cuenta {self.numero_cuenta} es ${self.saldo}."
        )
    def retirar(self, monto):
        if monto <= 0:
            return "El monto a retirar debe ser mayor que cero."
        if monto > self.saldo:
            return (
                f"No se puede retirar ${monto}. "
                f"El saldo disponible es ${self.saldo}."
            )
        self.saldo -= monto
        return (
            f"Retiro exitoso de ${monto}. "
            f"El saldo restante en la cuenta {self.numero_cuenta} es ${self.saldo}."
        )
    def mostrar_informacion(self):
        return (
            f"Cuenta Bancaria Nº {self.numero_cuenta}\n"
            f"Saldo actual: ${self.saldo}"
        )
