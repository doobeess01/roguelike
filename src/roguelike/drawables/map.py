import numpy as np
from dataclasses import dataclass
from collections import defaultdict
from tcod.ecs import Entity
import tcod.camera

from .. import g
from ..drawable import Drawable
from ..components import Position, Graphic, MapShape, Tiles, Visible, Remembered
from ..tags import IsItem
from ..tiles import TILE_DATA
from ..direction import direction_from_tuple


def get_entity_render_priority(entity: Entity):
    if IsItem in entity.tags:
        return 1
    elif g.is_player(entity):
        return 3
    return 2  # entity is an NPC


@dataclass
class Map(Drawable):
    x: int
    y: int
    screen_shape: tuple[int, int]

    def draw(self):
        # Render tiles

        player_pos = g.player().components[Position]

        map_ = player_pos.map_
        map_shape = map_.components[MapShape]

        player_ij = player_pos.ij
        camera_ij = tcod.camera.get_camera(self.screen_shape, player_ij)
        screen_slice, world_slice = tcod.camera.get_slices(self.screen_shape, map_shape, camera_ij)

        visible = map_.components[Visible]
        not_visible = ~visible

        remembered = map_.components[Remembered]
        g.console.rgb[self.y:,self.x:][screen_slice] = np.where(
            remembered,
            TILE_DATA["graphic"][map_.components[Tiles][world_slice]],
            g.console.rgb[self.y:,self.x:][screen_slice]
        )

        # Render entities

        offset_from_camera = direction_from_tuple(camera_ij, ij=True)

        cell_priorities: defaultdict[Position, int] = defaultdict(int)

        for entity in g.registry.Q.all_of(components=[Position, Graphic]):
            true_pos = entity.components[Position]
            # Skip if not in FOV
            if not visible[true_pos.ij]:
                continue
            if cell_priorities[true_pos] <= (priority := get_entity_render_priority(entity)):
                cell_priorities[true_pos] = priority
                rendered_pos = true_pos - offset_from_camera
                graphic = entity.components[Graphic]
                g.console.rgb[self.y:,self.x:][rendered_pos.y, rendered_pos.x] = graphic

        g.console.rgb[self.y:,self.x:][screen_slice]['fg'][not_visible] //= 2
        g.console.rgb[self.y:,self.x:][screen_slice]['bg'][not_visible] //= 2