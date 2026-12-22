from enum import Enum, auto


class StateID(Enum):
    MAIN_MENU = auto()
    GAME = auto()
    INVENTORY_VIEW = auto()
    DROP_MENU = auto()
    TAKE_MENU = auto()
    DEBUG_SPECTATOR = auto()
