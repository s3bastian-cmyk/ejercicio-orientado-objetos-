class EmpleadoTiempoCompleto:
    def __init__(self, nombre, edad, identificacion, departamento, fecha_ingreso, salario_mensual):
        super().__init__(nombre, edad, identificacion, departamento, fecha_ingreso)
        if salario_mensual <= 0:
            raise ValueError("El salario debe ser positivo")
        self.salario_mensual = salario_mensual
    def calcular_salario_mensual(self):
        return self.salario_mensual
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Tipo: Tiempo Completo")
        print(f"Salario Mensual: ${self.salario_mensual:,.2f}")
        
