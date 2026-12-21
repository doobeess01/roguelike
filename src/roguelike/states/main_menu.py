import tcod.constants

from .. import g
from ..state import State
from .plugins.menu import Menu, MenuOption
from ..text import Styled
from ..state_transitions import SwitchState
from ..ui_constants import CONSOLE_WIDTH
from ..state_ids import StateID
from ..state_registry import register


@register(StateID.MAIN_MENU)
class MainMenu(State):
    def __init__(self):
        options: list[MenuOption] = [
            MenuOption(Styled('Start Game'), SwitchState(StateID.GAME)),
            MenuOption(Styled('Quit'), exit),
        ]
        self.menu = Menu(options)

        super().__init__(self.menu.actions)

    def draw(self):
        g.console.print(0,2,'-- I N D E V    R L --', width=CONSOLE_WIDTH, alignment=tcod.constants.CENTER)

        options_x = 3
        options_y = 7
        options_spacing = 2
        cursor_text = Styled('-> ')
        for i, option in enumerate(self.menu.options):
            if i == self.menu.cursor:
                cursor_text.print(options_x, options_y+i*options_spacing)
                option.text.print(options_x+len(cursor_text), options_y+i*options_spacing)
            else:
                option.text.print(options_x, options_y+i*options_spacing)
