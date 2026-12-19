from typing import Final

def rgb(hex_str: str) -> tuple[int, int, int]:
    hex_str = hex_str.lstrip('#')
    if len(hex_str) == 3:
        hex_str = ''.join(c * 2 for c in hex_str)
    return tuple(int(hex_str[i:i+2], 16) for i in (0, 2, 4)) # type: ignore


WHITE: Final = rgb("#ffffff")
GRAY: Final = rgb("#4F4F4F")
DARK_GRAY: Final = rgb("#272727")
BLACK: Final = rgb("#000000")

RED: Final = rgb("#ff0000")