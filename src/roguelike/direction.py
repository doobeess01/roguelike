class Direction:
    def __init__(self, x: int, y: int):
        self.x = x
        self.y = y


def direction_from_tuple(t: tuple[int, int], ij: bool = False):
    return Direction(t[0], t[1]) if not ij else Direction(t[1], t[0])