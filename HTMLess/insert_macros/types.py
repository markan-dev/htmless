from typing import Any, Callable, Iterable, TypeAlias


Key: TypeAlias = str | int
NodePath: TypeAlias = list[Key]
Node: TypeAlias = list | dict
NodeItems: TypeAlias = Iterable[tuple[Key, Any]]

MacroInserter: TypeAlias = Callable[[dict, NodePath, Node], None]
ValuesGetter: TypeAlias = Callable[[Any], NodeItems]
