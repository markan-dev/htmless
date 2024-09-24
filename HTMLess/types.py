from typing import Any, Iterable, TypeAlias


Key: TypeAlias = str | int
NodePath: TypeAlias = list[Key]
Node: TypeAlias = list | dict
NodeItems: TypeAlias = Iterable[tuple[Key, Any]]

Tag: TypeAlias = str
Class: TypeAlias = set[str]
Attrs: TypeAlias = dict[str, str]
Children: TypeAlias = list[dict]
