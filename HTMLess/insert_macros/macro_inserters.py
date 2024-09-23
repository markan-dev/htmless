from typing import Any

from ..merge_dicts.merge_dicts import merge_dicts
from ..types import NodePath
from ..utils import (
    first_key,
    get_one_key_dict_indexes,
    is_one_key_dict,
    open_node_dir,
)


def insert_any_macro(root: dict, path: NodePath, macro: Any) -> None:
    open_node_dir(root, path)[path[-1]] = macro


def merge_dict_macro(root: dict, path: NodePath, macro: dict) -> None:
    dct = open_node_dir(root, path)
    key = tuple(dct.keys())[path[-1]]
    if isinstance(dct[key], dict):
        dct.update(dct[key])
    del dct[key]
    copy = dct.copy()
    dct.clear()
    dct.update(merge_dicts(copy, macro))


def merge_list_macro(root: dict, path: NodePath, macro: list) -> None:
    lst = open_node_dir(root, path)
    one_key_dicts_indexes = get_one_key_dict_indexes(lst)
    new_elements = []
    for elem in reversed(macro):
        if is_one_key_dict(elem) and first_key(elem) in one_key_dicts_indexes:
            index = one_key_dicts_indexes[first_key(elem)]
            lst[index] = merge_dicts(lst[index], elem)
        else:
            new_elements.append(elem)
    del lst[path[-1]]
    for elem in new_elements:
        lst.insert(path[-1], elem)
