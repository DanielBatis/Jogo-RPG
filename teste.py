from arma import Arma
from pocao import Pocao
from guerreiro import Guerreiro
from mago import Mago
from arqueiro import Arqueiro
from personagem import Batalha, Ataque_Forte, Bola_De_Fogo
from goblin import criar_goblin_padrao
from monstro import Orc


espada = Arma('Espada', 15)
cajado = Arma('Cajado', 12)
arco = Arma('Arco Longo', 10)


aragorn = Guerreiro('Aragorn', 70, 65, 50, espada)
merlyn = Mago('Merlyn', 55, 30, 80, cajado)
oliver = Arqueiro('Oliver', 60, 45, 85, arco)

goblin = criar_goblin_padrao('Goblin Padrão')
orc = Orc()


aragorn.aprender(Ataque_Forte())
merlyn.aprender(Bola_De_Fogo())


print('\n=== 1) GUERREIRO vs GOBLIN ===\n')
Batalha(aragorn, goblin).iniciar()

print('\n=== 2) MAGO usando BOLA DE FOGO no GOBLIN ===\n')
merlyn.usar_habilidade('Bola de Fogo', goblin)

print('\n=== 3) ARQUEIRO vs ORC ===\n')
Batalha(oliver, orc).iniciar()
