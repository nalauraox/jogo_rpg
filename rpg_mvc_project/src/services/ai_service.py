class AIService:
    def __init__(self):
        pass

    def decide_action(self, enemy, player):
        if enemy.vida < enemy.vida_max * 0.3:
            return "retreat"
        elif player.vida < player.vida_max * 0.5:
            return "heal"
        else:
            return "attack"
#Python puro (nenhuma biblioteca externa) é chamado de Python vanilla#