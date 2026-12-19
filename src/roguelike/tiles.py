"""Tile definitions."""

from __future__ import annotations

from typing import NamedTuple

import numpy as np
import numpy.typing as npt

from .components import Graphic
from . import colors


GRAPHIC_DTYPE = np.dtype(
    [
        ("ch", np.intc),
        ("fg", "3B"),
        ("bg", "3B"),
    ]
)
"""Tile graphic data type."""

TILE_DTYPE = np.dtype(
    [
        ("name", np.object_),
        ("graphic", GRAPHIC_DTYPE),
        ("walkable", np.bool_),
        ("transparent", np.bool_),
    ]
)
"""Tile data type."""


class NewTile(NamedTuple):
    """Helper class for new tiles."""

    name: str
    graphic: Graphic
    walkable: bool = False
    transparent: bool = False


TILE_DATA: npt.NDArray[np.void] = np.array(
    [
        NewTile(name="wall", graphic=Graphic(ord("#"), *colors.tiles.WALL), walkable=False, transparent=False),
        NewTile(name="floor", graphic=Graphic(ord("."), *colors.tiles.FLOOR), walkable=True, transparent=True),
    ],
    dtype=TILE_DTYPE,
)
"""Tile database."""


TILE_ID = {name: i for i, name in enumerate(TILE_DATA["name"])}