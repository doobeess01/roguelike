from .state import State
from .state_registry import states_registry
from .state_ids import StateID


class StateManager:
    def __init__(self, initial_state_id: StateID):
        self.stack: list[State] = [states_registry[initial_state_id]()]

    @property
    def state(self):
        return self.stack[-1]

    def switch(self, state_id: StateID):
        self.stack = [states_registry[state_id]()]

    def push(self, state_id: StateID):
        self.stack.append(states_registry[state_id]())

    def pop(self):
        self.stack.pop()
        if len(self.stack) == 0:
            raise RuntimeError('state stack is empty')