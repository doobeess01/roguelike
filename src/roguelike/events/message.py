from dataclasses import dataclass

from ..event import Event


@dataclass
class Message(Event):
    source_event: Event