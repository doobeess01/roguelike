from tcod.ecs import Entity

from .. import g
from ..state_transitions import SwitchState
from ..entity_tools import get_name, get_inventory
from .item_menu import ItemMenu
from ..state_ids import StateID
from ..state_registry import register


def view_item(item: Entity):
    SwitchState(StateID.GAME)()
    g.message_log.log(f'It seems to be a {get_name(item)}.')


@register(StateID.INVENTORY_VIEW)
class InventoryView(ItemMenu):
    def __init__(self):
        super().__init__(
            title="Examine which item?",
            query=get_inventory(g.player()),
            action=view_item,
            no_items_text="You are carrying nothing."
        )