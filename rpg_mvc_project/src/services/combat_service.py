class CombatService:
    def __init__(self):
        pass

    def attack(self, attacker, defender):
        damage = max(0, attacker.attack - (defender.defense // 2))
        defender.health -= damage
        return damage

    def use_item(self, player, item):
        if item in player.inventory and player.inventory[item] > 0:
            player.inventory[item] -= 1
            if item == "health_potion":
                heal_amount = 50
                player.health = min(player.max_health, player.health + heal_amount)
                return heal_amount
        return 0

    def special_ability(self, player, enemy):
        if player.cooldown == 0:
            damage = player.special_attack(enemy)
            player.cooldown = player.get_ability_cooldown()
            return damage
        return 0

    def resolve_combat(self, player, enemy):
        while player.health > 0 and enemy.health > 0:
            damage_to_enemy = self.attack(player, enemy)
            if enemy.health > 0:
                damage_to_player = self.attack(enemy, player)
        return player.health > 0  # Returns True if player wins, False otherwise