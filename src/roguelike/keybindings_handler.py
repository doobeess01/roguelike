from collections import defaultdict
from collections.abc import Iterable
from tcod.event import KeySym


def name(sym: KeySym):
    return sym.label.lower()


class KeybindingsHandler:
    def __init__(self):
        self._keybindings: defaultdict[str, set[str]] = defaultdict(set)

    def register(self, keybindings: dict[str, Iterable[str]]):
        '''Register new keybindings. The dictionary keys are action name strings, and the dictionary values are sets of key name strings.'''
        for action, key_names in keybindings.items():
            for key_name in key_names:
                self._keybindings[key_name].add(action)

    def get_actions_from_keysym(self, key: KeySym):
        return self._keybindings[name(key)]