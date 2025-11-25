class Arma:
    def __init__(self, nome, dano):
        self.nome = nome
        self.dano = dano

    def exibir(self):
        print(f"Arma = {self.nome} | Dano = {self.dano}")
