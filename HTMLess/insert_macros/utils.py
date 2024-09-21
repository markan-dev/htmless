from .types import Node, NodeItems, NodePath


def open_node_dir(node: Node, path: NodePath) -> Node:
    for key in path[:-1]:
        node = node[key]
    return node


def entries(obj: Node) -> NodeItems:
    return obj.items() if isinstance(obj, dict) else enumerate(obj)
