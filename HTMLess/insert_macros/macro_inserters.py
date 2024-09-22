from .types import Node, NodePath
from ..utils import open_node_dir


def insert_value_macro(
        root_node: dict, path: NodePath, macro_node: Node) -> None:
    open_node_dir(root_node, path)[path[-1]] = macro_node


def merge_dict_macro(
        root_node: dict, path: NodePath, macro_node: dict) -> None:
    dct = open_node_dir(root_node, path)
    key = list(dct.keys())[path[-1]]
    if isinstance(dct[key], dict):
        dct.update(dct[key])
    del dct[key]
    # copy = dct.copy()
    # dct.clear()
    # dct.update(_merge_dicts(copy, macro_node))


def merge_list_macro(
        root_node: dict, path: NodePath, macro_node: Node) -> None:
    lst = open_node_dir(root_node, path)
    del lst[path[-1]]
    for elem in reversed(macro_node):
        lst.insert(0, elem)
