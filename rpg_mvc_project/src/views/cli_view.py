class CLIView:
    def display_welcome(self, player_name):
        print(f"\n=== Bem-vindo, {player_name}! ===\n")

    def display_health(self, player_health, player_max_health):
        print(f"Vida: {player_health}/{player_max_health}")

    def display_enemy_health(self, enemy_name, enemy_health):
        print(f"{enemy_name} HP: {enemy_health}")

    def display_action_options(self):
        print("Escolha sua ação:")
        print("1. Atacar")
        print("2. Usar poção de vida")
        print("3. Usar habilidade especial")

    def display_invalid_action(self):
        print("Ação inválida. Tente novamente.")

    def display_combat_result(self, player_won, enemy_name):
        if player_won:
            print(f"\nVocê derrotou {enemy_name}!")
        else:
            print("\nVocê foi derrotado...")

    def display_level_up(self, new_level, new_max_health, new_attack, new_defense):
        print(f"\nVocê subiu para o nível {new_level}!")
        print(f"Vida máxima: {new_max_health}, Ataque: {new_attack}, Defesa: {new_defense}")

    def display_item_usage(self, item_name, amount, current_health, max_health):
        print(f"\nVocê usou {amount} {item_name} e sua vida atual é {current_health}/{max_health}.")