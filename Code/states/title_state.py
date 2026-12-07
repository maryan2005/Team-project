from typing import TYPE_CHECKING, List, Tuple
import pygame
from states.base_state import GameState

if TYPE_CHECKING:
    from core.game_engine import GameEngine


BLOCK_COLORS = ((0, 240, 240), (240, 160, 0), (240, 240, 0), (0, 240, 0), (160, 0, 240), (240, 0, 0), (0, 100, 255))


class TitleState(GameState):
    """Concrete implementation of GameState representing the main title menu.
    Handles user menu navigation and initiates transitions to play or settings states.
    """

    def __init__(self, engine: "GameEngine") -> None:
        super().__init__(engine)

        # Menu options list and navigation tracking
        self.options: List[str] = ["Start Game", "Settings", "Quit"]
        self.selected_index: int = 0
        self.selected_option: str = self.options[self.selected_index]

        # UI Color definitions (RGB)
        self.TITLE_COLOR: Tuple[int, int, int] = (255, 215, 0)       # Gold
        self.SELECTED_COLOR: Tuple[int, int, int] = (0, 255, 255)    # Cyan
        self.UNSELECTED_COLOR: Tuple[int, int, int] = (180, 180, 180) # Light Gray

        # Typography setup (uses default system font if custom font asset is missing)
        self.title_font: pygame.font.Font = pygame.font.SysFont("Arial", 56, bold=True)
        self.menu_font: pygame.font.Font = pygame.font.SysFont("Arial", 32)

    def navigate_menu(self, direction: str) -> None:
        """Cycles menu option selection based on direction ('up' or 'down')
        and updates selected_option.
        """
        if direction == "up":
            self.selected_index = (self.selected_index - 1) % len(self.options)
        elif direction == "down":
            self.selected_index = (self.selected_index + 1) % len(self.options)

        self.selected_option = self.options[self.selected_index]

    def handle_input(self, event: pygame.event.Event) -> None:
        """Processes keyboard events and delegates to menu navigation or selection."""
        if event.type == pygame.KEYDOWN:
            if event.key in (pygame.K_UP, pygame.K_w):
                self.navigate_menu("up")

            elif event.key in (pygame.K_DOWN, pygame.K_s):
                self.navigate_menu("down")

            elif event.key in (pygame.K_RETURN, pygame.K_SPACE):
                self.select_option()

    def select_option(self) -> None:
        """Triggers the action associated with the currently highlighted menu option."""
        if self.selected_option == "Start Game":
            # Deferred import to prevent circular state dependencies
            from states.difficulty_state import DifficultyState
            self.engine.change_state(DifficultyState(self.engine))

        elif self.selected_option == "Settings":
            # Deferred import to prevent circular state dependencies
            from states.settings_state import SettingsState
            self.engine.change_state(SettingsState(self.engine))

        elif self.selected_option == "Quit":
            self.engine.quit()

    def draw_panel(self, surface: pygame.Surface, rect: pygame.Rect) -> None:
        """Draws a navy panel with a double blue border."""
        pygame.draw.rect(surface, (20, 30, 90), rect, border_radius=6)
        pygame.draw.rect(surface, (60, 110, 230), rect, 4, border_radius=6)
        pygame.draw.rect(surface, (110, 160, 255), rect.inflate(-14, -14), 1, border_radius=4)

    def update(self, delta_time: float) -> None:
        """Updates menu animations or idle state timers if needed."""
        pass

    def draw(self, surface: pygame.Surface) -> None:
        """Renders the title banner and navigable menu items onto the screen."""
        screen_width = surface.get_width()
        screen_height = surface.get_height()

        # 1. Render Main Title
        self.draw_panel(surface, pygame.Rect(0, 0, 460, 120).move(screen_width // 2 - 230, screen_height // 4 - 60))
        self.draw_panel(surface, pygame.Rect(0, 0, 320, 190).move(screen_width // 2 - 160, screen_height // 2 - 35))

        letters = [self.title_font.render(ch, True, BLOCK_COLORS[i % len(BLOCK_COLORS)])
                   for i, ch in enumerate(self.engine.title)]
        shadows = [self.title_font.render(ch, True, (0, 0, 0)) for ch in self.engine.title]
        x = (screen_width - sum(letter.get_width() for letter in letters)) // 2
        y = screen_height // 4 - letters[0].get_height() // 2
        for letter, shadow in zip(letters, shadows):
            surface.blit(shadow, (x + 3, y + 3))
            surface.blit(letter, (x, y))
            x += letter.get_width()

        # 2. Render Menu Options
        start_y = screen_height // 2
        line_spacing = 50

        for index, option_text in enumerate(self.options):
            # Apply highlighted color if selected
            is_selected = (option_text == self.selected_option)
            color = self.SELECTED_COLOR if is_selected else self.UNSELECTED_COLOR
            
            # Format text with prefix indicator when selected
            display_text = f"> {option_text} <" if is_selected else option_text

            option_surface = self.menu_font.render(display_text, True, color)
            option_rect = option_surface.get_rect(center=(screen_width // 2, start_y + (index * line_spacing)))
            surface.blit(option_surface, option_rect)
