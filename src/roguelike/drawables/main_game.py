from dataclasses import dataclass

from .. import g
from ..ui_constants import MESSAGE_LOG_ROWS, MESSAGE_LOG_Y, CONSOLE_WIDTH
from ..drawable import Drawable
from ..composite_drawable import CompositeDrawable
from .map import Map
from .message_log import MessageLog


@dataclass
class HorizontalLine(Drawable):
    y: int
    
    def draw(self):
        g.console.print(0,self.y,'─'*CONSOLE_WIDTH)


class MainGame(CompositeDrawable):
    def __init__(self):
        super().__init__([
            Map(0, 0, (MESSAGE_LOG_Y-1, CONSOLE_WIDTH)),
            MessageLog(0, MESSAGE_LOG_Y, MESSAGE_LOG_ROWS),
            HorizontalLine(MESSAGE_LOG_Y-1),
        ])
