from typing import Any

from .types import Key, Node, NodePath
from .utils import open_node_dir


def insert_value_macro(
        root_node: dict, path: NodePath, macro_node: Node) -> None:
    open_node_dir(root_node, path)[path[-1]] = macro_node


def _merge_list(lst: list, value: Any) -> None:
    if isinstance(value, list):
        lst.extend(value)
    else:
        lst.append(value)


def _merge_dict(dct: dict, value: Any) -> None:
    if isinstance(value, dict):
        _merge_dicts(dct, value)
    elif isinstance(value, list):
        _merge_dicts(dct, {key: None for key in value if isinstance(key, str)})
    elif isinstance(value, str):
        _merge_dicts(dct, {value: None})


def _merge_value(root_dict: dict, key: Key, value: Any) -> None:
    root_value = root_dict[key]
    if isinstance(root_value, list):
        _merge_list(root_value, value)
    elif isinstance(root_value, dict):
        _merge_dict(root_value, value)


def _merge_dicts(root_dict: dict, macro_node: dict) -> None:
    for key, value in macro_node.items():
        if key not in root_dict:
            root_dict[key] = value
        else:
            _merge_value(root_dict, key, value)


def merge_dict_macro(
        root_node: dict, path: NodePath, macro_node: dict) -> None:
    dct = open_node_dir(root_node, path)
    del dct[list(dct.keys())[path[-1]]]
    _merge_dicts(dct, macro_node)


def merge_list_macro(
        root_node: dict, path: NodePath, macro_node: Node) -> None:
    lst = open_node_dir(root_node, path)
    del lst[path[-1]]
    lst.extend(macro_node)
