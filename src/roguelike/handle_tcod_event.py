from tcod.event import Event, Quit, KeyDown

from . import g


def handle_tcod_event(event: Event):
    state = g.state_manager.state

    match event:
        case Quit():
            raise SystemExit
        case KeyDown(sym=sym):
            actions = g.keybindings_handler.get_actions_from_keysym(sym)
            print(actions)
            for action_str in actions:
                if action_str in state.actions:
                    state.execute_action(action_str)
        case _:
            pass