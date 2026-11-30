import pytest

import tcod.ecs

from .. import g
from ..simulation import Simulation
from ..event_bus_init import get_event_bus
from ..components import HP, Name
from ..events import Damage
from ..message_log import MessageLog


@pytest.fixture(autouse=True)
def initialize_globals():
    g.registry = tcod.ecs.Registry()
    g.simulation = Simulation()
    g.event_bus = get_event_bus()
    g.message_log = MessageLog()


@pytest.mark.parametrize("hp, damage, expected_hp_left", [
    (5,3,2),
    (4,7,0)
])
def test_basic_damage(hp: int, damage: int, expected_hp_left: int):
    source = g.registry.new_entity(components={Name: 'source'})
    target = g.registry.new_entity(components={HP: hp, Name: 'target'})
    g.event_bus.emit(Damage(source, target, damage))
    g.event_bus.process()
    try:
        assert target.components[HP] == expected_hp_left
    except KeyError:
        assert 0 == expected_hp_left  # Entity died