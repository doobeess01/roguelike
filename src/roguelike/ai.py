from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tcod.ecs import Entity

import random

from . import g
from .action import Action
from .actions import Move, Melee, Wait
from .direction import Direction
from .pathfinding import find_path_to
from .components import Position, Attitude


def get_direction_towards_pos(start: Position, dest: Position) -> tuple[Direction | None, bool]:
    path = find_path_to(start, dest)
    if len(path) == 0:
        return None, False
    direction = path[0] - start
    return direction, len(path) == 1


def ai_choose_action(actor: Entity) -> Action:
    action: Action | None = None

    if actor.components[Attitude] == Attitude.HOSTILE:
        actor_position = actor.components[Position]
        direction, adjacent = get_direction_towards_pos(actor_position, g.player().components[Position])
        if direction is not None:
            if adjacent:
                action = Melee(direction)
            elif Move(direction).check(actor) is None:
                action = Move(direction)

    else:
        possible_movements = [Direction(x, y) for x in (-1,0,1) for y in (-1,0,1) if (x,y) != (0,0)]

        while len(possible_movements) > 0:
            direction = random.choice(possible_movements)
            possible_movements.remove(direction)
            if Move(direction).check(actor) is None:  # Destination square is occupied by neither a blocking entity nor a wall
                action = Move(direction)

    if action is None:
        action = Wait()

    return action