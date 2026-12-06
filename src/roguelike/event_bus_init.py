from .event_bus import EventBus
from .event import Event
from .events import Damage, Death, Message
from .event_listeners import damage, death, message, any
from .event_bus import Phase


def get_event_bus():
    event_bus = EventBus()

    event_bus.subscribe(Event, any.log_message_if_needed, phase=Phase.OBSERVE)

    event_bus.subscribe(Message, message.log_message)

    event_bus.subscribe(Damage, damage.apply_damage)
    event_bus.subscribe(Damage, damage.check_death, phase=Phase.OBSERVE, before=any.log_message_if_needed)

    event_bus.subscribe(Death, death.add_deletion_tag)

    return event_bus