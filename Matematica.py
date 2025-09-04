class Calculadora:
    @staticmethod
    def primo(resultado):
        if resultado < 2:
            return False
        for i in range(2, int(resultado ** 0.5) + 1):
            if resultado % i == 0:
                return False
        return True

if __name__ == "__main__":
    numero = int(input("Digite um número: "))
    resultado = Calculadora.primo(numero)
    print(resultado)