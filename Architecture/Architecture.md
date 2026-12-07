---
marp: true
---

# Team Yellow Tetris - Software Architecture

## Overview

Team Yellow Tetris is a desktop Tetris-style game built with Python and Pygame. The application uses a central game engine to run the 60 FPS loop and delegates the active screen behavior to a state object. The game logic is separated from Pygame rendering and file persistence so that rules and state transitions can be tested independently.

The game is organized as follows:

- `main.py` starts `GameEngine`.
- `core/game_engine.py` initializes Pygame, loads settings, runs the frame loop, and switches states.
- `states/` defines the title, difficulty, play, pause, settings, and game-over screens.
- `domain/` defines the board, tetrominoes, scoring, challenges, and high-score contracts and implementations.
- `input/` converts Pygame keyboard events into game actions.
- `rendering/` draws the board, pieces, previews, and statistics.
- `config/` loads and saves application settings.
- `Tests/` contains unit and integration tests.

## Component Structure

```text
main.py
  |
  v
GameEngine
  |-- SettingsManager
  |-- Pygame event loop
  +-- current GameState
             |
             |-- TitleState
             |-- DifficultyState
             |-- PlayState
             |-- PauseState
             |-- SettingsState
             +-- GameOverState
                    |
                    +-- PlayState
                         |-- Board
                         |-- Piece / Tetromino data
                         |-- InputHandler
                         |-- IScoreManager -> GuidelineScoreManager
                         |-- IChallengeManager -> StandardChallengeManager
                         |-- IHighScoreRepository -> FileHighScoreRepository
                         |-- BoardRenderer
                         +-- StatsPanel
```

## Runtime Architecture

`GameEngine.run()` follows a fixed frame loop:

1. Calculate delta time and limit the loop to the configured frame rate.
2. Poll Pygame events and forward them to the current state.
3. Call the current state's `update()` method.
4. Fill the screen and call the state's `draw()` method.
5. Flip the display buffer.

State transitions are made with `GameEngine.change_state()`. The engine retains no detailed knowledge of the behavior of each state. This allows screens to suspend and restore play state, for example when `PauseState` is created from `PlayState`.

## Software Design Principles

### Separation of Concerns

Different parts of the system have distinct responsibilities:

- `GameEngine` manages Pygame initialization and the application loop.
- `PlayState` coordinates a play session.
- `Board` owns collision, locking, and line-clearing rules.
- `Piece` owns tetromino shape, position, rotation, and ghost calculation.
- `InputHandler` translates input events into actions.
- Renderer classes are responsible only for presentation.
- Repository and settings classes handle external JSON persistence.

This separation keeps gameplay rules independent of drawing code and makes individual components easier to understand and test.

### Single Responsibility Principle

Classes are designed around a primary responsibility. For example, `SettingsManager` manages setting state and JSON persistence, `Board` manages grid state, and `GuidelineScoreManager` calculates the score, level, and clear statistics. Coordinating behavior is kept in `PlayState`, while implementation details remain in dedicated classes.

### State Pattern

`GameState` defines the common `handle_input()`, `update()`, and `draw()` contract. Concrete states implement title-menu, difficulty selection, gameplay, pause, settings, and game-over behavior.

The state pattern prevents a single menu or game-loop method from handling every possible application mode. It also makes a screen replacement explicit through `change_state()`.

### Interface-Based Design and Dependency Inversion

The project defines abstract contracts in `domain/interfaces.py` for scoring, challenges, input, and high-score storage. The play state depends on contracts such as `IScoreManager` and `IChallengeManager`, while concrete implementations are injected through construction.

Notable examples are:

- `IScoreManager` / `GuidelineScoreManager`
- `IChallengeManager` / `StandardChallengeManager`
- `IInputHandler` / `InputHandler`
- `IHighScoreRepository` / `FileHighScoreRepository`

This keeps high-level gameplay code independent from a specific storage format or concrete strategy and allows implementations to be substituted in tests.

### Encapsulation

Internal state is exposed through methods where it represents a meaningful domain operation. The board owns grid mutation; the piece owns movement and rotation; and the score manager owns score and level calculations. This prevents callers from modifying gameplay data through informal, unrelated operations.

`SettingsManager` also provides properties and accessors for volume, themes, key bindings, and DAS/ARR values instead of exposing persistence details to each state.

