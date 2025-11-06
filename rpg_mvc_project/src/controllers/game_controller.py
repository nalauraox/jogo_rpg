class GameController:
    def __init__(self, player=None, scene_controller=None, view=None):
        # imports locais para evitar ciclos de importação
        if player is None:
            try:
                from models.player import Guerreiro

                player = Guerreiro("Herói")
            except Exception:
                player = None

        if scene_controller is None:
            try:
                from controllers.scene_controller import SceneController

                scene_controller = SceneController()
            except Exception:
                scene_controller = None

        if view is None:
            try:
                from views.cli_view import CLIView

                view = CLIView()
            except Exception:
                view = None

        self.player = player
        self.scene_controller = scene_controller
        self.view = view
        self.is_running = True

    def start_game(self):
        self.view.display_welcome_message()
        while self.is_running:
            self.scene_controller.run_current_scene(self.player)
            self.check_game_status()

    def check_game_status(self):
        if self.player.is_defeated():
            self.view.display_game_over()
            self.is_running = False
        elif self.player.has_completed_game():
            self.view.display_victory_message()
            self.is_running = False

    def end_game(self):
        self.view.display_goodbye_message()
        self.is_running = False