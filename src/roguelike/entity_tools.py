from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tcod.ecs import Entity

from . import g
from .components import Name, Position
from .tags import IsItem, CarriedBy


def get_name(entity: Entity):
    return entity.components[Name]

def get_entities_at(position: Position):
    return g.registry.Q.all_of(tags=[position])

def get_inventory(entity: Entity):
    return g.registry.Q.all_of(tags=[IsItem], relations=[(CarriedBy, entity)])

def get_position(entity: Entity):
    return entity.components[Position]