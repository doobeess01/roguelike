from collections.abc import Callable

from .drawable import Drawable


class State:
    def __init__(self, actions: dict[str, Callable[[], None]] | None = None, drawable: Drawable | None = None):
        self.actions = actions or {}
        self.drawable = drawable

    def update(self):
        pass

    def draw(self):
        if self.drawable is not None:
            self.drawable.draw()

    def execute_action(self, action_str: str):
        if self.actions.get(action_str, False):
            self.actions[action_str]()

    def on_enter(self):
        ...

    def on_exit(self):
        ...