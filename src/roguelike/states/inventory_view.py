from tcod.ecs import Entity

from .. import g
from ..state_transitions import SwitchState
from .. import state_id
from ..entity_tools import get_name, get_inventory
from .item_menu import ItemMenu


def view_item(item: Entity):
    SwitchState(state_id.GAME)()
    g.message_log.log(f'It seems to be a {get_name(item)}.')


class InventoryView(ItemMenu):
    def __init__(self):
        super().__init__(
            title="Examine which item?",
            query=get_inventory(g.player()),
            action=view_item,
            no_items_text="You are carrying nothing."
        )