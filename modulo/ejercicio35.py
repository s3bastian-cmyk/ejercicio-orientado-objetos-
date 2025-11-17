class Empleado:
    contador_empleados = 0
    def __init__(self, nombre, edad, identificacion, departamento, fecha_ingreso):
        super().__init__(nombre, edad, identificacion)
        self.departamento = departamento
        self.fecha_ingreso = fecha_ingreso
        Empleado.contador_empleados += 1
        self.numero_empleado = f"EMP-{Empleado.contador_empleados:04d}"
    def calcular_salario_mensual(self):
        raise NotImplementedError("Cada tipo de empleado debe implementar este método")
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Número de Empleado: {self.numero_empleado}")
        print(f"Departamento: {self.departamento}")
        print(f"Fecha de Ingreso: {self.fecha_ingreso}")
class TiempoCompleto(Empleado):
    def __init__(self, nombre, edad, identificacion, departamento, fecha_ingreso, salario_mensual):
        super().__init__(nombre, edad, identificacion, departamento, fecha_ingreso)
        self.salario_mensual = salario_mensual
    def calcular_salario_mensual(self):
        return self.salario_mensual
    def mostrar_info(self):
        super().mostrar_info()
        print(f"Salario Mensual: ${self.calcular_salario_mensual()}")

