from typing import Any, Callable

from ..types import Key, NodeItems, NodePath


class MacroFinder:

    def __init__(self, cls: type, values_getter: Callable[[Any], NodeItems]):
        self._cls = cls
        self._values_getter = values_getter

    def __call__(self, obj: Any, path: NodePath, name: str) -> Key | None:
        if not isinstance(obj, self._cls):
            return None
        for key, value in self._values_getter(obj):
            if value == name:
                return key
        return None
