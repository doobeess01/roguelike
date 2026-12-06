from .. import g
from ..events import Damage, Death
from ..components import HP


def apply_damage(damage: Damage):
    damage.target.components[HP] -= damage.amount


def check_death(damage: Damage):
    if damage.target.components[HP] <= 0:
        g.event_bus.publish(Death(entity=damage.target))
