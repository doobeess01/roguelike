from collections.abc import Iterable
from .drawable import Drawable


class CompositeDrawable(Drawable):
    def __init__(self, drawables: Iterable[Drawable]):
        self.drawables = drawables

    def draw(self):
        for drawable in self.drawables:
            drawable.draw()