from typing import Any

from . import g


class Styled:
    def __init__(
            self, 
            *args: str | Styled, 
            fg: tuple[int,int,int] = (255,255,255), 
            bg: tuple[int,int,int] = (0,0,0),
            ):
        self.content = list(args)
        self.fg = fg
        self.bg = bg

    def print(self, x: int, y: int):
        column: int = x
        for element in self.content:
            if isinstance(element, Styled):
                column += element.print(column, y)
            else:
                g.console.print(column, y, element, fg=self.fg, bg=self.bg)
                column += len(element)
        return column

    def __eq__(self, other: Any):
        if isinstance(other, Styled):
            if len(other.content) != len(self.content):
                return False
            for i, element in enumerate(self.content):
                if element != other.content[i]:
                    return False
            return True
        return False

    def __len__(self):
        return sum(len(element) for element in self.content)
