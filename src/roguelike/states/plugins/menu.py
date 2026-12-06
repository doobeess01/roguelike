from collections.abc import Iterable, Callable
from dataclasses import dataclass
from ...text import Text


type OnSelect = Callable[[], None]


@dataclass
class MenuOption:
    text: Text
    on_select: OnSelect


class Menu:
    def __init__(self, options: Iterable[MenuOption]) -> None:
        self.options: list[MenuOption] = list(options)
        self.cursor = 0
        self.actions = {
            'cursor_up': self.move_cursor_up, 
            'cursor_down': self.move_cursor_down,
            'select': self.select,
        }

    def move_cursor_up(self):
        self.cursor -= 1
        if self.cursor < 0:
            self.cursor = len(self.options) - 1

    def move_cursor_down(self):
        self.cursor += 1
        if self.cursor > len(self.options) - 1:
            self.cursor = 0

    def select(self):
        self.options[self.cursor].on_select()

    def get_texts(self):
        return [Text(('> ' if i==self.cursor else '  ') + option.text.text, option.text.fg, option.text.bg) for i, option in enumerate(self.options)]