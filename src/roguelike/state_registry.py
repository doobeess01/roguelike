from .state import State
from .state_ids import StateID
from .states import load_states


states_registry: dict[StateID, type[State]] = {}


def register(id: StateID):
    def decorator(cls: type[State]):
        states_registry[id] = cls
    return decorator


_loaded = False

if not _loaded:
    load_states()