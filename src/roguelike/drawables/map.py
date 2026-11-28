from dataclasses import dataclass
import tcod.camera

from .. import g
from ..drawable import Drawable
from ..components import Position, Graphic, MapShape, Tiles
from ..tiles import TILE_DATA
from ..direction import direction_from_tuple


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

        g.console.rgb[self.y:, self.x:][screen_slice] = TILE_DATA[map_.components[Tiles][world_slice]]["graphic"]

        # Render entities

        offset_from_camera = direction_from_tuple(camera_ij, ij=True)

        for entity in g.registry.Q.all_of(components=[Position, Graphic]):
            rendered_pos = entity.components[Position] - offset_from_camera
            graphic = entity.components[Graphic]
            g.console.rgb[self.y:,self.x:][rendered_pos.y, rendered_pos.x] = graphic