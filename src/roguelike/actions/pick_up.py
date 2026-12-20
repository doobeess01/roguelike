from tcod.ecs import Entity

from .. import g
from ..action import Impossible
from .item_action import ItemAction
from ..components import Position
from ..tags import CarriedBy
from ..entity_tools import get_name


class PickUp(ItemAction):
    def check(self, actor: Entity) -> Impossible | None:
        pass

    def _execute(self, actor: Entity):
        self.item.relation_tag[CarriedBy] = actor
        del self.item.components[Position]
        g.message_log.log(f'You pick up the {get_name(self.item)}.')
        return 100