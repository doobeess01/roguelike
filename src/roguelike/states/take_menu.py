from .item_menu import ItemMenu

from .. import g
from ..components import Position
from ..tags import IsItem
from ..player_do import PlayerDo
from ..actions import Take
from ..state_registry import register
from ..state_ids import StateID


@register(StateID.TAKE_MENU)
class TakeMenu(ItemMenu):
    def __init__(self):
        super().__init__(
            title="Take which?", 
            query=g.registry.Q.all_of(tags=[g.player().components[Position], IsItem]), 
            action=lambda item: PlayerDo(Take(item))(), 
            no_items_text="There are no items here.",
        )