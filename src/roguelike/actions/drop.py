from tcod.ecs import Entity

from ..action import Impossible
from .item_action import ItemAction
from ..components import Position
from ..tags import CarriedBy


class Drop(ItemAction):
    def check(self, actor: Entity) -> Impossible | None:
        pass

    def _execute(self, actor: Entity):
        del self.item.relation_tag[CarriedBy]
        self.item.components[Position] = actor.components[Position]