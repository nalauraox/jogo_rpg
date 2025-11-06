import random
import time

# Classe base para todos os jogadores
class Jogador:
    def __init__(self, nome):
        self.nome = nome
        self.vida_max = 120
        self.vida = 120
        self.ataque = 10
        self.defesa = 5
        self.ouro = 50
        self.xp = 0
        self.nivel = 1
        self.reliquias = 0
        self.inventario = {"pocao de vida": 2}
        self.cooldown = 0

    def ganhar_xp(self, quantidade):
        self.xp += quantidade
        while self.xp >= 100 * self.nivel:
            self.xp -= 100 * self.nivel
            self.nivel += 1
            self.vida_max += 20
            self.ataque += 5
            self.defesa += 3
            print(f"\nVocê subiu para o nível {self.nivel}!")
            print(f"Vida máxima: {self.vida_max}, Ataque: {self.ataque}, Defesa: {self.defesa}")

    def usar_pocao(self):
        if self.inventario.get("pocao de vida", 0) > 0:
            cura = 50
            self.vida = min(self.vida_max, self.vida + cura)
            self.inventario["pocao de vida"] -= 1
            print(f"\nVocê usou uma poção de vida e recuperou {cura} de vida! Vida atual: {self.vida}/{self.vida_max}")
        else:
            print("\nVocê não tem poções de vida!")

    def habilidade_especial(self, inimigo):
        raise NotImplementedError("Esta função deve ser implementada nas subclasses")

    def cooldown_habilidade(self):
        if self.cooldown > 0:
            self.cooldown -= 1

# Subclasses de personagens
class Guerreiro(Jogador):
    def __init__(self, nome):
        super().__init__(nome)
        self.vida_max = 150
        self.vida = 150
        self.ataque = 20
        self.defesa = 15
        self.inventario["pocao de vida"] = 3

    def habilidade_especial(self, inimigo):
        if self.cooldown == 0:
            dano = self.ataque * 2
            inimigo.vida -= dano
            self.cooldown = 3
            print(f"\n{self.nome} usou Golpe Poderoso causando {dano} de dano!")
        else:
            print(f"\nGolpe Poderoso está em cooldown por {self.cooldown} turno(s).")

class Mago(Jogador):
    def __init__(self, nome):
        super().__init__(nome)
        self.vida_max = 80
        self.vida = 80
        self.ataque = 30
        self.defesa = 5
        self.inventario["pocao de vida"] = 2

    def habilidade_especial(self, inimigo):
        if self.cooldown == 0:
            dano = int(self.ataque * 2.5)
            inimigo.vida -= dano
            self.cooldown = 4
            print(f"\n{self.nome} lançou Bola de Fogo causando {dano} de dano!")
        else:
            print(f"\nBola de Fogo está em cooldown por {self.cooldown} turno(s).")

class Ladino(Jogador):
    def __init__(self, nome):
        super().__init__(nome)
        self.vida_max = 90
        self.vida = 90
        self.ataque = 25
        self.defesa = 8
        self.inventario["pocao de vida"] = 2

    def habilidade_especial(self, inimigo):
        if self.cooldown == 0:
            chance_critico = 0.7
            dano = self.ataque
            if random.random() < chance_critico:
                dano *= 3
                print(f"\n{self.nome} realizou um ataque crítico surpresa!")
            inimigo.vida -= int(dano)
            self.cooldown = 3
            print(f"{self.nome} usou Ataque Surpresa causando {int(dano)} de dano!")
        else:
            print(f"\nAtaque Surpresa está em cooldown por {self.cooldown} turno(s).")

