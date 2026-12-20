from typing import TYPE_CHECKING

if TYPE_CHECKING:
    from tcod.ecs import Entity


class Impossible:
    '''Base class for action *attempt* failures (for example, a missed melee attack would NOT return Impossible, while a melee attack to a nonexistent target would)'''
    def report(self):
        ...


class Action:
    def check(self, actor: Entity) -> Impossible | None:
        ...

    def _execute(self, actor: Entity) -> int:
        '''Execute the action, returning the action cost.'''
        ...

    def __call__(self, actor: Entity) -> Impossible | int:
        '''Attempt to execute an action; if it fails, return an Impossible instance; if it succeeds, return the action cost (int).'''
        if (failure := self.check(actor)) is not None:
            return failure

        return self._execute(actor)
