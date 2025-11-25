from personagem import Personagem

class Arqueiro(Personagem):
    def __init__(self, nome, vida, ataque, precisao, arma=None):
        super().__init__(nome, vida, ataque, arma)
        self.precisao = precisao

    def atacar(self, alvo):
        dano = int((self.ataque + (self.arma.dano if self.arma else 0)) * (1 + self.precisao / 100))
        print(f"{self.nome} dispara causando {dano}!")
        alvo.receber_dano(dano)

    def exibir(self):
        print(f"Arqueiro = {self.nome}")
        print(f"Vida: {self.vida}/{self.vida_max}")
        print(f"Precisão: {self.precisao}")
