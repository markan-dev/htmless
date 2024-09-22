from typing import Any

from .types import Node, NodeItems, NodePath
from ..config import ATTRS_KEY, CLASS_KEY, CONTENT_KEY, TAG_KEY


def open_node_dir(node: Node, path: NodePath) -> Node:
    for key in path[:-1]:
        node = node[key]
    return node


def entries(node: Node) -> NodeItems:
    return node.items() if isinstance(node, dict) else enumerate(node)


def serialize_node_values(node: Node) -> None:
    for key, value in entries(node):
        if isinstance(value, Node):
            serialize_node_values(value)
        elif isinstance(value, bool):
            node[key] = str(value).lower()
        elif value is None:
            node[key] = ''
        else:
            node[key] = str(value)


def has_special_key(content: dict) -> bool:
    return any(
        key in [TAG_KEY, CLASS_KEY, ATTRS_KEY, CONTENT_KEY] for key in content)


def is_named_child(elem: Any) -> bool:
    return (
        isinstance(elem, dict)
        and not has_special_key(elem)
        and len(elem) == 1
    )


def get_named_child_name(elem: dict) -> str:
    return list(elem.keys())[0]


def get_named_child(elem: dict) -> str:
    return elem[get_named_child_name(elem)]


def get_named_child_indexes(lst: list) -> dict[str, int]:
    named_childs_names = {}
    for key, elem in enumerate(lst):
        if is_named_child(elem):
            named_childs_names[get_named_child_name(elem)] = key
    return named_childs_names