### Composition over Inheritance

The application primarily composes `PlayState` from board, piece, input, score, challenge, renderer, and repository objects. Only the state base and interface abstractions use inheritance, keeping the object graph flexible and focused.

### Data-Driven Configuration

Theme names and RGB values are stored in `THEMES`, tetromino matrices and colors are stored in `TETROMINO_SHAPES` and `TETROMINO_COLORS`, and line-clear and difficulty values are constants in `GuidelineScoreManager`. Selected settings are persisted in `Code/config/settings.json`.

This reduces branching in rendering and gameplay code and makes visual or scoring data changes easier to locate.

### File-Backed Repository Pattern

`FileHighScoreRepository` isolates JSON file operations behind `IHighScoreRepository`. Corrupt or missing data is handled as an empty leaderboard, and only the five highest scores are retained. High-score details include score, level, and difficulty.

Similarly, `SettingsManager` keeps valid defaults for missing or invalid JSON values and persists user changes separately from source code.

### Event-Driven Input

Pygame hardware events are collected by `GameEngine` and routed to the active state. The `InputHandler` additionally tracks held horizontal keys with delay-after-repeat (DAS) and auto-repeat-rate (ARR) timers. Other states handle menu navigation and selection directly.

### Delta-Time-Based Updates

Timers and piece falling use elapsed time rather than a fixed count of frames. This makes movement and lock delay more stable when frame delivery varies. The loop is still capped at 60 frames per second.

### Defensive Boundary and Collision Checks

`Board.is_valid_position()` checks left and right boundaries, the floor, and occupied cells before movement or rotation. A piece is locked only after valid movement positions are exhausted. Line clearing rebuilds completed rows and shifts rows above downward.

### Rotation with Kicks

The play state uses separate Super Rotation System-inspired clockwise and counter-clockwise kick tables for JLSTZ pieces and I pieces. O pieces use no movement offset. A rotation attempt is accepted only if one of the tested positions is valid.

### Fail-Safe Persistence

JSON loading and saving guard against missing files, malformed JSON, invalid types, and unavailable paths. Invalid settings retain safe defaults, and leaderboard save failures do not prevent gameplay from continuing.

### Testability

The architecture uses small domain classes and interface contracts that can be exercised without a live game session. Tests cover scoring, board behavior, input, high scores, hold/ghost/next-piece behavior, soft drop, settings, and UI panels. Pygame setup is used with dummy audio and video drivers in the Windows setup script.

## Key Data Flows

### Starting a Game

1. `main.py` creates `GameEngine`.
2. `GameEngine.initialize()` starts Pygame and loads settings.
3. `TitleState` is installed as the first state.
4. The player starts a game and chooses a difficulty.
5. `DifficultyState` creates `PlayState`.
6. `PlayState` creates the board, pieces, score manager, repository, input handler, and renderers.

### Locking a Piece

1. `PlayState` moves or drops the active piece.
2. The board validates every proposed position.
3. When grounded, `PlayState` waits for the lock delay.
4. `Board.lock_piece()` writes the piece cells into the grid.
5. `Board.clear_full_lines()` removes full rows and moves the stack down.
6. `GuidelineScoreManager` applies line-clear and drop points.
7. `PlayState.spawn_next_piece()` activates the next tetromino.

### Saving a Score

1. Game over invokes `GuidelineScoreManager.save_final_score()`.
2. `FileHighScoreRepository` loads existing entries.
3. The current game is appended and the list is sorted and truncated.
4. The result is written to `highscore.json`.
5. `GameOverState` displays the final score and top five.

## Persistence

| Data | Location | Format | Owner |
|---|---|---|---|
| User volume, theme, binding data, DAS, and ARR | `Code/config/settings.json` | JSON | `SettingsManager` |
| Top five games | `highscore.json` | JSON | `FileHighScoreRepository` |
| Game state | In memory | Python objects | `GameEngine` and states |

## Maintainability and Extensibility

New screens can be added by implementing `GameState` and calling `change_state()`. Scoring strategies can implement `IScoreManager`; challenge modes can implement `IChallengeManager`; and storage implementations can implement `IHighScoreRepository`.

The package boundaries also support future changes such as replacing JSON storage, adding a multiplayer state, or introducing alternate board sizes without rewriting Pygame event and rendering code across the project.
