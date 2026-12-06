from .. import g
from ..event import Event
from ..events import Damage, Death, Message
from ..damage_sources import MeleeAttack
from ..text import Text
from ..entity_tools import get_name
from ..colors import messages as message_colors



def _get_message_from_damage(damage: Damage) -> Text:
    message_text: Text

    match damage.source:
        case MeleeAttack():
            message_text = Text(
                f"{get_name(damage.source.attacker)} attacks {get_name(damage.target)} for {damage.amount} damage!",
                *(message_colors.PLAYER_ATTACKS_NPC if g.is_player(damage.source.attacker) else (message_colors.NPC_ATTACKS_PLAYER if g.is_player(damage.target) else message_colors.NPC_ATTACKS_NPC))
            )
        case _:
            message_text = Text(
                f"{get_name(damage.target)} takes {damage.amount} damage!"
            )

    return message_text


def get_message_from_event(event: Event) -> Text | None:
    match event:
        case Damage():
            return _get_message_from_damage(event)
        case Death():
            return Text(
                f"{get_name(event.entity)} dies!",
                *message_colors.ENTITY_DIED
            )
        case _:
            return None


def log_message(message_event: Message):
    message = get_message_from_event(message_event.source_event)
    if message is not None:
        g.message_log.log(message.text, message.fg, message.bg)
