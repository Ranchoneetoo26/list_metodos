class Seguranca:
    def _criptografar_mensagem(self):
        return "protegida"

    def criptografar_e_exibir(self, frase):
        mensagem = self._criptografar_mensagem()
        print(f"A frase '{frase}' foi criptografada: {mensagem}")

if __name__ == "__main__":
    s = Seguranca()
    frase = input("Sua frase sera criptografada : ")
    s.criptografar_e_exibir(frase)