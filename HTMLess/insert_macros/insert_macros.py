from copy import deepcopy
from functools import partial
from typing import Any, Callable

from .find_sub_nodes import find_sub_nodes
from .macro_finder import MacroFinder
from .merge_dicts import merge_dicts
from ..config import MACRO_PARAM_PREFIX
from ..types import NodePath
from ..utils import (
    first_key,
    filter_dict_by_value_type,
    get_one_key_dict_indexes,
    is_one_key_dict,
    open_node_dir,
)

_is_in_keys = MacroFinder(dict, lambda dct: enumerate(dct.keys()))
_is_in_list = MacroFinder(list, lambda lst: enumerate(lst))
_is_in_values = MacroFinder(dict, lambda dct: dct.items())


def _insert_macro(
        node: dict,
        macros: dict,
        macro_finder: MacroFinder,
        value_inserter: Callable[[dict, NodePath, Any], None]) -> bool:
    merged = False
    for macro_name, macro_node in macros.items():
        for path in find_sub_nodes(node, macro_name, macro_finder):
            value_inserter(node, path, macro_node)
            merged = True
    return merged


def insert_macros(node: dict, macros: dict) -> None:
    dict_macros = filter_dict_by_value_type(macros, dict)
    list_macros = filter_dict_by_value_type(macros, list)
    str_macros = filter_dict_by_value_type(macros, str)
    inserter = partial(_insert_macro, node)
    insert_separated_macros(inserter, dict_macros, list_macros, str_macros)


def insert_separated_macros(
        macro_inserter: Callable[[dict, MacroFinder, Callable], bool],
        dict_macros: dict,
        list_macros: dict,
        str_macros: dict) -> None:
    while any((
        macro_inserter(*args) for args in (
            (dict_macros, _is_in_keys, merge_dict_macro),
            (dict_macros, _is_in_list, insert_any_macro),
            (dict_macros, _is_in_values, insert_any_macro),
            (list_macros, _is_in_list, merge_list_macro),
            (list_macros, _is_in_values, insert_any_macro),
            (str_macros, _is_in_list, insert_any_macro),
            (str_macros, _is_in_values, insert_any_macro),
        )
    )): pass


def merge_dict_macro(node: dict, path: NodePath, macro: dict) -> None:
    macro = deepcopy(macro)
    dct = open_node_dir(node, path)
    key = tuple(dct.keys())[path[-1]]
    macro_params = dct[key]
    if isinstance(macro_params, dict):
        insert_macros(macro, {
            MACRO_PARAM_PREFIX + k: v for k, v in macro_params.items()
        })
    del dct[key]
    copy = deepcopy(dct)
    dct.clear()
    dct.update(merge_dicts(copy, macro))


def merge_list_macro(node: dict, path: NodePath, macro: list) -> None:
    lst = open_node_dir(node, path)
    copy = deepcopy(lst)
    del copy[path[-1]]
    one_key_dicts_indexes = get_one_key_dict_indexes(copy)
    new_elements = []
    for elem in reversed(macro):
        if is_one_key_dict(elem) and first_key(elem) in one_key_dicts_indexes:
            index = one_key_dicts_indexes[first_key(elem)]
            copy[index] = merge_dicts(copy[index], elem)
        else:
            new_elements.append(elem)
    for elem in new_elements:
        copy.insert(path[-1], elem)
    lst.clear()
    lst.extend(copy)


def insert_any_macro(node: dict, path: NodePath, macro: str) -> None:
    open_node_dir(node, path)[path[-1]] = macro
