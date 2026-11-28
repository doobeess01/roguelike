from dataclasses import dataclass

from .. import g
from ..drawable import Drawable


@dataclass
class MessageLog(Drawable):
    x: int
    y: int
    rows: int

    def draw(self):
        messages = g.message_log.get_latest_messages(self.rows)
        for i, message in enumerate(messages):
            message.text_with_count.print(self.x, self.y+i)