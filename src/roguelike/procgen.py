import random
import numpy as np
from numpy.typing import NDArray

from tcod.ecs import Entity

from . import g
from .components import MapShape, Tiles
from .tiles import TILE_ID


def generate_layout(shape: tuple[int,int], level_number: int) -> NDArray[np.uint8]:
    tiles = np.full(shape, TILE_ID["wall"])
    tiles[1:-1, 1:-1] = TILE_ID["floor"]

    return tiles


def generate_level(level_number: int) -> Entity:
    # TODO: figure out rendering crash with larger maps
    # shape = MapShape(random.randint(40, 80), random.randint(40, 80))
    shape = MapShape(20, 20)

    tiles = generate_layout(shape, level_number)

    map_ = g.registry.new_entity(
        components={
            MapShape: shape,
            Tiles: tiles,
        }
    )

    return map_