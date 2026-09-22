from .. import g
from ..state import State
from ..text import Text
from ..ui_constants import POPUP_X, POPUP_Y
from ..state_transitions import PopState
from ..colors import WHITE, BLACK
from .rendering import main_game_render


class Popup(State):
    EXIT = 'exit'

    def __init__(self, texts: list[Text]):
        self.actions = {
            Popup.EXIT: PopState(),
        }
        self.texts = texts

    def draw(self):
        main_game_render()
        texts_max_width = max(len(text.text) for text in self.texts)
        g.console.draw_frame(POPUP_X, POPUP_Y, texts_max_width+2, len(self.texts)+2)
        box = g.console.rgb[POPUP_Y:POPUP_Y+len(self.texts)+3, POPUP_X:POPUP_X+texts_max_width+3]
        box['fg'] = WHITE
        box['bg'] = BLACK
        for i, text in enumerate(self.texts):
            text.print(POPUP_X+1, POPUP_Y+1+i)
            