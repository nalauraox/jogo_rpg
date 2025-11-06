# Design Documentation for RPG MVC Project

## Project Overview
The RPG MVC Project is a text-based role-playing game (RPG) that follows the Model-View-Controller (MVC) architectural pattern. This design allows for a clear separation of concerns, making the codebase more maintainable and scalable.

## Architecture

### Model
The model layer is responsible for the game's data and business logic. It includes:
- **Player**: Represents the player character, including attributes such as health, attack, defense, and methods for leveling up and using items.
- **Enemy**: Represents the enemies in the game, with attributes for health and attack, and methods for dealing damage.

### View
The view layer handles the presentation of the game to the player. It includes:
- **CLIView**: Manages the command-line interface, displaying game information and interacting with the player through text-based prompts.

### Controller
The controller layer manages the flow of the game and user input. It includes:
- **GameController**: Oversees the overall game flow, including starting and ending the game.
- **SceneController**: Handles transitions between different game scenes and manages scene-specific logic.

### Services
Services provide additional functionality that supports the controllers and models:
- **CombatService**: Manages combat mechanics, including handling attacks and calculating damage.
- **AIService**: Implements enemy behavior and decision-making during combat.

### Repositories
Repositories handle data persistence:
- **SaveLoad**: Contains functions for saving and loading game state, including player progress and inventory.

### Utilities
Utility functions assist with various tasks throughout the game:
- **Helpers**: Provides utility functions for random number generation and input validation.

## Design Decisions
- **Separation of Concerns**: By using the MVC pattern, the project maintains a clear separation between data (models), user interface (views), and control logic (controllers).
- **Extensibility**: The architecture allows for easy addition of new features, such as new character classes or enemy types, without significant changes to existing code.
- **Testability**: The modular design facilitates unit testing, ensuring that individual components can be tested in isolation.

## Future Enhancements
- Implement a graphical user interface (GUI) to enhance user experience.
- Expand the game world with additional scenes and quests.
- Introduce multiplayer functionality for cooperative gameplay.

This design documentation serves as a guide for developers working on the RPG MVC Project, outlining the structure and rationale behind the design choices made during development.