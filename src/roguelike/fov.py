import numpy as np

from tcod.ecs import Entity
from tcod.map import compute_fov
from tcod.los import bresenham
from tcod.constants import FOV_SYMMETRIC_SHADOWCAST

from . import g
from .tiles import TILE_DATA
from .components import Position, Tiles, Visible, Remembered, MapShape


def get_transparency(map_: Entity):
    transparency = TILE_DATA["transparent"][map_.components[Tiles]]
    return transparency


def update_fov(pos: Position, clear: bool = False):
    map_ = pos.map_

    if (map_.components.get(Visible) is None) or clear:
        map_.components[Visible] = map_.components[Remembered] = np.zeros(map_.components[MapShape], dtype=bool) if not g.debug_omniscient else np.ones(map_.components[MapShape], dtype=bool)

    if not g.debug_omniscient:
        map_.components[Visible] = compute_fov(
            transparency=get_transparency(map_),
            pov=pos.ij,
            radius=10,
            algorithm=FOV_SYMMETRIC_SHADOWCAST
        )

        map_.components[Remembered] |= map_.components[Visible]


def check_line_of_sight(start: Position, end: Position) -> bool:
    '''Returns True if a Bresenham line between, but not including, two positions is unobstructed.'''
    map_ = start.map_
    assert start.map_ == end.map_
    line = bresenham(start.ij, end.ij)
    transparency = get_transparency(map_)
    for index in line[1:-1]:
        if not transparency[*index]:
            return False
    return True