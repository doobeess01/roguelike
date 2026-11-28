from dataclasses import dataclass

from ..drawable import Drawable
from ..text import Text


@dataclass
class TextBox(Drawable):
    texts: list[Text]
    x: int
    y: int
    max_width: int = 0
    max_height: int = 0

    def draw(self):
        for i, text in enumerate(self.texts):
            text.print(self.x, self.y+i)