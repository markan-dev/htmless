from .types import Node, NodeItems, NodePath


def open_node_dir(node: Node, path: NodePath) -> Node:
    for key in path[:-1]:
        node = node[key]
    return node


def entries(obj: Node) -> NodeItems:
    return obj.items() if isinstance(obj, dict) else enumerate(obj)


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
