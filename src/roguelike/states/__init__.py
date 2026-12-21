import importlib
import pkgutil


def load_states():
    module_infos = pkgutil.iter_modules(__path__)
    for module_info in module_infos:
        if not module_info.ispkg:
            importlib.import_module(f'.{module_info.name}', package=__name__)


__all__ = ['load_states']