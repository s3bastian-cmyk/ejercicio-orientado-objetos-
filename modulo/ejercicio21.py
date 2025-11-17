class Fecha:
    def __init__(self, dia, mes, año):
        self.dia = dia
        self.mes = mes
        self.año = año
    @classmethod
    def desde_texto(cls, texto):
        dia, mes, año = map(int, texto.split('/'))
        return cls(dia, mes, año)
    @classmethod
    def hoy(cls):
        from datetime import date
        hoy = date.today()
        return cls(hoy.day, hoy.month, hoy.year)
    def __str__(self):
        return f"{self.dia:02d}/{self.mes:02d}/{self.año}"
fecha1 = Fecha(15, 3, 2024)
fecha2 = Fecha.desde_texto("20/12/2023")
fecha3 = Fecha.hoy()
print(fecha1) 
print(fecha2)  
print(fecha3)  