from typing import Any

from .types import Key, Node, NodePath
from .utils import open_node_dir
from ..config import CLASS_ATTRS_KEY, CLASS_KEY, CLASS_SEP


def insert_value_macro(
        root_node: dict, path: NodePath, macro_node: Node) -> None:
    open_node_dir(root_node, path)[path[-1]] = macro_node


def _merge_str(root_dict: dict, key: Key, value: Any) -> None:
    if isinstance(value, str) and key in [CLASS_KEY, CLASS_ATTRS_KEY]:
        root_dict[key] = root_dict[key] + CLASS_SEP + value
    elif isinstance(value, list):
        root_dict[key] = [root_dict[key]] + value
    elif isinstance(value, dict):
        root_dict[key] = {root_dict[key]: ''}
        _merge_dicts(root_dict[key], value)


def _merge_list(lst: list, value: Any) -> None:
    if isinstance(value, list):
        lst.extend(value)
    else:
        lst.append(value)


def _merge_dict(root_dict: dict, key: Key, value: Any) -> None:
    if isinstance(value, str):
        _merge_dicts(root_dict[key], {value: ''})
    elif isinstance(value, list):
        root_dict[key] = [root_dict[key]] + value
    elif isinstance(value, dict):
        _merge_dicts(root_dict[key], value)


def _merge_any(root_dict: dict, key: Key, value: Any) -> None:
    root_value = root_dict[key]
    if isinstance(root_value, str):
        _merge_str(root_dict, key, value)
    elif isinstance(root_value, list):
        _merge_list(root_value, value)
    elif isinstance(root_value, dict):
        _merge_dict(root_dict, key, value)


def _merge_dicts(root_dict: dict, macro_node: dict) -> None:
    for key, value in macro_node.items():
        if key not in root_dict or root_dict[key] is None:
            root_dict[key] = value
        else:
            _merge_any(root_dict, key, value)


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
