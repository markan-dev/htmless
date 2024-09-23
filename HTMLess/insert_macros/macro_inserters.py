from ..merge_nodes.merge_nodes import merge_nodes
from ..types import Node, NodePath
from ..utils import open_node_dir


def insert_value_macro(node: Node, path: NodePath, macro: Node) -> None:
    open_node_dir(node, path)[path[-1]] = macro


def merge_dict_macro(node: Node, path: NodePath, macro: dict) -> None:
    dct = open_node_dir(node, path)
    key = tuple(dct.keys())[path[-1]]
    if isinstance(dct[key], dict):
        dct.update(dct[key])
    del dct[key]
    copy = dct.copy()
    dct.clear()
    dct.update(merge_nodes(copy, macro))


def merge_list_macro(node: Node, path: NodePath, macro: list) -> None:
    lst = open_node_dir(node, path)
    del lst[path[-1]]
    for elem in reversed(macro):
        lst.insert(path[-1], elem)
