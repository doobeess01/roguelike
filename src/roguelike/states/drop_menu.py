from .item_menu import ItemMenu

from .. import g
from ..entity_tools import get_inventory
from ..player_do import PlayerDo
from ..actions import Drop
from ..state_ids import StateID
from ..state_registry import register


@register(StateID.DROP_MENU)
class DropMenu(ItemMenu):
    def __init__(self):
        super().__init__(
            title="Drop which?", 
            query=get_inventory(g.player()), 
            action=lambda item: PlayerDo(Drop(item))(), 
            no_items_text="You have nothing to drop.",
        )