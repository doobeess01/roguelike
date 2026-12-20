import numpy as np

import tcod.ecs

from . import g
from .components import Position, Graphic, Name, HP, Attack, MapShape, Tiles, Attitude, AIState, Wandering
from .tags import IsPlayer, IsActor, BlocksMovement, IsItem, CarriedBy
from .simulation import Simulation
from . import callbacks
from .message_log import MessageLog
from .tiles import TILE_ID
from .fov import update_fov


MAP_WIDTH: int = 10
MAP_HEIGHT: int = 10


def generate_map():
    shape = MapShape(height=MAP_HEIGHT, width=MAP_WIDTH)

    tiles = np.full(shape, TILE_ID['wall'], dtype=np.uint8)
    tiles[1:-1, 1:-1] = TILE_ID['floor']

    tiles[0:8, 5] = TILE_ID['wall']

    map_ = g.registry.new_entity(
        components={
            MapShape: shape,
            Tiles: tiles,
        }
    )

    return map_


def initialize_world():
    #g.debug_omniscient = True

    g.registry = tcod.ecs.Registry()
    callbacks.register_all()

    map_ = generate_map()

    # Add player
    player = g.registry.new_entity(
        components={
            Name: 'player',
            Position: Position(1,8, map_),
            Graphic: Graphic(ord('@'),(255,255,255)),
            HP: 10,
            Attack: 2,
        }, 
        tags={IsPlayer, IsActor, BlocksMovement}
    )

    # Add a hostile NPC
    kobold = g.registry.new_entity(
        components={
            Name: 'kobold',
            Position: Position(6,1, map_),
            Graphic: Graphic(ord('K'),(240,120,30)),
            HP: 6,
            Attack: 1,
            AIState: Wandering(),
            Attitude: Attitude.HOSTILE,
        }, 
        tags={IsActor, BlocksMovement}
    )

    '''
    # Add a neutral NPC
    ogre = g.registry.new_entity(
        components={
            Name: 'ogre',
            Position: Position(5,8, map_),
            Graphic: Graphic(ord('O'),(0,200,0)),
            HP: 12,
            Attack: 3,
            Attitude: Attitude.NEUTRAL,
        }, 
        tags={IsActor, BlocksMovement}
    )
    '''
    # Give the player some useless items

    cool_stick = g.registry.new_entity(
        components={
            Name: 'cool stick',
            Graphic: Graphic(ord('/'),(64,43,0)),
        },
        tags={IsItem},
    )
    cool_stick.relation_tag[CarriedBy] = player
    apple = g.registry.new_entity(
        components={
            Name: 'apple',
            Graphic: Graphic(ord('%'),(255,0,0)),
        },
        tags={IsItem},
    )
    apple.relation_tag[CarriedBy] = player

    update_fov(player.components[Position])

    g.simulation = Simulation()
    g.simulation.add_actor(player)
    g.simulation.add_actor(kobold)
    #g.simulation.add_actor(ogre)

    g.message_log = MessageLog()