from collections.abc import Iterable, Callable
from functools import partial

from tcod.ecs import Entity
from tcod.ecs.query import BoundQuery

from ..state import State
from .plugins.menu import Menu, MenuOption
from .. import drawables
from ..state_transitions import PopState
from ..text import Styled
from ..entity_tools import get_name


ItemAction = Callable[[Entity], None]


def get_option_text_from_item(item: Entity): 
    return Styled(f"{get_name(item)}")

def get_options_from_items(action: ItemAction, items_query: BoundQuery) -> Iterable[MenuOption]:
    return map(lambda item: MenuOption(get_option_text_from_item(item), partial(action, item)), items_query)


class ItemMenu(State):
    def __init__(self, *, title: str, query: BoundQuery, action: ItemAction, no_items_text: str = "No items."):
        self.title = title
        self.no_items_text = no_items_text
        self.menu: Menu | None = Menu(get_options_from_items(action, query)) if len(list(query)) > 0 else None
        actions = {
            'exit': PopState(),
        } | (self.menu.actions if self.menu is not None else {})
        drawable = drawables.Popup(self.get_texts)
        super().__init__(actions, drawable)

    def get_texts(self):
        if self.menu is not None:
            return [Styled(self.title), Styled("")] + self.menu.get_texts()
        return [Styled(self.no_items_text)]