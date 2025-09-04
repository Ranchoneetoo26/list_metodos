class Mensagem:
    def enviar(self, conteudo, destinatario):
        if isinstance(conteudo, str):
            print(f"Enviando mensagem para {destinatario}: '{conteudo}'")
        elif isinstance(conteudo, int):
            print(f"Enviando número {conteudo} para {destinatario}")
        else:
            print("Tipo de conteúdo não suportado.")

if __name__ == "__main__":
    m = Mensagem()
    m.enviar("Ola, tudo bem?", "Antonio")
    m.enviar(12345, "Maria")