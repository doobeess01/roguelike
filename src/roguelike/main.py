import tcod

from . import g
from .state_manager import StateManager
from . import states
from .handle_tcod_event import handle_tcod_event
from .event_bus_init import get_event_bus
from .world_init import initialize_world
from .ui_constants import CONSOLE_WIDTH, CONSOLE_HEIGHT


def draw():
    g.console.clear()
    g.state_manager.state.draw()
    g.context.present(g.console, keep_aspect=True)


def main() -> None:
    g.console = tcod.console.Console(CONSOLE_WIDTH, CONSOLE_HEIGHT)

    tileset = tcod.tileset.load_tilesheet("src/roguelike/assets/Alloy_curses_12x12.png", 16, 16, tcod.tileset.CHARMAP_CP437)

    g.state_manager = StateManager(states.MainMenu())

    g.event_bus = get_event_bus() # Sets g.event_bus
    initialize_world() # Sets g.registry


    with tcod.context.new(console=g.console, tileset=tileset, title="Roguelike", vsync=True) as g.context:
        while True:
            
            for event in tcod.event.wait():
                handle_tcod_event(event)

            g.state_manager.state.update()
            draw()


if __name__ == "__main__":
    main()