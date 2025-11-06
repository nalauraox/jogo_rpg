class Enemy:
    def __init__(self, nome, vida, ataque, xp, ouro):
        self.nome = nome
        self.vida = vida
        self.ataque = ataque
        self.xp = xp
        self.ouro = ouro

    def atacar(self, jogador):
        dano = max(0, self.ataque - jogador.defesa // 2)
        jogador.vida -= dano
        return dano

    def esta_vivo(self):
        return self.vida > 0