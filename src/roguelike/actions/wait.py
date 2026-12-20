from tcod.ecs import Entity

from ..action import Action


class Wait(Action):
    def _execute(self, actor: Entity):
        return 100