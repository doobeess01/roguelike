from collections.abc import Callable
from dataclasses import dataclass

from .. import g
from ..colors import WHITE, BLACK
from ..drawable import Drawable
from ..composite_drawable import CompositeDrawable
from ..text import Styled
from ..ui_constants import POPUP_X, POPUP_Y
from .text_box import TextBox
from .main_game import MainGame


@dataclass
class PopupBox(Drawable):
    x: int
    y: int
    width: int
    height: int

    def draw(self):
        g.console.draw_frame(self.x, self.y, self.width, self.height)
        box = g.console.rgb[self.y:self.y+self.height+1, self.x:self.x+self.width+1]
        box['fg'] = WHITE
        box['bg'] = BLACK


class Popup(CompositeDrawable):
    def __init__(self, get_texts: Callable[[], list[Styled]]):
        texts = get_texts()
        texts_max_width = max(len(text.content) for text in texts)

        super().__init__([
            MainGame(),
            PopupBox(POPUP_X, POPUP_Y, texts_max_width+2, len(texts)+2),
            TextBox(get_texts, POPUP_X+1, POPUP_Y+1),
        ])