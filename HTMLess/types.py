from typing import Any, Iterable, TypeAlias


Key: TypeAlias = str | int
NodePath: TypeAlias = list[Key]
Node: TypeAlias = list | dict
NodeItems: TypeAlias = Iterable[tuple[Key, Any]]
