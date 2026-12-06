from typing import TYPE_CHECKING
from dataclasses import dataclass

from ..event import Event
from ..damage_source import DamageSource

if TYPE_CHECKING:
    from tcod.ecs import Entity


@dataclass
class Damage(Event):
    source: DamageSource | None
    target: Entity
    amount: int