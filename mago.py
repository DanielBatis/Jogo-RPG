from personagem import Personagem

class Mago(Personagem):
    def __init__(self, nome, vida, ataque, magia, arma=None):
        super().__init__(nome, vida, ataque, arma)
        self.magia = magia

    def exibir(self):
        print(f"Mago = {self.nome}")
        print(f"Vida: {self.vida}/{self.vida_max}")
        print(f"Ataque: {self.ataque}")
        print(f"Magia: {self.magia}")
