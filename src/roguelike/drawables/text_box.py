from collections.abc import Callable
from dataclasses import dataclass

from ..drawable import Drawable
from ..text import Styled


@dataclass
class TextBox(Drawable):
    get_texts: Callable[[], list[Styled]]
    x: int
    y: int
    max_width: int = 0
    max_height: int = 0

    def draw(self):
        texts = self.get_texts()
        for i, text in enumerate(texts):
            text.print(self.x, self.y+i)