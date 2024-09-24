from .create_document import create_document
from ..insert_macros.insert_macros import insert_macros
from ..insert_macros.remove_macro_properties import remove_macro_properties
from ..types import Node
from ..utils import list_to_dict, serialize_node_values


def create_html(root: Node, macros: Node | None) -> str:
    if macros is None:
        macros = {}
    if isinstance(root, list):
        root = list_to_dict(root)
    if isinstance(macros, list):
        macros = list_to_dict(macros)
    serialize_node_values(root)
    serialize_node_values(macros)
    insert_macros(root, macros)
    remove_macro_properties(root)
    return create_document(root)
