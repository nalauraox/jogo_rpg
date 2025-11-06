import unittest
from src.models.player import Player
from src.models.enemy import Enemy
from src.services.combat_service import CombatService

class TestCombat(unittest.TestCase):

    def setUp(self):
        self.player = Player("Hero")
        self.enemy = Enemy("Goblin", 50, 10, 20, 10)
        self.combat_service = CombatService()

    def test_player_attack_enemy(self):
        initial_enemy_health = self.enemy.health
        damage = self.player.attack - self.enemy.defense // 2
        self.combat_service.attack(self.player, self.enemy)
        self.assertEqual(self.enemy.health, initial_enemy_health - damage)

    def test_enemy_attack_player(self):
        initial_player_health = self.player.health
        damage = self.enemy.attack - self.player.defense // 2
        self.combat_service.attack(self.enemy, self.player)
        self.assertEqual(self.player.health, initial_player_health - damage)

    def test_player_heal(self):
        self.player.health = 30
        self.player.use_health_potion()
        self.assertGreater(self.player.health, 30)

    def test_enemy_defeated(self):
        self.enemy.health = 5
        self.combat_service.attack(self.player, self.enemy)
        self.assertTrue(self.enemy.is_defeated())

if __name__ == '__main__':
    unittest.main()