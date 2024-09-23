from typing import Any

from ..merge_nodes.merge_nodes import merge_nodes
from ..types import NodePath
from ..utils import open_node_dir


def insert_any_macro(root: dict, path: NodePath, macro: Any) -> None:
    open_node_dir(root, path)[path[-1]] = macro


def merge_dict_macro(root: dict, path: NodePath, macro: dict) -> None:
    dct = open_node_dir(root, path)
    key = tuple(dct.keys())[path[-1]]
    if isinstance(dct[key], dict):
        dct.update(dct[key])
    del dct[key]
    copy = dct.copy()
    dct.clear()
    dct.update(merge_nodes(copy, macro))


def merge_list_macro(root: dict, path: NodePath, macro: list) -> None:
    lst = open_node_dir(root, path)
    del lst[path[-1]]
    for elem in reversed(macro):
        lst.insert(path[-1], elem)
