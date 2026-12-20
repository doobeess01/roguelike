from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tcod.ecs import Entity

import random

from . import g
from .action import Action
from .actions import Move, Melee, Wait
from .direction import Direction
from .pathfinding import find_path_to
from .components import Position, Attitude, AIState, Wandering, Pursuing, RecentPositions
from .fov import check_line_of_sight


def get_direction_towards_pos(start: Position, dest: Position) -> tuple[Direction | None, bool]:
    path = find_path_to(start, dest)
    if len(path) == 0:
        return None, False
    direction = path[0] - start
    return direction, len(path) == 1


def update_ai_state(actor: Entity) -> None:
    if actor.components.get(AIState) is None:
        actor.components[AIState] = Wandering()

    ai_state = actor.components[AIState]
    actor_position = actor.components[Position]
    map_ = actor_position.map_
    new_ai_state: AIState | None = None

    match ai_state:
        case Pursuing():
            target_position = ai_state.target.components[Position]
            for recent_position in [target_position] + ai_state.target.components[RecentPositions][::-1]:
                if check_line_of_sight(actor_position, recent_position, map_):
                    ai_state.last_seen = recent_position
                    break
            if actor_position == ai_state.last_seen:
                print('Wandering now...')
                new_ai_state = Wandering()
        case Wandering():
            if actor.components[Attitude] == Attitude.HOSTILE and check_line_of_sight(actor_position, g.player().components[Position], map_):
                new_ai_state = Pursuing(g.player())
                print('Pursuing now!!')
        case _:
            pass

    if new_ai_state is not None:
        actor.components[AIState] = new_ai_state
        update_ai_state(actor)


def ai_choose_action(actor: Entity) -> Action:
    update_ai_state(actor)

    action_choices: dict[Action, int] = {}

    match (ai_state := actor.components[AIState]):
        case Pursuing():
            actor_position = actor.components[Position]
            direction, adjacent = get_direction_towards_pos(actor_position, ai_state.last_seen)
            if direction is not None:
                if adjacent and ai_state.last_seen == ai_state.target.components[Position]:
                    action_choices[Melee(direction)] = 100
                elif Move(direction).check(actor) is None:
                    action_choices[Move(direction)] = 100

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