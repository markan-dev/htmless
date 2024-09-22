from typing import Any

from HTMLess.config import ATTRS_KEY, CLASS_KEY, CONTENT_KEY, TAG_KEY
from HTMLess.insert_macros.types import Node, NodeItems, NodePath


def open_node_dir(node: Node, path: NodePath) -> Node:
    for key in path[:-1]:
        node = node[key]
    return node


def entries(node: Node) -> NodeItems:
    return node.items() if isinstance(node, dict) else enumerate(node)


def _serialize(obj: Any) -> str:
    if obj is None:
        return ''
    if isinstance(obj, bool):
        return str(obj).lower()
    return str(obj)


def serialize_node_values(node: Node) -> None:
    for key, value in entries(node):
        if isinstance(value, Node):
            serialize_node_values(value)
        else:
            node[key] = _serialize(value)



def has_special_key(dct: dict) -> bool:
    return any(
        key in [TAG_KEY, CLASS_KEY, ATTRS_KEY, CONTENT_KEY]
        for key in dct
    )


def is_one_key_dict(obj: Any) -> bool:
    return isinstance(obj, dict) and len(obj) == 1


def is_named_child(obj: Any) -> bool:
    return is_one_key_dict(obj) and not has_special_key(obj)


def get_first_key(dct: dict) -> str:
    return tuple(dct.keys())[0]


def get_first_value(dct: dict) -> str:
    return tuple(dct.values())[0]


def get_first_item(dct: dict) -> tuple[Any, Any]:
    return tuple(dct.items())[0]


def get_named_child_indexes(lst: list) -> dict[str, int]:
    named_childs_names = {}
    for key, elem in enumerate(lst):
        if is_named_child(elem):
            named_childs_names[get_first_key(elem)] = key
    return named_childs_names
