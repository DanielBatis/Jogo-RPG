class Monstro:
    def __init__(self, nome, vida, ataque, arma=None):
        self.nome = nome
        self.vida = vida
        self.vida_max = vida
        self.ataque = ataque
        self.arma = arma
        self.defesa = 0

    def esta_vivo(self):
        return self.vida > 0

    def receber_dano(self, dano):
        dano_recebido = dano - self.defesa
        if dano_recebido < 0:
            dano_recebido = 0
        self.vida -= dano_recebido
        if self.vida < 0:
            self.vida = 0
        print(f"{self.nome} recebeu {dano_recebido}. Vida: {self.vida}/{self.vida_max}")

    def atacar(self, alvo):
        dano = self.ataque + (self.arma.dano if self.arma else 0)
        print(f"{self.nome} ataca causando {dano}")
        alvo.receber_dano(dano)

class Goblin(Monstro):
    def __init__(self):
        super().__init__('Goblin Padrão', 60, 55)
        self.defesa = 40

class Orc(Monstro):
    def __init__(self):
        super().__init__('Orc', 55, 60)
        self.defesa = 30

    def atacar(self, alvo):
        print(f"{self.nome} entra em fúria!")
        super().atacar(alvo)
        super().atacar(alvo)
