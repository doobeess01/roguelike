from collections.abc import Callable

from .. import g
from functools import partial
from ..components import Position
from ..direction import Direction
from .. import drawables
from ..state import State
from ..state_registry import register
from ..state_id import StateID
from ..state_transitions import PopState
from ..state_action_tools import get_directional_actions
from ..ui_constants import CONSOLE_WIDTH, CONSOLE_HEIGHT


@register(StateID.DEBUG_SPECTATOR)
class DebugSpectator(State):
    def __init__(self):
        move_pov_action_factory: Callable[[Direction], Callable[[], None]] = lambda direction: partial(self.move_pov, direction)
        actions: dict[str, Callable[[], None]] = {
            **get_directional_actions(move_pov_action_factory),
            'exit': PopState(),
            'toggle_debug_spectator': PopState(),
        }

        self.pov: Position = g.player().components[Position]

        drawable = drawables.Map(0,0,(CONSOLE_WIDTH,CONSOLE_HEIGHT), lambda: self.pov)

        super().__init__(actions, drawable)

    def move_pov(self, direction: Direction):
        self.pov += direction

    def on_enter(self):
        g.debug_omniscient = True

    def on_exit(self):
        g.debug_omniscient = False
