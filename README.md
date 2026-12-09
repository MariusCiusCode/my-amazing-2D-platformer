# Parcel Panic

*A very rude delivery service.*

A 2D side-scrolling platformer built with Python and Pygame. You are a courier with one parcel on your back and one mailbox to reach, and everything in between wants you to fail. Run, dash, wall-jump and ground-pound through four themed zones, stomp or blast your way past slimes, bees, saws and thwomps, and don't drop the parcel.

This repository is **complete and ready to play**. All art and sound effects are from [Kenney](https://www.kenney.nl) (CC0), so there is nothing extra to download. See [Credits](#credits).

## Features

* Four zones with their own look and hazards: **Purple Gulch**, **Desert Dumpster**, **Frozen Nonsense** (slippery ice and snow) and **The Collapse** (embers and crumbling floors)
* Tight movement: double jump, wall jump, dash, ground pound, coyote time and jump buffering
* Lots of enemies: slimes, spike slimes, jumping slimes, snails (kick their shells), bees, flies, mice, saws, thwomps, lava fish and bombs
* Blocks to hit: `?` blocks give coins, `!` blocks give a fireball power-up, and bricks can be smashed
* Checkpoint flags, moving and one-way platforms, springs and spikes
* **The parcel mechanic:** hard landings and hits shake the parcel loose. If it flies off, time slows down and you have a few seconds to drag it back to your courier with the mouse before a thief grabs it
* Combo multiplier with escalating shouts (NICE! ... UNHINGED!!!)
* Five playable couriers: Biscuit, Pickle, Gumdrop, Goblin and Nugget
* End-of-level score tally with a rank from **S** (Certified Menace) down to **C** (Lost Parcel)

## Requirements

* Python 3.9 or newer
* [Pygame](https://www.pygame.org/)

## Installation

1. **Install Python** from [python.org](https://www.python.org/downloads/). On Windows, tick **"Add Python to PATH"** during setup.
2. **Download the project**

```bash
git clone https://github.com/MariusCiusCode/my-amazing-2D-platformer.git
cd my-amazing-2D-platformer
```

Or use **Code → Download ZIP** on GitHub and extract it.
3. **(Recommended) Create a virtual environment**

```bash
python -m venv venv
```

Activate it:
   * Windows (PowerShell): `venv\Scripts\Activate.ps1`
   * Windows (cmd): `venv\Scripts\activate.bat`
   * macOS / Linux: `source venv/bin/activate`
4. **Install Pygame**

```bash
pip install pygame
```

## Running the game

From the project folder:

```bash
python game.py
```

If you have several Python versions installed, try `python3 game.py` or `py game.py` (Windows).

## Controls

| Key | Action |
| --- | --- |
| Arrow keys or WASD | Run |
| Space / Up / W | Jump (press again in mid-air to double jump) |
| Space while sliding on a wall | Wall jump |
| Shift or C | Dash (dashing through enemies defeats them) |
| Down / S in mid-air | Ground pound |
| Down / S on the ground | Duck (calms a shaking parcel) |
| X or Z | Throw a fireball (after hitting a `!` block) |
| Mouse (hold left button and drag) | Catch a dropped parcel during slow-motion |
| Enter or Space | Confirm in menus |
| Esc or P | Pause |

## How to play

* Reach the **mailbox door** at the end of the route to deliver the parcel.
* Keep the parcel safe. Landing hard or getting hit builds up "jostle". Ducking calms it down. If it flies off, time slows: drag it back onto your courier before the timer runs out or a thief makes off with it.
* Touch a checkpoint flag (it turns green) to respawn there after losing a life.
* You start with 3 lives and 3 hearts (up to 5). Beat the clock: leftover time becomes bonus points.
* Chain stomps, dashes and pounds quickly to build up your combo multiplier.

## Project layout

```
my-amaizing-2D-platformer/
├── game.py            # the whole game
├── Sprites/           # Kenney sprites used by the game (Default size)
├── Sounds/            # Kenney sound effects (.ogg)
├── Game icons/        # Kenney icons used for the HUD
├── Spritesheets/      # original Kenney spritesheets (not used by the game)
├── Vector/            # original Kenney vector art (not used by the game)
└── License.txt        # Kenney asset license (CC0)
```

Paths are relative to `game.py`, so the project can live anywhere on your computer. Keep the folder names as they are, since the game looks for assets by name.

## Troubleshooting

**`pygame is required. Install it with: python -m pip install pygame`**
Pygame is not installed for the Python you are using. Run `python -m pip install pygame` with the same `python` you use to start the game.

**`FileNotFoundError` or `pygame.error: Couldn't open ...`**
An asset is missing or in the wrong place. The error message shows the path it could not find, so compare it with the project layout above. This usually means the folder was moved or only part of it was downloaded.

**No sound**
Make sure your audio output device is working. If Pygame can't start the audio system, the game still runs, just silently.

**VS Code shows `Import "pygame" could not be resolved`, but the game runs**
VS Code is using a different Python interpreter than the one you run the game with. Open the Command Palette (`Ctrl+Shift+P`), choose **Python: Select Interpreter**, and pick the one where Pygame is installed.

## Credits

* **Art and sound effects:** [New Platformer Pack (1.1)](https://www.kenney.nl/assets) and Game Icons by [Kenney](https://www.kenney.nl), released under [Creative Commons Zero (CC0)](http://creativecommons.org/publicdomain/zero/1.0/). Thank you, Kenney!
* **Code and level design:** MariusCiusCode

## License

The code in this repository is released under the [MIT License](LICENSE).

The Kenney assets (sprites, sound effects and icons) are in the public domain under CC0. See `License.txt` for details.
