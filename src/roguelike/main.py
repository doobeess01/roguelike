import tcod

from . import g
from .state_manager import StateManager
from .keybindings_init import initialize_keybindings
from .handle_tcod_event import handle_tcod_event
from .sandbox_world_init import initialize_world
from .ui_constants import CONSOLE_WIDTH, CONSOLE_HEIGHT
from .state_ids import StateID


def draw():
    g.console.clear()
    g.state_manager.state.draw()
    g.context.present(g.console, keep_aspect=True)


def main() -> None:
    tileset = tcod.tileset.load_tilesheet("src/roguelike/assets/Alloy_curses_12x12.png", 16, 16, tcod.tileset.CHARMAP_CP437)

    g.console = tcod.console.Console(CONSOLE_WIDTH, CONSOLE_HEIGHT)

    g.state_manager = StateManager(StateID.MAIN_MENU)
    initialize_keybindings() # Sets g.keybindings_handler

    initialize_world() # Sets g.registry, g.simulation, and g.message_log


    with tcod.context.new(console=g.console, tileset=tileset, title="Roguelike", vsync=True) as g.context:
        while True:
            
            for event in tcod.event.wait():
                handle_tcod_event(event)

            g.state_manager.state.update()
            draw()


if __name__ == "__main__":
    main()