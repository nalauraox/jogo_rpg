class SceneController:
    def __init__(self, game_controller):
        self.game_controller = game_controller

    def transition_to_scene(self, scene_name):
        if scene_name == "vila_elder":
            self.vila_elder()
        elif scene_name == "floresta_sombria":
            self.floresta_sombria()
        elif scene_name == "catacumbas_perdidas":
            self.catacumbas_perdidas()
        elif scene_name == "castelo_sombras":
            self.castelo_sombras()
        else:
            print("Cenário desconhecido.")

    def vila_elder(self):
        print("\nCENÁRIO 0 — VILA ELDER")
        print("Você desperta em uma vila antiga cercada por neblina.")
        print("Um velho sábio se aproxima e diz: 'As Sombras Antigas retornaram ao castelo...'")
        print("Ele te entrega uma espada enferrujada e algumas poções antes de partir.")
        self.game_controller.player.inventario["pocao de vida"] += 1

    def floresta_sombria(self):
        print("\nCENÁRIO 1 — FLORESTA SOMBRIA")
        print("A neblina se adensa enquanto você caminha por uma floresta antiga.")
        print("As árvores sussurram e olhos brilham no escuro... algo te observa.")

    def catacumbas_perdidas(self):
        print("\nCENÁRIO 2 — CATACUMBAS PERDIDAS")
        print("Você entra em uma escadaria subterrânea coberta por teias e ossos.")
        print("Um vento frio sopra das profundezas... e o silêncio é mortal.")

    def castelo_sombras(self):
        print("\nCENÁRIO 3 — CASTELO DAS SOMBRAS ANTIGAS")
        print("Finalmente, diante do castelo coberto de trepadeiras e névoa negra,")
        print("você sente o peso das eras e a presença maligna que ali habita.")