from typing import TYPE_CHECKING, Any, Final, NamedTuple
from enum import Enum, auto
from typing_extensions import TypeForm
from dataclasses import dataclass

if TYPE_CHECKING:
    from tcod.ecs import Entity

import numpy as np
from numpy.typing import NDArray

from .direction import Direction


class Position:
    def __init__(self, x: int, y: int, map_: Entity) -> None:
        self.x = x
        self.y = y
        self.map_ = map_
    def __eq__(self, other: Any) -> bool:
        if isinstance(other, Position):
            return self.x == other.x and self.y == other.y and self.map_ == other.map_
        return False
    def __hash__(self) -> int:
        return hash((self.x, self.y, self.map_))
    def __add__(self, other: Any):
        if isinstance(other, Direction):
            return Position(self.x+other.x, self.y+other.y, self.map_)
        if isinstance(other, Position):
            return Direction(self.x+other.x, self.y+other.y)
        return NotImplemented
    def __sub__(self, other: Any):
        if isinstance(other, Direction):
            return Position(self.x-other.x, self.y-other.y, self.map_)
        if isinstance(other, Position):
            return Direction(self.x-other.x, self.y-other.y)
        return NotImplemented
    @property
    def ij(self):
        return (self.y, self.x)


class Graphic(NamedTuple):
    ch: int
    fg: tuple[int, int, int] = (255,255,255)
    bg: tuple[int, int, int] = (0,0,0)


class MapShape(NamedTuple):
    """Map shape tuple."""
    height: int
    width: int

Tiles: Final = ('Tiles', TypeForm(NDArray[np.uint8]))
Visible: Final = ('Visible', TypeForm(NDArray[np.bool_]))
Remembered: Final = ('Remembered', TypeForm(NDArray[np.bool_]))

Name: Final = ('Name', str)

HP: Final = ('HP', int)
Attack: Final = ('Attack', int)


class Attitude(Enum):
    HOSTILE = auto()
    NEUTRAL = auto()


@dataclass
class AIState:
    '''Base class for AI state.'''
    pos: Position | None = None

class Wandering(AIState):
    '''AI state for when there is no currently or recently visible target.'''

class Investigating(AIState):
    '''AI state for investigating a noise.'''

class Pursuing(AIState):
    '''AI state for pursuing a target.'''