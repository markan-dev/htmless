from functools import partial
from typing import Any, Callable

from .find_sub_nodes import find_sub_nodes
from .macro_finder import MacroFinder
from .macro_inserters import (insert_any_macro, merge_dict_macro,
                              merge_list_macro)
from ..types import NodePath
from ..utils import get_dict_of_values_type

_is_in_keys = MacroFinder(dict, lambda dct: enumerate(dct.keys()))
_is_in_list = MacroFinder(list, lambda lst: enumerate(lst))
_is_in_values = MacroFinder(dict, lambda dct: dct.items())


def _insert_macro(
        root: dict,
        macros: dict,
        macro_finder: MacroFinder,
        value_inserter: Callable[[dict, NodePath, Any], None]) -> bool:
    merged = False
    for macro_name, macro_node in macros.items():
        for path in find_sub_nodes(root, macro_name, macro_finder):
            value_inserter(root, path, macro_node)
            merged = True
    return merged


def _insert_separated_macros(
        macro_inserter: Callable[[dict, MacroFinder, Callable], bool],
        dict_macros: dict,
        list_macros: dict,
        str_macros: dict) -> None:
    while any((
        macro_inserter(dict_macros, _is_in_keys, merge_dict_macro),
        macro_inserter(dict_macros, _is_in_list, insert_any_macro),
        macro_inserter(list_macros, _is_in_list, merge_list_macro),
        macro_inserter(str_macros, _is_in_list, insert_any_macro),
        macro_inserter(dict_macros, _is_in_values, insert_any_macro),
        macro_inserter(list_macros, _is_in_values, insert_any_macro),
        macro_inserter(str_macros, _is_in_values, insert_any_macro),
    )): pass



def insert_macros(root: dict, macros: dict) -> None:
    dict_macros = get_dict_of_values_type(macros, dict)
    list_macros = get_dict_of_values_type(macros, list)
    str_macros = get_dict_of_values_type(macros, str)
    inserter = partial(_insert_macro, root)
    _insert_separated_macros(inserter, dict_macros, list_macros, str_macros)