class Clerigo(Jogador):
    def __init__(self, nome):
        super().__init__(nome)
        self.vida_max = 110
        self.vida = 110
        self.ataque = 15
        self.defesa = 12
        self.inventario["pocao de vida"] = 3

    def habilidade_especial(self, inimigo=None):
        if self.cooldown == 0:
            cura = 40
            self.vida = min(self.vida_max, self.vida + cura)
            self.cooldown = 4
            print(f"\n{self.nome} usou Cura Divina e recuperou {cura} de vida!")
        else:
            print(f"\nCura Divina está em cooldown por {self.cooldown} turno(s).")

# Classe para inimigos
class Inimigo:
    def __init__(self, nome, vida, ataque, xp, ouro):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque
        self.xp = xp
        self.ouro = ouro

# Função de combate com IA opcional
def combate(jogador, inimigo, usar_ia=False):
    print(f"\nCombate iniciado: {jogador.nome} vs {inimigo.nome}")
    while jogador.vida > 0 and inimigo.vida > 0:
        print(f"\n{jogador.nome}: {jogador.vida}/{jogador.vida_max} HP (Cooldown habilidade: {jogador.cooldown})")
        print(f"{inimigo.nome}: {inimigo.vida} HP")
        
        if usar_ia:
            # IA simples: usar habilidade se disponível e vida alta, senão atacar, usar poção se HP < 50%
            if jogador.vida < jogador.vida_max * 0.5 and jogador.inventario.get("pocao de vida", 0) > 0:
                acao = "2"
            elif jogador.cooldown == 0:
                acao = "3"
            else:
                acao = "1"
            print(f"[IA] Escolheu ação {acao}")
        else:
            print("1. Atacar")
            print("2. Usar poção de vida")
            print("3. Usar habilidade especial")
            acao = input("Escolha sua ação: ")

        if acao == "1":
            dano = max(0, jogador.ataque - random.randint(0, 5))
            inimigo.vida -= dano
            print(f"\nVocê causou {dano} de dano em {inimigo.nome}.")
        elif acao == "2":
            jogador.usar_pocao()
        elif acao == "3":
            jogador.habilidade_especial(inimigo)
        else:
            print("Ação inválida.")

        if inimigo.vida > 0:
            dano_inimigo = max(0, inimigo.ataque - jogador.defesa // 2)
            jogador.vida -= dano_inimigo
            print(f"{inimigo.nome} atacou e causou {dano_inimigo} de dano em você.")

        jogador.cooldown_habilidade()
        time.sleep(1)

    if jogador.vida > 0:
        print(f"\nVocê derrotou {inimigo.nome}!")
        jogador.ganhar_xp(inimigo.xp)
        jogador.ouro += inimigo.ouro
        print(f"Recompensas: +{inimigo.xp} XP, +{inimigo.ouro} ouro.")
        return True
    else:
        print("\nVocê foi derrotado...")
        return False

# Cenários
def vila_elder(jogador):
    print("\nCENÁRIO 0 — VILA ELDER")
    print("Você desperta em uma vila antiga cercada por neblina.")
    print("Um velho sábio se aproxima e diz: 'As Sombras Antigas retornaram ao castelo...'")
    print("Ele te entrega uma espada enferrujada e algumas poções antes de partir.")
    jogador.inventario["pocao de vida"] += 1
    input("Pressione ENTER para seguir em direção à floresta...")
    return True

def floresta_sombria(jogador, usar_ia=False):
    print("\nCENÁRIO 1 — FLORESTA SOMBRIA")
    print("A neblina se adensa enquanto você caminha por uma floresta antiga.")
    print("As árvores sussurram e olhos brilham no escuro... algo te observa.")
    input("Pressione ENTER para continuar...")

    inimigo1 = Inimigo("Lobo das Sombras", 40, 10, 40, 30)
    inimigo2 = Inimigo("Espírito Errante", 35, 12, 50, 35)

    print("\nUm Lobo das Sombras aparece entre as névoas!")
    if not combate(jogador, inimigo1, usar_ia=usar_ia): return False
    print("\nEnquanto você respira aliviado, um Espírito Errante surge do nada!")
    if not combate(jogador, inimigo2, usar_ia=usar_ia): return False

    print("\nApós derrotar as criaturas, você encontra um amuleto brilhante.")
    jogador.vida = min(jogador.vida_max, jogador.vida + 30)
    jogador.ouro += 40
    jogador.ganhar_xp(50)
    input("Pressione ENTER para seguir para o próximo local...")
    return True

def catacumbas_perdidas(jogador, usar_ia=False):
    print("\nCENÁRIO 2 — CATACUMBAS PERDIDAS")
    print("Você entra em uma escadaria subterrânea coberta por teias e ossos.")
    print("Um vento frio sopra das profundezas... e o silêncio é mortal.")
    input("Pressione ENTER para continuar...")

    inimigo1 = Inimigo("Esqueleto Guerreiro", 50, 14, 60, 50)
    inimigo2 = Inimigo("Múmia Ancestral", 60, 18, 80, 60)

    print("\nUm Esqueleto Guerreiro empunha sua espada oxidada!")
    if not combate(jogador, inimigo1, usar_ia=usar_ia): return False
    print("\nUma Múmia Ancestral desperta das sombras!")
    if not combate(jogador, inimigo2, usar_ia=usar_ia): return False

    print("\nNo centro das catacumbas, você encontra um fragmento de relíquia.")
    jogador.reliquias += 1
    jogador.ouro += 70
    jogador.ganhar_xp(80)
    input("Pressione ENTER para prosseguir ao castelo...")
    return True

def castelo_sombras(jogador, usar_ia=False):
    print("\nCENÁRIO 3 — CASTELO DAS SOMBRAS ANTIGAS")
    print("Finalmente, diante do castelo coberto de trepadeiras e névoa negra,")
    print("você sente o peso das eras e a presença maligna que ali habita.")
    input("Pressione ENTER para adentrar...")

    chefe = Inimigo("Senhor das Sombras", 150, 25, 200, 150)
    print("\nO Senhor das Sombras aparece, envolto em energia negra!")
    if not combate(jogador, chefe, usar_ia=usar_ia): return False

    print("\nVocê derrotou o Senhor das Sombras e trouxe paz para a região!")
    print("Parabéns, herói do Castelo das Sombras Antigas!")
    return True

# Escolher personagem
def escolher_personagem():
    print("Escolha seu personagem:")
    print("1 - Guerreiro: Força bruta e resistência.")
    print("2 - Mago: Ataques mágicos poderosos, porém frágil.")
    print("3 - Ladino: Ágil, com chance de ataque crítico alto.")
    print("4 - Clérigo: Suporte e cura, equilíbrio entre ataque e defesa.")
    opcao = input("Digite o número da sua escolha: ")
    nome = input("Digite o nome do seu personagem: ")
    if opcao == "1": return Guerreiro(nome)
    elif opcao == "2": return Mago(nome)
    elif opcao == "3": return Ladino(nome)
    elif opcao == "4": return Clerigo(nome)
    else:
        print("Opção inválida! Você será um Guerreiro por padrão.")
        return Guerreiro(nome)

# Função principal do jogo
def main():
    print("\n=== Castelo das Sombras Antigas ===\n")
    jogador = escolher_personagem()
    print(f"\nBem-vindo, {jogador.nome} o {jogador.__class__.__name__}!\n")

    modo_ia = input("Deseja que a IA jogue por você? (s/n): ").lower() == "s"

    if not vila_elder(jogador): print("Fim de jogo."); return
    if not floresta_sombria(jogador, usar_ia=modo_ia): print("Fim de jogo."); return
    if not catacumbas_perdidas(jogador, usar_ia=modo_ia): print("Fim de jogo."); return
    if not castelo_sombras(jogador, usar_ia=modo_ia): print("Fim de jogo."); return

    print("\nObrigado por jogar! Seu progresso foi salvo.")

if __name__ == "__main__":
    main()
