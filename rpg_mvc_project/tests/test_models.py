import unittest
from src.models.player import Player
from src.models.enemy import Enemy

class TestPlayerModel(unittest.TestCase):
    def setUp(self):
        self.player = Player("Hero")

    def test_initial_attributes(self):
        self.assertEqual(self.player.name, "Hero")
        self.assertEqual(self.player.vida_max, 120)
        self.assertEqual(self.player.vida, 120)
        self.assertEqual(self.player.ataque, 10)
        self.assertEqual(self.player.defesa, 5)
        self.assertEqual(self.player.ouro, 50)
        self.assertEqual(self.player.xp, 0)
        self.assertEqual(self.player.nivel, 1)
        self.assertEqual(self.player.reliquias, 0)
        self.assertEqual(self.player.inventario["pocao de vida"], 2)

    def test_ganhar_xp(self):
        self.player.ganhar_xp(150)
        self.assertEqual(self.player.nivel, 2)
        self.assertEqual(self.player.vida_max, 140)
        self.assertEqual(self.player.ataque, 15)
        self.assertEqual(self.player.defesa, 8)

    def test_usar_pocao(self):
        self.player.vida = 50
        self.player.usar_pocao()
        self.assertEqual(self.player.vida, 100)
        self.assertEqual(self.player.inventario["pocao de vida"], 1)

class TestEnemyModel(unittest.TestCase):
    def setUp(self):
        self.enemy = Enemy("Goblin", 30, 5, 20, 10)

    def test_initial_attributes(self):
        self.assertEqual(self.enemy.nome, "Goblin")
        self.assertEqual(self.enemy.vida, 30)
        self.assertEqual(self.enemy.ataque, 5)
        self.assertEqual(self.enemy.xp, 20)
        self.assertEqual(self.enemy.ouro, 10)

if __name__ == '__main__':
    unittest.main()