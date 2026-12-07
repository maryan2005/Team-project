from typing import TYPE_CHECKING
import pygame
from config.settings_manager import THEMES
from states.base_state import GameState

if TYPE_CHECKING:
    from core.game_engine import GameEngine

ROWS = ["Volume", "Theme", "Back"]


class SettingsState(GameState):
    """Settings menu for changing the music volume and the color theme."""

    def __init__(self, engine: "GameEngine") -> None:
        super().__init__(engine)
        self.settings = engine.settings_manager
        self.selected = 0
        self.font = pygame.font.SysFont("Arial", 32)

    def change(self, step: int) -> None:
        """Moves the selected setting one step up (1) or down (-1)."""
        if ROWS[self.selected] == "Volume":
            self.settings.set_volume(round(self.settings.get_volume() + step * 0.1, 1))
            pygame.mixer.music.set_volume(self.settings.get_volume() / 2)
        elif ROWS[self.selected] == "Theme":
            names = list(THEMES)
            self.settings.theme = names[(names.index(self.settings.theme) + step) % len(names)]

    def back(self) -> None:
        """Saves the settings and returns to the title menu."""
        from states.title_state import TitleState
        self.settings.save_settings()
        self.engine.change_state(TitleState(self.engine))

    def handle_input(self, event: pygame.event.Event) -> None:
        if event.type != pygame.KEYDOWN:
            return
        if event.key in (pygame.K_UP, pygame.K_w):
            self.selected = (self.selected - 1) % len(ROWS)
        elif event.key in (pygame.K_DOWN, pygame.K_s):
            self.selected = (self.selected + 1) % len(ROWS)
        elif event.key in (pygame.K_LEFT, pygame.K_a):
            self.change(-1)
        elif event.key in (pygame.K_RIGHT, pygame.K_d):
            self.change(1)
        elif event.key in (pygame.K_ESCAPE, pygame.K_BACKSPACE) or (
            event.key == pygame.K_RETURN and ROWS[self.selected] == "Back"
        ):
            self.back()

    def update(self, delta_time: float) -> None:
        pass

    def draw(self, surface: pygame.Surface) -> None:
        width = surface.get_width()
        values = [f"{round(self.settings.get_volume() * 100)}%", self.settings.theme, ""]
        for i, (row, value) in enumerate(zip(ROWS, values)):
            text = f"{row}: < {value} >" if value else row
            color = (0, 255, 255) if i == self.selected else (180, 180, 180)
            image = self.font.render(text, True, color)
            surface.blit(image, image.get_rect(center=(width // 2, 200 + i * 60)))
        hint = self.font.render("Up/Down: choose   Left/Right: change   Esc: back", True, (180, 180, 180))
        surface.blit(hint, hint.get_rect(center=(width // 2, 520)))
