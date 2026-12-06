from collections.abc import Iterable
from typing import Protocol
from tcod.ecs import Entity
from tcod.ecs.query import BoundQuery

from ..state import State
from .plugins.menu import Menu, MenuOption
from .. import drawables
from ..state_transitions import PopState
from ..text import Text
from ..entity_tools import get_name


class ItemAction(Protocol):
    def __init__(self, item: Entity):
        ...

    def __call__(self) -> None:
        ...


def get_option_text_from_item(item: Entity): 
    return Text(f"{get_name(item)}")

def get_options_from_items(action_type: type[ItemAction], items_query: BoundQuery) -> Iterable[MenuOption]:
    return map(lambda item: MenuOption(get_option_text_from_item(item), action_type(item)), items_query)


class ItemMenu(State):
    def __init__(self, *, title: str, query: BoundQuery, action_type: type[ItemAction], no_items_text: str = "You are carrying nothing."):
        self.title = title
        self.no_items_text = no_items_text
        self.menu: Menu | None = Menu(get_options_from_items(action_type, query)) if len(list(query)) > 0 else None
        actions = {
            'exit': PopState(),
        } | (self.menu.actions if self.menu is not None else {})
        drawable = drawables.Popup(self.get_texts)
        super().__init__(actions, drawable)

    def get_texts(self):
        if self.menu is not None:
            return [Text(self.title), Text("")] + self.menu.get_texts()
        return [Text(self.no_items_text)]