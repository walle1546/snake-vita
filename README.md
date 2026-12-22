# About
Simple Snake game using SDL2. I made this mostly as a coding exercise some time ago so don't expect anything groundbreaking :smiley:. Some parts could potentially be used for other simple games.

# Build
Compilation on UNIX like systems.

Dependencies:
```
sdl2
sdl2_image
```
Install packages on Ubuntu:
```
sudo apt install libsdl2-dev
sudo apt install libsdl2-image-dev
```
Go to game folder and type
```
cd build
cmake ..
make
./Snake
```
You should now have **Snake** executable in the build folder.

# Controls
**Arrows** to turn, **Escape** to quit and **Enter** to start new game when dead.

## PS Vita port

### Build

Requires VitaSDK, CMake, SDL2 and SDL2_image.

    vdpm install sdl2 sdl2_image
    cmake -S . -B out/vita -DBUILD_VITA=ON
    cmake --build out/vita

### Prepare game data

    python3 tools/prepare_data.py build ../snake-vita-data/snake-vita

Copy the prepared snake-vita folder to ux0:data/.
Install out/vita/Snake.vpk using VitaShell or Vita3K.

### Controls

- D-pad: move
- Cross: restart
- Select: exit

### Known issues

See [KNOWN-ISSUES.md](KNOWN-ISSUES.md).
