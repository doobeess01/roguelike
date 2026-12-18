from collections.abc import Callable

from .. import g
from ..state import State
from .. import state_id
from ..state_transitions import PushState
from ..actions import Move, Wait, Melee
from ..direction import Direction
from ..player_do import PlayerDo 
from .. import drawables


class ActionDispatch:
    def __call__(self) -> None:
        pass


class Bump(ActionDispatch):
    def __init__(self, direction: Direction):
        self.direction = direction

    def __call__(self) -> None:
        if not isinstance((melee_action := Melee(self.direction)).check(g.player()), Melee.NoFighterThere):
            PlayerDo(melee_action)()
            return
        else:
            PlayerDo(Move(self.direction))()
            return


MOVE: Callable[[str], str] = lambda direction: 'move_'+direction


class Game(State):
    MOVE: Callable[[str], str] = lambda direction: 'move_'+direction

    def __init__(self):
        actions: dict[str, Callable[[], None]] = {
            'open_inventory': PushState(state_id.INVENTORY_VIEW),
            'pick_up_item': PushState(state_id.PICK_UP_MENU),
            'drop_item': PushState(state_id.DROP_MENU),

            'wait': PlayerDo(Wait()),
            'north': Bump(Direction(0,-1)),
            'northeast': Bump(Direction(1,-1)),
            'east': Bump(Direction(1,0)),
            'southeast': Bump(Direction(1,1)),
            'south': Bump(Direction(0,1)),
            'southwest': Bump(Direction(-1,1)),
            'west': Bump(Direction(-1,0)),
            'northwest': Bump(Direction(-1,-1)),
        }

        super().__init__(actions=actions, drawable=drawables.MainGame())

    def update(self):
        g.simulation.advance()