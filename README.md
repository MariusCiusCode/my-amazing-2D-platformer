# Parcel Panic

A very rude delivery service.

A 2D side-scrolling platformer built with Python and Pygame. You play as
a courier carrying a parcel through four themed zones, facing enemies,
hazards and plenty of opportunities to lose your delivery. Run, jump,
dash, wall-jump and ground-pound your way to the mailbox --- and try not
to drop the parcel.

All game art and sound effects are from [Kenney](https://kenney.nl/) and
are released under CC0. No additional asset downloads are required.

## Features

-   **Four themed zones:** Purple Gulch, Desert Dumpster, Frozen
    Nonsense and The Collapse.
-   **Advanced movement:** double jump, wall jump, dash, ground pound,
    coyote time and jump buffering.
-   **A variety of enemies and hazards:** slimes, bees, flies, mice,
    snails, saws, thwomps, lava fish and bombs.
-   **Interactive blocks:** `?` blocks contain coins, `!` blocks grant a
    fireball power-up, and brick blocks can be smashed.
-   **Level mechanics:** checkpoints, moving platforms, one-way
    platforms, springs and spikes.
-   **Parcel delivery mechanic:** hard landings and enemy hits can shake
    the parcel loose. If it falls off, time slows down and you must drag
    it back to your courier before a thief takes it.
-   **Combo system:** chain actions to increase your multiplier and
    trigger increasingly enthusiastic shouts.
-   **Five playable couriers:** Biscuit, Pickle, Gumdrop, Goblin and
    Nugget.
-   **End-of-level scoring:** earn a rank from S (Certified Menace) down
    to C (Lost Parcel).

## Requirements

-   Python 3.9 or newer
-   [Pygame](https://www.pygame.org/)

## Installation

1.  Install Python from [python.org](https://www.python.org/). On
    Windows, enable **Add Python to PATH** during installation.

2.  Clone the repository:

    ``` bash
    git clone https://github.com/MariusCiusCode/my-amazing-2D-platformer.git
    cd my-amazing-2D-platformer
    ```

    Alternatively, select **Code → Download ZIP** on GitHub and extract
    the archive.

3.  (Recommended) Create a virtual environment:

    ``` bash
    python -m venv venv
    ```

    Activate it:

    -   **Windows PowerShell:** `venv\Scripts\Activate.ps1`
    -   **Windows Command Prompt:** `venv\Scripts\activate.bat`
    -   **macOS / Linux:** `source venv/bin/activate`

4.  Install Pygame:

    ``` bash
    python -m pip install pygame
    ```

## Running the Game

From the project directory, run:

``` bash
python game.py
```

If you have multiple Python versions installed, you can try
`python3 game.py` or, on Windows, `py game.py`.

## Controls

  -----------------------------------------------------------------------
  Key                                 Action
  ----------------------------------- -----------------------------------
  Arrow keys or WASD                  Move

  Space / Up / W                      Jump; press again in mid-air to
                                      double jump

  Space while sliding on a wall       Wall jump

  Shift or C                          Dash; dashing through enemies
                                      defeats them

  Down / S in mid-air                 Ground pound

  Down / S on the ground              Duck and calm a shaking parcel

  X or Z                              Throw a fireball after collecting
                                      the power-up

  Hold left mouse button and drag     Catch a dropped parcel during slow
                                      motion

  Enter or Space                      Confirm menu selections

  Esc or P                            Pause
  -----------------------------------------------------------------------

## How to Play

1.  Make your way through each zone and reach the mailbox at the end to
    deliver the parcel.
2.  Keep the parcel secure. Hard landings and enemy hits increase its
    jostle; duck to calm it down.
3.  If the parcel falls off, time slows down. Use the mouse to drag it
    back onto your courier before the timer runs out or a thief steals
    it.
4.  Touch checkpoint flags to activate them. Activated flags turn green
    and become your respawn point.
5.  Manage your health and lives, and finish levels quickly: leftover
    time is converted into bonus points.
6.  Chain stomps, dashes and ground pounds to build your combo
    multiplier.

## Project Structure

``` text
my-amazing-2D-platformer/
├── game.py
├── Sprites/
├── Sounds/
├── Game icons/
├── Spritesheets/
├── Vector/
└── License.txt
```

-   `game.py` --- game code and entry point.
-   `Sprites/` --- sprite assets used by the game.
-   `Sounds/` --- sound effects in OGG format.
-   `Game icons/` --- icons used by the game HUD.
-   `Spritesheets/` --- original Kenney sprite sheets (not used directly
    by the game).
-   `Vector/` --- original Kenney vector artwork (not used directly by
    the game).
-   `License.txt` --- asset license information.

Asset paths are relative to `game.py`. Keep the folder names unchanged
so the game can locate the files correctly.

## Troubleshooting

**`ModuleNotFoundError: No module named 'pygame'`**

Pygame is not installed in the Python environment being used. Install it
with:

``` bash
python -m pip install pygame
```

Make sure you use the same Python command to install Pygame and to
launch the game.

**`FileNotFoundError` or `pygame.error: Couldn't open ...`**

A required asset may be missing or in the wrong location. Check the path
shown in the error and compare it with the project structure above. This
can happen if only part of the project was downloaded or if the asset
folders were renamed or moved.

**The game has no sound**

Check that your audio output device is working. The game may still run
without audio if Pygame cannot initialize the audio system.

**VS Code reports `Import "pygame" could not be resolved`, but the game
runs**

VS Code may be using a different Python interpreter from the one used in
your terminal. Open the Command Palette (`Ctrl+Shift+P`), choose
**Python: Select Interpreter**, and select the environment where Pygame
is installed.

## Credits

-   **Art and sound effects:** [Kenney](https://kenney.nl/), including
    the [New Platformer
    Pack](https://kenney.nl/assets/new-platformer-pack) and Game Icons.
-   **Asset license:** [Creative Commons Zero
    (CC0)](https://creativecommons.org/publicdomain/zero/1.0/). See
    `License.txt` for details.
-   **Code and level design:** MariusCiusCode.

## License

The code in this repository is released under the [MIT
License](LICENSE).

The Kenney sprites, sound effects and icons are released under CC0. The
asset license is included in `License.txt`.
