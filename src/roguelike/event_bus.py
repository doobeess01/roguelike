from collections import defaultdict, deque
from collections.abc import Callable
from typing import Any
from dataclasses import dataclass
from enum import IntEnum, auto
from graphlib import TopologicalSorter

from . import g
from .tags import PendingDeletion
from .event import Event


class Phase(IntEnum):
    '''Phases for deciding event listener call order.
    
    MODIFY listeners modify the event before it executes.

    EXECUTE listeners execute the event.

    OBSERVE listeners update sources of information (e.g. logging a message) without publishing any events that change game state.
    
    REACT listeners react to the event, potentially publishing events that change game state (for example, publishing a Death event if an entity that recieved damage is out of HP).'''
    MODIFY = auto()
    EXECUTE = auto()
    OBSERVE = auto()
    REACT = auto()


Callback = Callable[[Any], None]

@dataclass(frozen=True)
class Listener:
    fn: Callback
    phase: Phase
    before: Callback | None = None
    after: Callback | None = None


MAX_CHAIN_LENGTH = 270

class EventLoopError(RuntimeError):
    """Raised when an event chain exceeds the maximum allowed steps."""


class EventBus:
    def __init__(self) -> None:
        self._listeners: dict[type, list[Listener]] = defaultdict(list)
        self._cache: dict[type, list[Callback]] = {}
        self._queue: deque[Event] = deque()
        self._is_processing = False

    def publish(self, event: Event) -> None:
        self._queue.append(event)
        if self._is_processing:
            return

        self._is_processing = True
        steps = 0
        recent: deque[object] = deque(maxlen=6)  # Keep the last few events for debugging

        try:
            while self._queue:
                steps += 1
                current = self._queue.popleft()
                recent.append(current)

                if steps > MAX_CHAIN_LENGTH:
                    trail = " -> ".join(repr(e) for e in recent)
                    raise EventLoopError(
                        f"Event loop exceeded {MAX_CHAIN_LENGTH} steps. "
                        f"Recent chain: {trail}"
                    )

                for fn in self._get_ordered_handlers(type(current)):
                    fn(current)
        finally:
            self._queue.clear()  # Prevent stale events from lingering if an error occurs
            self._is_processing = False
            self._on_idle()

    def _on_idle(self):
        for entity in g.registry.Q.all_of(tags=[PendingDeletion]):
            g.simulation.remove_actor(entity)
            entity.clear()

    def subscribe(
        self,
        event_type: type,
        fn: Callback,
        phase: Phase = Phase.EXECUTE,
        before: Callback | None = None,
        after: Callback | None = None,
    ) -> None:
        self._listeners[event_type].append(Listener(fn, phase, before, after))
        self._cache.clear()  # Invalidate cache when subscriptions change

    def _get_ordered_handlers(self, event_type: type[Event]) -> list[Callback]:
        if event_type in self._cache:
            return self._cache[event_type]

        # Gather listeners
        applicable: list[Listener] = []
        for cls in event_type.__mro__:
            applicable.extend(self._listeners.get(cls, []))

        # Sort listeners by Phase and before/after rules
        ordered: list[Callback] = []
        for phase in Phase:
            group = [l for l in applicable if l.phase == phase]
            sorter: TopologicalSorter[Callback] = TopologicalSorter()
            for l in group:
                sorter.add(l.fn)
                if l.after:
                    sorter.add(l.fn, l.after)
                if l.before:
                    sorter.add(l.before, l.fn)
            ordered.extend(sorter.static_order())

        self._cache[event_type] = ordered
        return ordered