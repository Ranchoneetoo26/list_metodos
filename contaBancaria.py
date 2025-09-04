class ContaBancaria:
    def __init__(self, saldo_inicial):
        self._saldo = saldo_inicial

    @property
    def saldo(self):
        return self._saldo


    def depositar(self, valor):
        if valor > 0:
            self._saldo += valor
            print(f"Deposito de R${valor:.2f} realizado!")
        else:
            print("Valor de deposito deve ser positivo.")

    
    def sacar(self, valor):
        if valor > 0:
            if valor <= self._saldo:
                self._saldo -= valor
                print(f"Saque de R${valor:.2f} realizado!")
            else:
                print("Saldo insuficiente para o saque.")
        else:
            print("Valor de saque deve ser positivo.")


conta = ContaBancaria(1000.00) 

print(f"Saldo inicial: R${conta.saldo:.2f}")

conta.depositar(500.00) 
print(f"Saldo apos deposito: R${conta.saldo:.2f}")


conta.sacar(200.00)  
print(f"Saldo apos saque: R${conta.saldo:.2f}")

conta.sacar(1500.00)  
