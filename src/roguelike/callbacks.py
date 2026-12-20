from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tcod.ecs import Entity

from tcod.ecs import callbacks

from . import g
from .components import Position, RecentPositions
from .fov import update_fov


def on_position_changed(entity: Entity, old: Position | None, new: Position | None):
    if old is not None:
        entity.tags.remove(old)
        entity.tags.remove(old.map_)
    if new is not None:
        entity.tags.add(new)
        entity.tags.add(new.map_)
        if entity.components.get(RecentPositions) is not None and old is not None:
            entity.components[RecentPositions].append(old)
        if g.is_player(entity):
            update_fov(new)


def register_all():
    callbacks.register_component_changed(component=Position)(on_position_changed)