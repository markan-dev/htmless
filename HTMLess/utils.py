from typing import Any

from .config import ATTRS_KEY, CHILDREN_KEY, CLASS_KEY, TAG_KEY
from .types import Node, NodeItems, NodePath, Attrs


def open_node_dir(node: Node, path: NodePath) -> Node:
    for key in path[:-1]:
        node = node[key]
    return node


def entries(node: Node) -> NodeItems:
    return node.items() if isinstance(node, dict) else enumerate(node)


def serialize(obj: Any) -> str:
    if obj is None:
        return ''
    if isinstance(obj, bool):
        return str(obj).lower()
    return str(obj)


def filter_dict_by_value_type(macros: dict, cls: type) -> Attrs:
    return {
        k: v for k, v in macros.items()
        if isinstance(v, cls)
    }


def list_to_dict(lst: list) -> dict:
    return dict(
        (elem, '') if isinstance(elem, str) else first_item(elem)
        for elem in lst
        if isinstance(elem, str) or is_one_key_dict(elem)
    )


def dict_to_list(dct: dict) -> list:
    return [{k: v} for k, v in dct.items()]


def get_one_key_dict_indexes(lst: list) -> dict[str, int]:
    dicts = {}
    for index, elem in enumerate(lst):
        if is_one_key_dict(elem):
            dicts[first_key(elem)] = index
    return dicts


def serialize_node_values(node: Node) -> None:
    for key, value in entries(node):
        if isinstance(value, Node):
            serialize_node_values(value)
        else:
            node[key] = serialize(value)


def has_special_key(dct: dict) -> bool:
    return any(
        key in (TAG_KEY, CLASS_KEY, ATTRS_KEY, CHILDREN_KEY)
        for key in dct
    )


def is_one_key_dict(obj: Any) -> bool:
    return isinstance(obj, dict) and len(obj) == 1


def first_key(dct: dict) -> str:
    return tuple(dct.keys())[0]


def first_value(dct: dict) -> str:
    return tuple(dct.values())[0]


def first_item(dct: dict) -> tuple[Any, Any]:
    return tuple(dct.items())[0]
