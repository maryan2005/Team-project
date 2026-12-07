import json
from pathlib import Path
from typing import Dict, Optional, Tuple

Color = Tuple[int, int, int]


THEMES: Dict[str, Dict[str, Color]] = {
    "Classic": {"screen": (0, 0, 0), "board": (0, 0, 0), "grid": (38, 38, 56),
                "text": (235, 235, 245), "label": (150, 150, 170)},
    "Ocean": {"screen": (8, 22, 48), "board": (3, 10, 28), "grid": (24, 52, 92),
              "text": (225, 240, 255), "label": (130, 165, 205)},
    "Forest": {"screen": (8, 30, 18), "board": (3, 16, 9), "grid": (24, 68, 40),
               "text": (225, 248, 228), "label": (130, 180, 140)},
}


class SettingsManager:
    """Loads, manages, and persists user settings for Team Yellow Tetris."""

    def __init__(self, file_path: Optional[str] = None) -> None:
        self._file_path: str = str(
            Path(file_path) if file_path else Path(__file__).with_name("settings.json")
        )
        self._volume: float = 0.7
        self._key_bindings: Dict[str, int] = {
            "move_left": 97,    # pygame.K_a
            "move_right": 100,  # pygame.K_d
            "soft_drop": 115,   # pygame.K_s
            "rotate": 1073741906,  # pygame.K_UP
            "rotate_ccw": 122,  # pygame.K_z
            "hard_drop": 32,    # pygame.K_SPACE
            "hold": 99,         # pygame.K_c
        }
        self._das_delay: float = 0.15
        self._arr_rate: float = 0.05
        self.theme: str = "Classic"

    @property
    def colors(self) -> Dict[str, Color]:
        """Returns the screen, board, grid, text, and label colors of the selected theme."""
        return THEMES[self.theme]

    @property
    def das_delay(self) -> float:
        return self._das_delay

    @das_delay.setter
    def das_delay(self, value: float) -> None:
        self._das_delay = max(0.0, value)

    @property
    def arr_rate(self) -> float:
        return self._arr_rate

    @arr_rate.setter
    def arr_rate(self, value: float) -> None:
        self._arr_rate = max(0.0, value)

    def load_settings(self) -> None:
        """Load valid settings, keeping defaults for missing or invalid values."""
        try:
            data = json.loads(Path(self._file_path).read_text(encoding="utf-8"))
        except (OSError, json.JSONDecodeError):
            return

        if not isinstance(data, dict):
            return

        volume = data.get("volume")
        if isinstance(volume, (int, float)) and not isinstance(volume, bool):
            self._volume = float(max(0.0, min(1.0, volume)))

        bindings = data.get("key_bindings")
        if isinstance(bindings, dict):
            self._key_bindings.update(
                {
                    action: key
                    for action, key in bindings.items()
                    if isinstance(action, str)
                    and isinstance(key, int)
                    and not isinstance(key, bool)
                }
            )

        das_delay = data.get("das_delay")
        if (
            isinstance(das_delay, (int, float))
            and not isinstance(das_delay, bool)
            and das_delay >= 0
        ):
            self._das_delay = float(das_delay)

        arr_rate = data.get("arr_rate")
        if (
            isinstance(arr_rate, (int, float))
            and not isinstance(arr_rate, bool)
            and arr_rate >= 0
        ):
            self._arr_rate = float(arr_rate)

        theme = data.get("theme")
        if theme in THEMES:
            self.theme = theme

    def save_settings(self) -> None:
        """Persists current settings to disk in JSON format."""
        data = {
            "volume": self._volume,
            "key_bindings": self._key_bindings,
            "das_delay": self._das_delay,
            "arr_rate": self._arr_rate,
            "theme": self.theme,
        }
        settings_path = Path(self._file_path)
        settings_path.parent.mkdir(parents=True, exist_ok=True)
        settings_path.write_text(json.dumps(data, indent=2), encoding="utf-8")

    def get_binding(self, action: str, default: Optional[int] = None) -> Optional[int]:
        """Safely retrieves the key binding for a specified action."""
        return self._key_bindings.get(action, default)

    def set_binding(self, action: str, key: int) -> None:
        """Updates the key binding for a specified action."""
        self._key_bindings[action] = key

    def get_volume(self) -> float:
        return self._volume

    def set_volume(self, volume: float) -> None:
        self._volume = max(0.0, min(1.0, volume))