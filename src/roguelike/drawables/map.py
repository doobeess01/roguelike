import numpy as np
from functools import partial
from collections.abc import Callable
from dataclasses import dataclass, field
from collections import defaultdict
from tcod.ecs import Entity
import tcod.camera

from .. import g
from ..drawable import Drawable
from ..components import Position, Graphic, MapShape, Tiles, Visible, Remembered
from ..tags import IsItem
from ..tiles import TILE_DATA
from ..direction import direction_from_tuple
from ..entity_tools import get_position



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
    get_center: Callable[[], Position] = field(default_factory=lambda: partial(get_position, g.player()))

    def draw(self):
        # Render tiles

        center_pos = self.get_center()
        
        map_ = center_pos.map_
        map_shape = map_.components[MapShape]

        center_ij = center_pos.ij
        camera_ij: tuple[int,int] = tcod.camera.get_camera(self.screen_shape, center_ij)
        screen_slices, world_slices = tcod.camera.get_slices(self.screen_shape, map_shape, camera_ij)

        visible = map_.components[Visible] if not g.debug_omniscient else np.ones(map_shape, dtype=bool)
        not_visible = ~visible

        remembered = map_.components[Remembered] if not g.debug_omniscient else np.ones(map_shape, dtype=bool)

        g.console.rgb[self.y:,self.x:][screen_slices] = np.where(
            remembered[world_slices],
            TILE_DATA["graphic"][map_.components[Tiles][world_slices]],
            g.console.rgb[self.y:,self.x:][screen_slices]
        )

        # Render entities

        offset_from_camera = direction_from_tuple(camera_ij, ij=True)

        cell_priorities: defaultdict[Position, int] = defaultdict(int)

        for entity in g.registry.Q.all_of(components=[Position, Graphic]):
            true_pos = entity.components[Position]
            rendered_pos = true_pos - offset_from_camera

            # Skip if not in FOV
            if not_visible[true_pos.ij]:
                continue
            if (not self.x <= rendered_pos.x <= self.x+self.screen_shape[1]) or (not self.x <= rendered_pos.y <= self.y+self.screen_shape[0]):
                continue
            if cell_priorities[true_pos] <= (priority := get_entity_render_priority(entity)):
                cell_priorities[true_pos] = priority
                graphic = entity.components[Graphic]
                g.console.rgb[self.y:,self.x:][rendered_pos.y, rendered_pos.x] = graphic

        g.console.rgb[self.y:,self.x:][screen_slices]['fg'][not_visible[world_slices]] //= 3
        g.console.rgb[self.y:,self.x:][screen_slices]['bg'][not_visible[world_slices]] //= 3