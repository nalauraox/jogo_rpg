# RPG MVC Project

## Overview
This project is a text-based RPG game structured using the Model-View-Controller (MVC) design pattern. The game allows players to choose a character, engage in combat with various enemies, and progress through different scenes.

## Project Structure
- **src/**: Contains the main application code.
  - **controllers/**: Manages game flow and scene transitions.
  - **models/**: Defines the player and enemy entities.
  - **views/**: Handles the user interface, specifically the command-line interface.
  - **services/**: Contains business logic for combat and AI behavior.
  - **repositories/**: Manages saving and loading game state.
  - **utils/**: Provides utility functions for various tasks.

- **tests/**: Contains unit tests for the application.
- **docs/**: Documentation related to the design and architecture of the project.
- **.gitignore**: Specifies files to be ignored by version control.
- **requirements.txt**: Lists project dependencies.
- **pyproject.toml**: Configuration file for the project.
- **README.md**: Documentation for the project.

## Setup Instructions
1. Clone the repository:
   ```
   git clone <repository-url>
   ```
2. Navigate to the project directory:
   ```
   cd rpg_mvc_project
   ```
3. Install the required dependencies:
   ```
   pip install -r requirements.txt
   ```
4. Run the game:
   ```
   python src/main.py
   ```

## Gameplay
- Choose your character from the available classes: Warrior, Mage, Rogue, or Cleric.
- Engage in combat with various enemies, utilizing your character's unique abilities.
- Progress through different scenes, each with its own challenges and rewards.

## Contributing
Contributions are welcome! Please submit a pull request or open an issue for any suggestions or improvements.

## License
This project is licensed under the MIT License. See the LICENSE file for more details.