from .state import State
from .state_registry import states_registry
from .state_id import StateID


def get_state(state_id: StateID):
    return states_registry[state_id]()


class StateManager:
    def __init__(self, initial_state_id: StateID):
        self.stack: list[State] = [states_registry[initial_state_id]()]

    @property
    def state(self):
        return self.stack[-1]

    def switch(self, state_id: StateID):
        self.stack = [states_registry[state_id]()]

    def push(self, state_id: StateID):
        state = get_state(state_id)
        self.stack.append(state)
        state.on_enter()

    def pop(self):
        state = self.stack.pop()
        if len(self.stack) == 0:
            raise RuntimeError('state stack is empty')
        state.on_exit()