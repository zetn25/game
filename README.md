# 🏁 Python Racing Game

![Python](https://img.shields.io/badge/Python-3.7+-blue.svg)
![Pygame](https://img.shields.io/badge/Pygame-2.0+-green.svg)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20macOS%20%7C%20Windows-lightgrey.svg)

A complete 2D racing game built with Python and Pygame, featuring optimized graphics, responsive controls, power-ups, and immersive sound effects.

![Game Screenshot](https://via.placeholder.com/600x400/1a1a1a/ffffff?text=Racing+Game+Screenshot)

> **Note**: Replace the placeholder image above with an actual screenshot of your game once uploaded to GitHub.

## ✨ Features

### 🎮 Core Game Mechanics
- **Responsive Controls**: Smooth acceleration-based movement with physics simulation
- **Dynamic Difficulty**: Game speed increases progressively with score
- **Collision Detection**: Pixel-perfect collision system with visual feedback
- **High Score System**: Persistent storage of best scores

### 🚗 Game Elements
- **Multiple Obstacle Types**: Cars, trucks, and oil spills with unique behaviors
- **Power-Up System**: 4 different power-ups with visual and gameplay effects
  - 🚀 **Speed Boost**: Temporary speed increase
  - 🛡️ **Shield**: Protection from one collision
  - 🐌 **Slow Motion**: Reduced game speed for easier navigation
  - 🔢 **Score Multiplier**: Double points for limited time
- **Particle Effects**: Dynamic visual feedback for all game events

### � Visual Excellence
- **Smooth Animations**: 60 FPS gameplay with optimized rendering
- **Advanced Graphics**: Glow effects, shadows, and particle systems
- **Responsive UI**: Clean English interface with real-time feedback
- **Dynamic Backgrounds**: Animated road and environmental effects

### 🎵 Audio System
- **Real-time Sound Generation**: Dynamic creation of game audio using wave synthesis
- **Multiple Sound Effects**:
  - � **Engine Sound**: Low-frequency continuous tone for movement
  - � **Crash Sound**: Noise-based explosion effect for collisions
  - 🎯 **Score Sound**: Rising tone for points and achievements
  - ⭐ **Power-up Sound**: Harmonic chord for item collection
- **Volume Control**: Adjustable sound and music levels
- **Performance Optimized**: Temporary file-based audio system for compatibility

## 🎮 Controls

- **Left/Right Arrow Keys**: Steer the vehicle (with engine sound feedback)
- **ESC**: Pause game or return to menu
- **Enter**: Select menu options
- **Up/Down**: Navigate menus (with navigation sound feedback)

## 🚀 Quick Start

### Method 1: Automated Setup (Recommended)
```bash
chmod +x run_game.sh
./run_game.sh
```

### Method 2: Manual Setup
```bash
# Create virtual environment
python3 -m venv .venv
source .venv/bin/activate

# Install dependencies
pip install pygame

# Run the game
python test.py
```

### Method 3: Audio Test Mode
```bash
# Test only the audio system
python test.py --test-audio

# Run simplified game demo
python test_game.py
```

## 🛠️ System Requirements

- **Python**: 3.7+ (tested with 3.13)
- **Pygame**: 2.0+ (automatically installed)
- **Audio**: pygame.mixer support
- **Display**: Any resolution (auto-scales from 400x600 base)
- **Platform**: Linux/macOS/Windows compatible

## 📁 Project Structure

```
Racing Game/
├── test.py              # Main game file (1200+ lines)
├── test_game.py         # Simplified demo version
├── run_game.sh          # Automated setup script
├── high_score.txt       # Persistent high score storage
├── README.md            # This documentation
└── .venv/              # Virtual environment (auto-created)
```

## 🎯 Game Features Deep Dive

### Audio Engineering
The game features a sophisticated audio system that generates sounds in real-time:

- **Wave Synthesis**: Mathematical generation of audio waveforms
- **Frequency Modulation**: Dynamic pitch changes for score effects
- **Noise Generation**: Random waveforms for crash sounds
- **Harmonic Chords**: Multiple frequency combinations for power-ups
- **Volume Management**: Individual control over sound effects and music

### Performance Optimizations
- **Virtual Resolution**: Fixed 400x600 game logic with scalable display
- **Efficient Rendering**: Optimized sprite drawing and particle systems
- **Memory Management**: Automatic cleanup of temporary audio files
- **Frame Rate Control**: Consistent 60 FPS with delta-time physics

### Visual Effects System
- **Particle Engine**: Real-time generation of visual effects
- **Color Dynamics**: Context-sensitive particle colors
- **Physics Simulation**: Realistic movement and decay patterns
- **Performance Scaling**: Adaptive detail based on game performance

## 🔧 Customization

### Audio Settings
```python
# In test.py, modify these globals:
SOUND_VOLUME = 0.5    # Sound effects volume (0.0-1.0)
MUSIC_VOLUME = 0.3    # Background music volume (0.0-1.0)
```

### Game Difficulty
```python
# Modify game speed and spawn rates:
SPEED = 200           # Base game speed
spawn_rate = 60       # Obstacle spawn frequency
```

### Display Options
```bash
# Custom resolution via environment variables:
SCREEN_WIDTH=800 SCREEN_HEIGHT=600 python test.py

# Or via command line:
python test.py 800 600
```

## 🐛 Troubleshooting

### Audio Issues
- **No Sound**: Check pygame.mixer initialization
- **Audio Lag**: Reduce buffer size or sample rate
- **Missing Effects**: Verify tempfile permissions

### Display Issues
- **Window Too Small**: Use environment variables to set custom size
- **Performance Issues**: Reduce particle effects or FPS target
- **Font Problems**: Ensure system fonts are available

### General Issues
- **Import Errors**: Run via `run_game.sh` for automatic dependency setup
- **Permission Errors**: Make sure the script has write permissions for high scores
- **Crash on Start**: Check Python version compatibility (3.7+ required)

## 🔄 Recent Updates

### v2.0 - Audio System Enhancement
- ✅ Complete sound effects implementation
- ✅ Real-time audio generation system
- ✅ Volume control and management
- ✅ Engine, crash, score, and power-up sounds
- ✅ Menu navigation audio feedback

### v1.0 - Core Game Optimization
- ✅ Physics-based movement system
- ✅ Particle effects and visual polish
- ✅ Power-up system implementation
- ✅ English UI conversion
- ✅ Performance optimizations

## 📝 Development Notes

This project demonstrates advanced Python game development techniques including:
- Real-time audio synthesis using mathematical waveform generation
- Efficient particle system implementation
- Delta-time based physics simulation
- Virtual resolution scaling for cross-platform compatibility
- Modern Python packaging and dependency management

The audio system is particularly noteworthy, using `wave`, `struct`, and `tempfile` modules to generate sounds programmatically rather than using pre-recorded files, ensuring the game is completely self-contained.

## 🎯 Future Enhancements

- [ ] Background music composition system
- [ ] Advanced particle effects (trails, sparks)
- [ ] Multiple vehicle types and customization
- [ ] Track variety and procedural generation
- [ ] Multiplayer support
- [ ] Mobile touch controls

---

**Enjoy the game! 🏁**