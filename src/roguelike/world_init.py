import tcod.ecs

from . import g
from . import callbacks
from .components import Position, Graphic, Name, HP, Attack
from .tags import IsPlayer, IsActor, BlocksMovement
from .simulation import Simulation
from .message_log import MessageLog
from .procgen import generate_level
from .fov import update_fov


def initialize_world():
    g.registry = tcod.ecs.Registry()
    callbacks.register_all()

    map_ = generate_level(1)

    player = g.registry.new_entity(
        components={
            Name: 'player',
            Position: Position(1,8, map_),
            Graphic: Graphic(ord('@')),
            HP: 10,
            Attack: 2,
        }, 
        tags={IsPlayer, IsActor, BlocksMovement}
    )

    g.simulation = Simulation()
    g.message_log = MessageLog()

    g.simulation.add_actor(player)

    update_fov(player.components[Position])