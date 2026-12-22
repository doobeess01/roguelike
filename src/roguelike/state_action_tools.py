from collections.abc import Callable
from .direction import Direction


ACTION_STR_TO_DIRECTIONS = {
    'north': Direction(0,-1),
    'northeast': Direction(1,-1),
    'east': Direction(1,0),
    'southeast': Direction(1,1),
    'south': Direction(0,1),
    'southwest': Direction(-1,1),
    'west': Direction(-1,0),
    'northwest': Direction(-1,-1),
}


DirectionalStateAction = Callable[[Direction], Callable[[], None]]

def get_directional_actions(action: DirectionalStateAction):
    return {action_str: action(direction) for action_str, direction in ACTION_STR_TO_DIRECTIONS.items()}