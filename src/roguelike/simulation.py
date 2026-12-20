from tcod.ecs import Entity
from collections import deque

from .tags import IsPlayer
from .components import RecentPositions
from .ai import ai_choose_action
from .action import Action


def on_turn_start(actor: Entity):
    actor.components[RecentPositions] = []


class Schedule:
    def __init__(self):
        self._schedule: dict[int, deque[Entity]] = {}

    @property
    def front_timestamp(self):
        if not self._schedule:
            return 0
        return min(self._schedule)

    @property
    def front_row(self):
        return self._schedule.setdefault(self.front_timestamp, deque())

    @property
    def front(self):
        return self.front_row[0]

    def remove(self, actor: Entity):
        for timestamp, row in self._schedule.items():
            if actor in row:
                row.remove(actor)
                if len(row) == 0:
                    del self._schedule[timestamp]
                return
        raise ValueError('actor not in schedule')

    def add(self, actor: Entity, timestamp: int | None = None):
        row = self._schedule.setdefault(timestamp if timestamp is not None else self.front_timestamp + 100, deque())
        row.append(actor)

    def move_front(self, delay: int):
        actor = self.front
        timestamp = self.front_timestamp
        self.remove(actor)
        self.add(actor, timestamp + delay)


class Simulation:
    def __init__(self):
        self.schedule = Schedule()
        self.pending_action: Action | None = None

    def advance(self):
        while True:
            actor = self.schedule.front
            on_turn_start(actor)

            action: Action | None = None

            if self._needs_external_input(actor):
                if self.pending_action is not None:
                    action = self.pending_action
                    self.pending_action = None
                else:
                    break
            else:
                action = ai_choose_action(actor)

            result = action(actor)

            if self.schedule.front == actor and isinstance(result, int):
                self.schedule.move_front(result)

    def add_actor(self, actor: Entity):
        self.schedule.add(actor)

    def remove_actor(self, actor: Entity):
        self.schedule.remove(actor)

    def provide_action(self, action: Action):
        self.pending_action = action

    def _needs_external_input(self, actor: Entity):
        return IsPlayer in actor.tags
