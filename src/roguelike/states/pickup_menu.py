from .item_menu import ItemMenu

from .. import g
from ..components import Position
from ..tags import IsItem
from ..player_do import PlayerDo
from ..actions import PickUp


class PickUpMenu(ItemMenu):
    def __init__(self):
        super().__init__(
            title="Pick up which?", 
            query=g.registry.Q.all_of(tags=[g.player().components[Position], IsItem]), 
            action=lambda item: PlayerDo(PickUp(item))(), 
            no_items_text="You have nothing to drop.",
        )