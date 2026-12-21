from tcod.ecs import Entity

from .. import g
from ..components import HP
from ..colors.messages import PLAYER_ATTACKS_NPC, NPC_ATTACKS_PLAYER, NPC_ATTACKS_NPC, ENTITY_DIED
from ..damage_source import DamageSource
from ..damage_sources import MeleeAttack
from ..entity_tools import get_name


def deal_damage(target: Entity, amount: int, source: DamageSource | None = None):
    if source is None:
        source = DamageSource()

    target.components[HP] -= amount

    report_damage(target, amount, source)

    if target.components[HP] <= 0:
        kill_entity(target)


def report_damage(target: Entity, amount: int, source: DamageSource):
    match source:
        case MeleeAttack():
            color = PLAYER_ATTACKS_NPC if g.is_player(source.attacker) else (NPC_ATTACKS_PLAYER if g.is_player(target) else NPC_ATTACKS_NPC)
            g.message_log.log(f"{get_name(source.attacker)} attacks {get_name(target)} for {amount} damage!", *color)
        case _:
            g.message_log.log(f"{get_name(target)} takes {amount} damage!")


def kill_entity(entity: Entity):
    g.simulation.remove_actor(entity)
    g.message_log.log(f"{get_name(entity)} dies!", *ENTITY_DIED)
    entity.clear()