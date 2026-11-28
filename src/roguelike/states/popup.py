from ..state import State
from ..text import Text
from ..state_transitions import PopState
from .. import drawables


class Popup(State):
    EXIT = 'exit'

    def __init__(self, texts: list[Text]):
        actions = {
            Popup.EXIT: PopState(),
        }
        drawable = drawables.Popup(texts)
        super().__init__(
            actions, drawable
        )
            