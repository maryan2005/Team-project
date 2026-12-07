# Team Yellow Tetris - User Manual

## Introduction

Team Yellow Tetris is a desktop block-placement game made with Python and Pygame. Arrange falling tetrominoes on a 10-column by 20-row board, complete horizontal rows, and earn points. The game ends when a new piece cannot enter the board.

## System Requirements

- Windows or Linux
- Python 3.12
- Pygame 2.6 or later
- A keyboard

## Installation

Open a terminal or PowerShell window in the repository root.

### Windows

Run:

```powershell
.\setup_windows.ps1
```

The setup script:

1. Finds or installs Python 3.12.
2. Creates `.venv`.
3. Installs Pygame and pytest.
4. Runs the test suite.

### Linux

Run:

```bash
chmod +x setup_linux.sh
./setup_linux.sh
```

The setup script creates `.venv`, installs dependencies, and runs the tests.

## Starting and Closing the Game

### Windows

```powershell
.venv\Scripts\python.exe Code\main.py
```

### Linux

```bash
.venv/bin/python Code/main.py
```

Close the game with the window's close button, or select **Quit** from the title menu.

## Main Menu

Use **Up**, **W**, **Down**, or **S** to highlight a menu item.

- **Start Game** opens the difficulty screen.
- **Settings** opens volume and theme options.
- **Quit** closes the game.
- Press **Enter** or **Space** to select.

## Choosing a Difficulty

Choose from:

- **Easy** - slower falling pieces
- **Normal** - standard falling speed
- **Hard** - faster falling pieces

You can press **1**, **2**, or **3** to start the matching difficulty immediately. Otherwise, use **Up**, **W**, **Down**, or **S** and press **Enter** or **Space**.

Press **Escape** to return to the main menu.

## Game Controls

| Action | Key |
|---|---|
| Move left | Left Arrow |
| Move right | Right Arrow |
| Rotate clockwise | Up Arrow |
| Rotate counter-clockwise | Z |
| Soft drop | Down Arrow |
| Hard drop | Space |
| Hold or swap piece | C |
| Pause | Escape |

Holding a horizontal arrow key uses delayed repeat so the piece continues moving at a steady rate.

## Playing the Game

A tetromino falls into the 10-by-20 playfield. Move and rotate it to fit gaps in the stack. Complete every cell in a horizontal row to clear that row.

The screen also displays:

- **Hold** - the piece saved for a later swap
- **Next** - the piece that will enter after the active piece is locked
- **Ghost** - an outlined preview of where the piece will land
- **Score** - points earned in the current game
- **High Score** - the best saved score
- **Level** - increases every 10 cleared lines
- **Lines** - total lines cleared
- **Difficulty** - easy, normal, or hard
- **Line Stats** - singles, doubles, triples, and tetrises
- **Combo** - consecutive line clears
- **Back-to-Back** - shown after consecutive four-line clears

## Advanced Gameplay

### Soft Drop

Hold **Down** to make the active piece fall faster. Soft dropping adds one point per moved row.

### Hard Drop

Press **Space** to immediately place the piece at the lowest valid position. Hard dropping adds two points per moved row before the piece locks.

### Hold

Press **C** to place the active piece in the Hold panel. The next piece becomes active. You can use hold once per active piece; hold becomes available again after the piece locks.

If a held or incoming piece collides with the stack at spawn, the game is over.

### Ghost Piece

The outlined ghost piece shows the active piece's landing position. It does not become a separate locked piece.

### Piece Locking

After a piece reaches the floor or stack, it has a short lock delay before becoming fixed. Successful horizontal or rotational actions while grounded can reset the lock delay up to 15 times.

### Rotation

Most pieces rotate with wall-kick attempts that try nearby positions if a rotation is blocked by a wall or stack.

## Scoring

| Result | Base points |
|---|---|
| One line (Single) | 100 |
| Two lines (Double) | 300 |
| Three lines (Triple) | 500 |
| Four lines (Tetris) | 800 |
| Soft drop | 1 point per row |
| Hard drop | 2 points per row |

Consecutive clear bonuses are awarded for combos. A second consecutive Tetris also receives a 200-point back-to-back bonus.

The fall interval becomes faster as the level increases. It is fastest in Hard difficulty and slowest in Easy difficulty.

## Pause Menu

Press **Escape** during a game to pause.

- **Resume** continues the current game.
- **Quit to Title** ends the current game and returns to the main menu.

While paused, the game timers and piece movement stop. The background music is paused and resumes when you leave the pause screen.

## Settings

Open **Settings** from the main menu.

| Setting | Controls |
|---|---|
| Volume | Left/Right or A/D adjusts the level |
| Theme | Left/Right or A/D cycles Classic, Ocean, or Forest |
| Back | Enter returns to the title menu |

- Use **Up**, **W**, **Down**, or **S** to choose a row.
- Use **Left**, **A**, **Right**, or **D** to change it.
- Press **Escape** or **Backspace** to save and return.
- Press **Enter** while **Back** is selected to save and return.

Settings are saved to `Code/config/settings.json`.

## Game Over and Leaderboard

When a piece cannot spawn on the board, the game over screen appears. It displays:

- Final score
- Cleared lines
- New high-score notification, when earned
- Top five saved games

Each leaderboard entry includes score, difficulty, and level.

On the game-over screen:

- Press **R** to restart at the same difficulty.
- Press **Q**, **Escape**, or **Enter** to return to the title menu.

Scores are saved to `highscore.json`.

## Troubleshooting

### The game does not start

- Re-run the appropriate setup script.
- Confirm that you are starting it from the repository root.
- Confirm that the virtual environment exists and is using Python 3.12.

### Pygame or dependencies are missing

Run the setup script again. It recreates or updates the virtual environment and installs requirements.

### No sound is heard

- Increase volume in **Settings**.
- Confirm that your system audio output is available.
- Confirm that the MP3 and WAV files remain in the `Audio/` folder.

### Settings or scores did not persist

Confirm that the application has write permission in the repository folder. Settings and scores are stored as JSON files in `Code/config/settings.json` and `highscore.json`.

### Corrupt JSON files

If `settings.json` or `highscore.json` contains invalid JSON, the game keeps safe defaults or an empty leaderboard. Replace or delete the damaged file; a valid settings file will be recreated when settings are saved, and a valid score file will be recreated after a new saved score.
