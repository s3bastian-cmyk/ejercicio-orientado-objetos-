class CuentaBancaria:
    def __init__(self, titular, saldo_inicial=0):
        self.titular = titular
        self.saldo = saldo_inicial
        self.transacciones = []  
    def depositar(self, cantidad):
        if cantidad <= 0:
            print("Error: La cantidad debe ser positiva")
            return False
        self.saldo += cantidad
        self.transacciones.append(f"Depósito: +${cantidad}")
        print(f"Depósito exitoso. Nuevo saldo: ${self.saldo}")
        return True
    def retirar(self, cantidad):
        if cantidad <= 0:
            print("Error: La cantidad debe ser positiva")
            return False
        if cantidad > self.saldo:
            print(f"Error: Saldo insuficiente (Disponible: ${self.saldo})")
            return False
        self.saldo -= cantidad
        self.transacciones.append(f"Retiro: -${cantidad}")
        print(f"Retiro exitoso. Nuevo saldo: ${self.saldo}")
        return True
    def transferir(self, otra_cuenta, cantidad):
        if cantidad <= 0:
            print("Error: La cantidad debe ser positiva")
            return False
        if cantidad > self.saldo:
            print("Error: Saldo insuficiente")
            return False
        self.saldo -= cantidad
        self.transacciones.append(
            f"Transferencia enviada a {otra_cuenta.titular}: -${cantidad}"
        )
        otra_cuenta.saldo += cantidad
        otra_cuenta.transacciones.append(
            f"Transferencia recibida de {self.titular}: +${cantidad}"
        )
        print(f"Transferencia exitosa: ${cantidad} a {otra_cuenta.titular}")
        return True
    def ver_historial(self):
        print(f"\n{'=' * 50}")
        print(f"HISTORIAL DE TRANSACCIONES - {self.titular}")
        print(f"{'=' * 50}")
        if not self.transacciones:
            print("No hay transacciones registradas")
        else:
            for i, transaccion in enumerate(self.transacciones, 1):
                print(f"{i}. {transaccion}")
        print(f"Saldo actual: ${self.saldo}")
        print(f"{'=' * 50}\n")
cuenta_ana = CuentaBancaria("Ana García", 1000)
cuenta_luis = CuentaBancaria("Luis Pérez", 500)
cuenta_ana.depositar(500)
cuenta_ana.retirar(200)
cuenta_ana.transferir(cuenta_luis, 300)
cuenta_luis.depositar(100)
cuenta_ana.ver_historial()
cuenta_luis.ver_historial()