class Player:
    def __init__(self, name):
        self.name = name
        self.max_health = 120
        self.health = 120
        self.attack = 10
        self.defense = 5
        self.gold = 50
        self.experience = 0
        self.level = 1
        self.relics = 0
        self.inventory = {"health_potion": 2}
        self.cooldown = 0

    def gain_experience(self, amount):
        self.experience += amount
        while self.experience >= 100 * self.level:
            self.experience -= 100 * self.level
            self.level += 1
            self.max_health += 20
            self.attack += 5
            self.defense += 3
            print(f"\n{self.name} leveled up to level {self.level}!")
            print(f"Max Health: {self.max_health}, Attack: {self.attack}, Defense: {self.defense}")

    def use_health_potion(self):
        if self.inventory.get("health_potion", 0) > 0:
            heal_amount = 50
            self.health = min(self.max_health, self.health + heal_amount)
            self.inventory["health_potion"] -= 1
            print(f"\n{self.name} used a health potion and recovered {heal_amount} health! Current health: {self.health}/{self.max_health}")
        else:
            print("\nNo health potions available!")

    def special_ability(self, enemy):
        raise NotImplementedError("This method should be implemented in subclasses")

    def cooldown_special_ability(self):
        if self.cooldown > 0:
            self.cooldown -= 1