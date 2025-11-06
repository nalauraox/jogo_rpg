def save_game(player):
    with open('save_file.txt', 'w') as file:
        file.write(f"{player.nome},{player.vida},{player.vida_max},{player.ataque},{player.defesa},{player.ouro},{player.xp},{player.nivel},{player.reliquias},{player.inventario}\n")

def load_game():
    try:
        with open('save_file.txt', 'r') as file:
            data = file.readline().strip().split(',')
            nome = data[0]
            vida = int(data[1])
            vida_max = int(data[2])
            ataque = int(data[3])
            defesa = int(data[4])
            ouro = int(data[5])
            xp = int(data[6])
            nivel = int(data[7])
            reliquias = int(data[8])
            inventario = eval(data[9])  # Caution: eval can be dangerous if the input is not controlled
            player = Jogador(nome)
            player.vida = vida
            player.vida_max = vida_max
            player.ataque = ataque
            player.defesa = defesa
            player.ouro = ouro
            player.xp = xp
            player.nivel = nivel
            player.reliquias = reliquias
            player.inventario = inventario
            return player
    except FileNotFoundError:
        print("No save file found.")
        return None
    except Exception as e:
        print(f"An error occurred while loading the game: {e}")
        return None