from .. import g
from ..event import Event
from ..events import Message


def log_message_if_needed(event: Event):
    if not isinstance(event, Message):
        g.event_bus.publish(Message(event))
        