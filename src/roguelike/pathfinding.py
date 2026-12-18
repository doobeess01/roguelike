"""Tools for handing movement."""

from __future__ import annotations

import tcod.path

from . import g
from .components import Position, Tiles
from .tags import BlocksMovement
from .tiles import TILE_DATA


def find_path_to(start: Position, dest: Position) -> list[Position]:
    """Compute and return a path to from actor to dest.

    If there is no valid path then returns an empty list.
    """
    map_ = start.map_
    assert dest.map_ is map_

    # Copy the walkable array.
    cost = TILE_DATA["walkable"][map_.components[Tiles]]

    for other in g.registry.Q.all_of(tags=[BlocksMovement, map_]):
        other_pos = other.components[Position]
        # Check that an entity blocks movement and the cost isn't zero (blocking.)
        if cost[other_pos.ij]:
            # Add to the cost of a blocked position.
            # A lower number means more enemies will crowd behind each other in
            # hallways.  A higher number means enemies will take longer paths in
            # order to surround the player.
            cost[other_pos.ij] += 10

    # Create a graph from the cost array and pass that graph to a new pathfinder.
    graph = tcod.path.SimpleGraph(cost=cost, cardinal=2, diagonal=3)
    pathfinder = tcod.path.Pathfinder(graph)

    pathfinder.add_root(start.ij)

    # Compute the path to the destination and remove the starting point.
    path: list[list[int]] = pathfinder.path_to(dest.ij)[1:].tolist()

    # Convert from List[List[int]] to List[Tuple[int, int]].
    return [Position(ij_index[1], ij_index[0], map_) for ij_index in path]