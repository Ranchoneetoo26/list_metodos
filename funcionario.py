class Funcionario:
    empresa = "Tecnolojjia"

    def __init__(self, nome):
        self.nome = nome

    @classmethod
    def alterar_empresa(cls, novo_nome_empresa):
        cls.empresa = novo_nome_empresa

    def __str__(self):
        return f"{self.nome} - Empresa: {Funcionario.empresa}"

func1 = Funcionario("Joao")
func2 = Funcionario("Maria")

print(func1)
print(func2)

Funcionario.alterar_empresa("Novo nome")

print("\nNome alterado:")
print(func1)
print(func2)