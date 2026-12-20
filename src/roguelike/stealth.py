from tcod.ecs import Entity
import random

from . import g
from .components import Position, Attitude, AIState, Pursuing
from .tags import IsActor
from .entity_tools import get_name
from .fov import check_line_of_sight


def notice_player(actor: Entity):
    if actor.components[Attitude] == Attitude.HOSTILE:
        actor.components[AIState] = Pursuing(g.player())
        g.message_log.log(f'{get_name(actor)} notices {get_name(g.player())}!')


def check_noticed_player(actor: Entity):
    if isinstance(actor.components[AIState], Pursuing):
        return False
    if not check_line_of_sight(actor.components[Position], g.player().components[Position]):
        return False
    probability: float = 1
    return random.random() <= probability


def handle_npc_noticing(actor: Entity):
    if check_noticed_player(actor):
        notice_player(actor)


def handle_npcs_noticing():
    player_position = g.player().components[Position]
    map_ = player_position.map_
    for actor in g.registry.Q.all_of(tags=[IsActor, map_], components=[Attitude]):
        handle_npc_noticing(actor)


def update_pursuing_npcs(last_player_position: Position):
    for actor in g.registry.Q.all_of(components=[AIState]):
        update_pursuing_npc(actor, last_player_position)

def update_pursuing_npc(actor: Entity, last_player_position: Position):
    player_position = g.player().components[Position]
    actor_position = actor.components[Position]
    ai_state = actor.components[AIState]

    if not isinstance(ai_state, Pursuing):
        return

    if check_line_of_sight(actor_position, player_position):
        ai_state.last_seen = player_position
    elif check_line_of_sight(actor.components[Position], last_player_position):
        ai_state.last_seen = player_position
