import pygame
from config.settings_manager import SettingsManager
from states.settings_state import SettingsState
from states.title_state import TitleState


class FakeEngine:
    def __init__(self, path):
        self.settings_manager = SettingsManager(str(path))
        self.state = None

    def change_state(self, state):
        self.state = state


def press(state, key):
    state.handle_input(pygame.event.Event(pygame.KEYDOWN, key=key))


def make(tmp_path):
    pygame.init()
    engine = FakeEngine(tmp_path / "s.json")
    return engine, SettingsState(engine)


def test_volume_changes_and_clamps(tmp_path):
    engine, state = make(tmp_path)
    for _ in range(20):
        press(state, pygame.K_RIGHT)
    assert engine.settings_manager.get_volume() == 1.0
    for _ in range(20):
        press(state, pygame.K_LEFT)
    assert engine.settings_manager.get_volume() == 0.0


def test_theme_cycles(tmp_path):
    engine, state = make(tmp_path)
    press(state, pygame.K_DOWN)
    press(state, pygame.K_RIGHT)
    assert engine.settings_manager.theme == "Ocean"
    press(state, pygame.K_LEFT)
    press(state, pygame.K_LEFT)
    assert engine.settings_manager.theme == "Forest"


def test_escape_saves_and_returns_to_title(tmp_path):
    engine, state = make(tmp_path)
    press(state, pygame.K_DOWN)
    press(state, pygame.K_RIGHT)
    press(state, pygame.K_ESCAPE)
    assert isinstance(engine.state, TitleState)
    reloaded = SettingsManager(str(tmp_path / "s.json"))
    reloaded.load_settings()
    assert reloaded.theme == "Ocean"
