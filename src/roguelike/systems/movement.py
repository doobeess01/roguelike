from tcod.ecs import Entity

from .. import g
from ..tags import IsActor
from ..components import Position
from ..stealth import handle_npc_noticing, handle_npcs_noticing, update_pursuing_npc, update_pursuing_npcs


def move_entity(entity: Entity, position: Position):
    old = entity.components[Position]
    entity.components[Position] = position
    if IsActor in entity.tags:
        if g.is_player(entity):
            handle_npcs_noticing()
            update_pursuing_npcs(old)
        else:
            handle_npc_noticing(entity)
            update_pursuing_npc(entity, g.player().components[Position])