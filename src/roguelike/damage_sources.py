from dataclasses import dataclass

from tcod.ecs import Entity

from .damage_source import DamageSource


@dataclass
class MeleeAttack(DamageSource):
    attacker: Entity