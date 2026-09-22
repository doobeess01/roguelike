from .popup import Popup
from ..text import Text


class InventoryView(Popup):
    def __init__(self):
        texts = [
            Text('This is a placeholer inventory view'),
            Text(''),
            Text('a - blue potion'),
            Text('b - red potion'),
            Text('c - Sword of Light')
        ]
        super().__init__(texts)