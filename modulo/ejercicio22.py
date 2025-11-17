class Matematicas:
    @staticmethod
    def es_par(numero):
        return numero % 2 == 0
    @staticmethod
    def factorial(n):
        if n <= 1:
            return 1
        return n * Matematicas.factorial(n - 1)
    @staticmethod
    def es_primo(numero):
        if numero < 2:
            return False
        for i in range(2, int(numero ** 0.5) + 1):
            if numero % i == 0:
                return False
        return True
print(Matematicas.es_par(10)) 
print(Matematicas.factorial(5)) 
print(Matematicas.es_primo(17))  