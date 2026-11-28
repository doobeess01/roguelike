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


class Game(State):
    MOVE: Callable[[str], str] = lambda direction: 'move_'+direction
    WAIT = 'wait'
    VIEW_INVENTORY = 'open_inventory'

    def __init__(self):
        playerdo_actions: dict[str, Callable[[], None]] = {action_str: PlayerDo(action) for action_str, action in {
            # State actions that use PlayerDo
            Game.WAIT: Wait(),
        }.items()}

        actions: dict[str, Callable[[], None]] = playerdo_actions | {
            # State actions that don't use PlayerDo
            Game.VIEW_INVENTORY: PushState(state_id.INVENTORY_VIEW),

            Game.MOVE('north'): Bump(Direction(0,-1)),
            Game.MOVE('northeast'): Bump(Direction(1,-1)),
            Game.MOVE('east'): Bump(Direction(1,0)),
            Game.MOVE('southeast'): Bump(Direction(1,1)),
            Game.MOVE('south'): Bump(Direction(0,1)),
            Game.MOVE('southwest'): Bump(Direction(-1,1)),
            Game.MOVE('west'): Bump(Direction(-1,0)),
            Game.MOVE('northwest'): Bump(Direction(-1,-1)),
        }

        super().__init__(actions=actions, drawable=drawables.MainGame())

    def update(self):
        g.simulation.advance()