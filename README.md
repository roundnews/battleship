# Battleship

A modern, cross-platform implementation of the classic Battleship game featuring a clean GUI, multi-language support, and comprehensive debugging capabilities.

## Features

- **Cross-platform GUI**: Built with Pyglet for native performance on Windows, macOS, and Linux
- **Multi-language support**: Romanian and English interfaces
- **Persistent highscores**: JSON-based leaderboard with player statistics
- **Advanced debugging**: Optional detailed game logs for analysis
- **Ship destruction visualization**: Highlighted destroyed ship cells
- **Responsive UI**: Hover effects and visual feedback
- **Automatic ship placement**: Intelligent computer opponent setup

## Installation

### Prerequisites
- Python 3.7+
- Modern graphics card with OpenGL 2.1+ support

### Quick Setup
```bash
# Clone repository
git clone https://github.com/yourusername/battleship.git
cd battleship

# Run setup script (creates virtual environment and installs dependencies)
./start_battleship.sh
```

### Manual Installation
```bash
# Create virtual environment
python3 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install pyglet numpy pillow

# Run the game
python battleship_pyglet.py
```

## Usage

### Starting the Game
```bash
./start_battleship.sh  # Recommended
# or
python battleship_pyglet.py
```

### Controls
- **Left Click**: Place ships or fire shots
- **Right Click**: Rotate ships during placement (Ctrl+click on macOS)
- **Mouse**: Hover for visual feedback
- **Language Button**: Switch interface language

### Debug Mode
To enable detailed logging, edit `battleship_highscore.json`:
```json
{
  "debug": true,
  "players": [...]
}
```

## Gameplay

### Rules
1. **Ship Placement**: Manually place 4 ships on your 9x9 grid
2. **Combat**: Take turns firing at opponent's ships
3. **Victory**: First to destroy all enemy ships wins

### Ships
- **Battleship**: 4 cells
- **Cruiser**: 3 cells
- **Destroyer**: 2 cells
- **Submarine**: 1 cell

### Visual Feedback
- Brown squares: Your ships
- Red X: Hit markers
- Black circles: Miss markers
- Red squares: Destroyed ship cells

## Configuration

### Game Settings
- Board size: 9x9 (fixed)
- Ship count: 4 (fixed)
- AI difficulty: Random targeting

### Language Support
Currently supports:
- Romanian (`ro`)
- English (`en`)

### File Structure
```
battleship/
├── battleship_pyglet.py    # Main application
├── start_battleship.sh     # Setup script
├── battleship_highscore.json  # Highscore data
├── LICENSE                 # MIT License
└── README.md              # This file
```

## Architecture

### Core Components
- **GameLogic**: Pure game state and rules engine
- **BattleshipApp**: Main UI controller and event handler
- **BoardView**: Grid rendering and coordinate translation
- **Button**: Interactive UI elements

### Design Principles
- **Separation of Concerns**: Game logic isolated from UI
- **Immutable Configuration**: Settings via frozen dataclass
- **Event-Driven**: Pyglet event system for input
- **Cross-Platform**: OS-agnostic file handling

## Development

### Requirements
```python
pyglet>=2.0          # GUI framework
numpy>=1.20          # Array operations
Pillow>=8.0          # Image processing (future use)
```

### Running Tests
```bash
# Unit tests (when implemented)
python -m pytest

# Integration tests
python battleship_pyglet.py --test
```

### Extending the Game
- **New Languages**: Add entries to `STRINGS` dictionary
- **Enhanced AI**: Modify `computer_shoot()` method
- **Additional Ships**: Update `SHIP_SPECS` and rendering
- **Themes**: Customize color constants

## Troubleshooting

### Common Issues
- **Black screen**: Ensure OpenGL drivers are updated
- **Import errors**: Run in virtual environment
- **Performance**: Close other applications
- **macOS right-click**: Use Ctrl+click for ship rotation

### Debug Information
Enable debug mode to generate detailed logs in `battleship_debug_YYYY-MM-DD_HH-MM-SS.log`

## Contributing

1. Fork the repository
2. Create a feature branch
3. Make changes with tests
4. Submit a pull request

### Code Style
- PEP 8 compliance
- Type hints for all functions
- Descriptive commit messages
- Documentation for public APIs

## License

This project is licensed under the MIT License. See [LICENSE](LICENSE) for details.

## Author

**Mazilu Mircea**

- GitHub: [yourusername](https://github.com/yourusername)
- Email: your.email@example.com

---

*Classic Battleship game reimagined for modern Python development.*
