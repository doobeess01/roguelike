from tcod.ecs import Entity

from ..action import Action


class ItemAction(Action):
    def __init__(self, item: Entity) -> None:
        self.item = item