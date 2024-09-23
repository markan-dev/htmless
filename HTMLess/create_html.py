from pathlib import Path

import yaml

from .create_document.create_document import create_document
from .insert_macros.insert_macros import insert_macros
from .types import Node
from .utils import list_to_dict, serialize_node_values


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

    with Path('prepared_input.yaml').open('w') as file: # TODO: delete this
        yaml.safe_dump(root, file, sort_keys=False, encoding='unicode') # TODO: delete this

    return create_document(root)
