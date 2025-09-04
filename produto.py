class Produto:
    def __init__(self, nome, preco):
        self.nome = nome
        self.preco = preco


    def __str__(self):
        return f"nome: {self.nome}, preco: {self.preco}"
    
    def __eq__(self, outro):
        if isinstance(outro, Produto):
            return self.preco == outro.preco  
        return False  

produto1 = Produto("bola", 25)
produto2 = Produto("camiseta", 80)
produto3 = Produto("shorts", 45)

print(produto1)
print(produto2)
print(produto3)

print(f"bola e camiseta sao iguais? {produto1 == produto2}")
print(f"bola e bola sao iguais? {produto1 == produto3}")

