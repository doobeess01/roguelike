import json

from .keybindings_handler import KeybindingsHandler
from . import g


def initialize_keybindings():
    g.keybindings_handler = KeybindingsHandler()
    with open('keybindings.json', "r") as file:
        data = json.load(file)
        g.keybindings_handler.register(data)