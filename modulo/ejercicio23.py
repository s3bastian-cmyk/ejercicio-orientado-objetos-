class CuentaBancaria:
    _contador_cuentas = 0
    def __init__(self, titular, saldo_inicial=0):
        if not titular or titular.strip() == "":
            raise ValueError("El titular es obligatorio")
        if saldo_inicial < 0:
            raise ValueError("El saldo inicial no puede ser negativo")
        CuentaBancaria._contador_cuentas += 1
        self.numero_cuenta = f"CTA-{CuentaBancaria._contador_cuentas:05d}"
        self.titular = titular.strip()
        self._saldo = saldo_inicial 
        self.activa = True
        self._transacciones = []  
        if saldo_inicial > 0:
            self._transacciones.append({
                'tipo': 'Apertura',
                'monto': saldo_inicial,
                'saldo_resultante': self._saldo
            })
    def _validar_monto(self, monto, operacion="operación"):
        if not isinstance(monto, (int, float)):
            raise TypeError(f"El monto debe ser un número para {operacion}")
        if monto <= 0:
            raise ValueError(f"El monto debe ser positivo para {operacion}")
        return True
    def depositar(self, monto):
        if not self.activa:
            raise ValueError("La cuenta está inactiva")
        self._validar_monto(monto, "depósito")
        self._saldo += monto
        self._transacciones.append({
            'tipo': 'Depósito',
            'monto': monto,
            'saldo_resultante': self._saldo
        })
        print(f"✔ Depósito exitoso: +${monto:,.2f}")
        print(f"  Nuevo saldo: ${self._saldo:,.2f}")
        return True
    def retirar(self, monto):
        if not self.activa:
            raise ValueError("La cuenta está inactiva")
        self._validar_monto(monto, "retiro")
        if monto > self._saldo:
            raise ValueError(f"Saldo insuficiente. Disponible: ${self._saldo:,.2f}")
        self._saldo -= monto
        self._transacciones.append({
            'tipo': 'Retiro',
            'monto': -monto,
            'saldo_resultante': self._saldo
        })
        print(f"✔ Retiro exitoso: -${monto:,.2f}")
        print(f"  Nuevo saldo: ${self._saldo:,.2f}")
        return True
    def transferir(self, cuenta_destino, monto):
        if not self.activa:
            raise ValueError("Tu cuenta está inactiva")
        if not cuenta_destino.activa:
            raise ValueError("La cuenta destino está inactiva")
        self._validar_monto(monto, "transferencia")
        if monto > self._saldo:
            raise ValueError(f"Saldo insuficiente. Disponible: ${self._saldo:,.2f}")
        self._saldo -= monto
        self._transacciones.append({
            'tipo': f'Transferencia a {cuenta_destino.numero_cuenta}',
            'monto': -monto,
            'saldo_resultante': self._saldo
        })
        cuenta_destino._saldo += monto
        cuenta_destino._transacciones.append({
            'tipo': f'Transferencia de {self.numero_cuenta}',
            'monto': monto,
            'saldo_resultante': cuenta_destino._saldo
        })
        print(f"✔ Transferencia exitosa: ${monto:,.2f}")
        print(f"  De: {self.numero_cuenta} → A: {cuenta_destino.numero_cuenta}")
        print(f"  Tu nuevo saldo: ${self._saldo:,.2f}")
        return True
    @property
    def saldo(self):
        return self._saldo
    def calcular_interes(self, tasa_anual, meses=12):
        if not self.activa:
            return 0
        tasa_mensual = tasa_anual / 100 / 12
        interes = self._saldo * tasa_mensual * meses
        return round(interes, 2)
    def ver_estado_cuenta(self):
        print("\n" + "=" * 60)
        print("ESTADO DE CUENTA")
        print("=" * 60)
        print(f"Número de Cuenta: {self.numero_cuenta}")
        print(f"Titular: {self.titular}")
        print(f"Saldo Actual: ${self._saldo:,.2f}")
        print(f"Estado: {'ACTIVA' if self.activa else 'INACTIVA'}")
        print(f"Total Transacciones: {len(self._transacciones)}")
        print("=" * 60)
    def ver_historial(self, ultimas=None):
        print("\n" + "=" * 60)
        print(f"HISTORIAL DE TRANSACCIONES - {self.numero_cuenta}")
        print("=" * 60)
        transacciones = self._transacciones if ultimas is None else self._transacciones[-ultimas:]
        if not transacciones:
            print("No hay transacciones registradas")
        else:
            for i, trans in enumerate(transacciones, 1):
                signo = "+" if trans['monto'] >= 0 else ""
                print(f"{i}. {trans['tipo']}: {signo}${trans['monto']:,.2f}")
                print(f"   Saldo resultante: ${trans['saldo_resultante']:,.2f}")
        print("=" * 60)
    def __str__(self):
        return f"Cuenta {self.numero_cuenta} - {self.titular}: ${self._saldo:,.2f}"
    def __repr__(self):
        return f"CuentaBancaria('{self.titular}', {self._saldo})"
print("SISTEMA BANCARIO - DEMOSTRACIÓN\n")
cuenta1 = CuentaBancaria("Ana García", 1000)
cuenta2 = CuentaBancaria("Luis Pérez", 500)
cuenta3 = CuentaBancaria("María Torres")
print("\nCuentas creadas:")
print(f" {cuenta1}")
print(f" {cuenta2}")
print(f" {cuenta3}")
print("\n--- OPERACIONES ---")
cuenta1.depositar(500)
cuenta1.retirar(200)
cuenta1.transferir(cuenta2, 300)
cuenta2.depositar(100)
cuenta1.ver_estado_cuenta()
cuenta2.ver_estado_cuenta()
cuenta1.ver_historial()
cuenta2.ver_historial()
interes = cuenta1.calcular_interes(5, 12)
print(f"\nInterés anual (5%) para {cuenta1.numero_cuenta}: ${interes:,.2f}")
