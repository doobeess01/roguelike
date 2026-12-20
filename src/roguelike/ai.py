from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tcod.ecs import Entity

import random

from .action import Action
from .actions import Move, Melee, Wait
from .direction import Direction
from .pathfinding import find_path_to
from .components import Position, AIState, Wandering, Pursuing


def get_direction_towards_pos(start: Position, dest: Position) -> tuple[Direction | None, bool]:
    path = find_path_to(start, dest)
    if len(path) == 0:
        return None, False
    direction = path[0] - start
    return direction, len(path) == 1


def ai_choose_action(actor: Entity) -> Action:
    ai_state = actor.components.setdefault(AIState, Wandering())

    action_choices: dict[Action, int] = {}

    match ai_state:
        case Pursuing():
            actor_position = actor.components[Position]
            direction, adjacent = get_direction_towards_pos(actor_position, ai_state.last_seen)
            if direction is not None:
                if adjacent and ai_state.last_seen == ai_state.target.components[Position]:
                    action_choices[Melee(direction)] = 100
                elif Move(direction).check(actor) is None:
                    action_choices[Move(direction)] = 100
            else:
                from . import g
                from .entity_tools import get_name
                g.message_log.log(f'{get_name(actor)} loses player...')
                actor.components[AIState] = Wandering()
                return ai_choose_action(actor)

        case Wandering():
            possible_movements = [Direction(x, y) for x in (-1,0,1) for y in (-1,0,1) if (x,y) != (0,0)]

            while len(possible_movements) > 0:
                direction = random.choice(possible_movements)
                possible_movements.remove(direction)
                if Move(direction).check(actor) is None:  # Destination square is occupied by neither a blocking entity nor a wall
                    action_choices[Move(direction)] = 100

        case _:
            pass

    action_choices[Wait()] = 0

    best_action = max(action_choices, key=lambda action: action_choices[action])

    return best_action