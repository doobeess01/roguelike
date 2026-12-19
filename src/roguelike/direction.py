from typing import Literal


class Direction:
    def __init__(self, x: Literal[-1, 0, 1], y: Literal[-1, 0, 1]):
        self.x = x
        self.y = y


def direction_from_tuple(t: tuple[Literal[-1, 0, 1],Literal[-1, 0, 1]], ij: bool = False):
    return Direction(t[0], t[1]) if not ij else Direction(t[1], t[0])