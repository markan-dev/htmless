from .create_document import create_document
from ..insert_macros.insert_macros import insert_macros
from ..insert_macros.remove_macro_properties import remove_macro_properties
from ..utils import serialize_node_values


def create_html(root: dict, macros: dict | None = None) -> str:
    macros = macros or {}
    serialize_node_values(root)
    serialize_node_values(macros)
    insert_macros(root, macros)
    remove_macro_properties(root)
    return create_document(root)
