from functools import partial
from typing import Union

from .find_sub_nodes import find_sub_nodes
from .macro_finder import MacroFinder
from .macro_inserters import (
    insert_value_macro,
    merge_dict_macro,
    merge_list_macro
)
from .types import MacroInserter, Node
from ..utils import serialize_node_values

_is_in_keys = MacroFinder(dict, lambda dct: enumerate(dct.keys()))
_is_in_list = MacroFinder(list, lambda lst: enumerate(lst))
_is_in_values = MacroFinder(dict, lambda dct: dct.items())


def get_macros_of_type(macros_node: dict, cls: Union) -> Node:
    return {
        name: macro_node for name, macro_node in macros_node.items()
        if isinstance(macro_node, cls)
    }


def _insert_macros(
        root_node: dict,
        macros_node: Node,
        macro_finder: MacroFinder,
        value_inserter: MacroInserter) -> None:
    for macro_name, macro_node in macros_node.items():
        for path in find_sub_nodes(root_node, macro_name, macro_finder):
            value_inserter(root_node, path, macro_node)


def insert_macros(root_node: dict, macros_node: dict) -> None:
    serialize_node_values(root_node)
    serialize_node_values(macros_node)
    dict_macros = get_macros_of_type(macros_node, dict)
    list_macros = get_macros_of_type(macros_node, list)
    value_macros = get_macros_of_type(macros_node, str)
    bound_insert_macros = partial(_insert_macros, root_node)
    bound_insert_macros(dict_macros, _is_in_values, insert_value_macro)
    bound_insert_macros(list_macros, _is_in_values, insert_value_macro)
    bound_insert_macros(value_macros, _is_in_values, insert_value_macro)
    bound_insert_macros(dict_macros, _is_in_keys, merge_dict_macro)
    bound_insert_macros(list_macros, _is_in_list, merge_list_macro)
    bound_insert_macros(value_macros, _is_in_list, insert_value_macro)
