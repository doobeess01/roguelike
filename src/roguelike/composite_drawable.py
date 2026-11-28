from .drawable import Drawable


class CompositeDrawable(Drawable):
    def __init__(self, drawables: list[Drawable]):
        self.drawables = drawables

    def draw(self):
        for drawable in self.drawables:
            drawable.draw()