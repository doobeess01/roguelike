import numpy as np

from tcod.map import compute_fov
from tcod.constants import FOV_SYMMETRIC_SHADOWCAST

from . import g
from .tiles import TILE_DATA
from .components import Position, Tiles, Visible, Remembered, MapShape


def update_fov(pos: Position, clear: bool = False):
    map_ = pos.map_

    if (map_.components.get(Visible) is None) or clear:
        map_.components[Visible] = map_.components[Remembered] = np.zeros(map_.components[MapShape], dtype=bool) if not g.debug_omniscient else np.ones(map_.components[MapShape], dtype=bool)

    if not g.debug_omniscient:
        map_.components[Visible] = compute_fov(
            transparency=TILE_DATA["transparent"][map_.components[Tiles]],
            pov=pos.ij,
            radius=10,
            algorithm=FOV_SYMMETRIC_SHADOWCAST
        )

        map_.components[Remembered] |= map_.components[Visible]