from .macro_finder import MacroFinder
from ..types import Node, NodePath
from ..utils import entries


def find_sub_nodes(
        node: Node,
        node_name: str,
        macro_finder: MacroFinder,
        path: NodePath | None = None) -> list[NodePath]:
    if path is None:
        path = NodePath()
    found_dirs = []
    found_dir = macro_finder(node, path, node_name)
    if found_dir is not None:
        found_dirs.append(path + [found_dir])
    return (
        found_dirs + [
            found_dir_
            for sub_node_name, sub_node in entries(node)
            if isinstance(sub_node, Node)
            for found_dir_ in find_sub_nodes(
                sub_node, node_name, macro_finder, path + [sub_node_name])
        ]
    )
