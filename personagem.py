import random
from pocao import Pocao

def rolar_dado(lados=6):
    return random.randint(1, lados)

class Habilidade:
    def __init__(self, nome):
        self.nome = nome
    def usar(self, usuario, alvo):
        pass

class Ataque_Forte(Habilidade):
    def __init__(self):
        super().__init__('Ataque Forte')
    def usar(self, usuario, alvo):
        dano = usuario.ataque + (usuario.arma.dano if usuario.arma else 0)
        dano = int(dano * 1.5)
        print(f"{usuario.nome} usa {self.nome} causando {dano}!")
        alvo.receber_dano(dano)

class Bola_De_Fogo(Habilidade):
    def __init__(self):
        super().__init__('Bola de Fogo')
    def usar(self, usuario, alvo):
        if hasattr(usuario, 'magia'):
            dano = usuario.magia + 10
        else:
            dano = usuario.ataque + 5
        print(f"{usuario.nome} lança {self.nome} causando {dano}!")
        alvo.receber_dano(dano)

class Personagem:
    def __init__(self, nome, vida, ataque, arma=None):
        self.nome = nome
        self.vida = vida            
        self.vida_max = vida      
        self.ataque = ataque
        self.arma = arma
        self.inventario = []
        self.habilidades = []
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

    def receber_cura(self, qtd):
        if self.vida == self.vida_max:
            print(f"{self.nome} já está com vida cheia.")
            return
        antes = self.vida
        self.vida += qtd
        if self.vida > self.vida_max:
            self.vida = self.vida_max
        print(f"{self.nome} curou {self.vida - antes}. Vida: {self.vida}/{self.vida_max}")

    def adicionar_item(self, item):
        self.inventario.append(item)
        print(f"{item.nome} adicionado ao inventário de {self.nome}.")

    def usar_pocao(self):
        for item in list(self.inventario):
            if isinstance(item, Pocao):
                if self.vida == self.vida_max:
                    print(f"{self.nome} já está com vida cheia. Não usou {item.nome}.")
                    return
                self.inventario.remove(item)
                print(f"{self.nome} usou {item.nome}")
                self.receber_cura(item.cura)
                return
        print(f"{self.nome} não tem poção.")

    def aprender(self, habilidade):
        self.habilidades.append(habilidade)
        print(f"{self.nome} aprendeu {habilidade.nome}")

    def usar_habilidade(self, nome, alvo):
        for h in self.habilidades:
            if h.nome == nome:
                h.usar(self, alvo)
                return
        print(f"{self.nome} não conhece {nome}")

    def atacar(self, alvo):
        dano = self.ataque + (self.arma.dano if self.arma else 0)
        dano += rolar_dado(6) - 3
        print(f"{self.nome} ataca causando {dano}!")
        alvo.receber_dano(dano)

    def exibir(self):
        print(f"Nome: {self.nome}") 
        print(f"Vida: {self.vida}/{self.vida_max}")
        print(f"Ataque: {self.ataque}")
        print(f"Defesa: {self.defesa}")
        if self.arma:
            print(f"Arma: {self.arma.nome} ({self.arma.dano})")

class Batalha:
    def __init__(self, p1, p2):
        self.p1 = p1
        self.p2 = p2
    def iniciar(self):
        turno = 1
        print('\n===== BATALHA =====')
        while self.p1.esta_vivo() and self.p2.esta_vivo():
            print(f'\n--- Turno {turno} ---')
            self.p1.atacar(self.p2)
            if not self.p2.esta_vivo():
                break
            self.p2.atacar(self.p1)
            turno += 1
        print('===== FIM =====')
        vencedor = self.p1 if self.p1.esta_vivo() else self.p2
        print(f'Vencedor: {vencedor.nome}')
