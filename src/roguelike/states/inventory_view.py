from tcod.ecs import Entity

from .. import g
from ..state_transitions import PopState
from ..entity_tools import get_name, get_inventory
from .item_menu import ItemMenu


class ViewItem:
    def __init__(self, item: Entity):
        self.item = item

    def __call__(self) -> None:
        PopState()()
        g.message_log.log(f'It seems to be a {get_name(self.item)}.')


class InventoryView(ItemMenu):
    def __init__(self):
        super().__init__(
            title="Examine which item?",
            query=get_inventory(g.player()),
            action_type=ViewItem,
        )