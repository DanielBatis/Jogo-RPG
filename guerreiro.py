from personagem import Personagem

class Guerreiro(Personagem):
    def __init__(self, nome, vida, ataque, defesa, arma=None):
        super().__init__(nome, vida, ataque, arma)
        self.defesa = defesa

    def exibir(self):
        print(f"Guerreiro = {self.nome}")
        print(f"Vida: {self.vida}/{self.vida_max}")
        print(f"Ataque: {self.ataque}")
        print(f"Defesa: {self.defesa}")
