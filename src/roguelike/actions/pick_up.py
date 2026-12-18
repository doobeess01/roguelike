from tcod.ecs import Entity

from ..action import Impossible
from .item_action import ItemAction
from ..components import Position
from ..tags import CarriedBy


class PickUp(ItemAction):
    def check(self, actor: Entity) -> Impossible | None:
        pass

    def _execute(self, actor: Entity):
        self.item.relation_tag[CarriedBy] = actor
        del self.item.components[Position]