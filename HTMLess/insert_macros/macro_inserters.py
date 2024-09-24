from .merge_dicts import merge_dicts
from ..types import NodePath
from ..utils import (
    first_key,
    get_one_key_dict_indexes,
    is_one_key_dict,
    open_node_dir,
)


def merge_dict_macro(root: dict, path: NodePath, macro: dict) -> None:
    dct = open_node_dir(root, path)
    key = tuple(dct.keys())[path[-1]]
    del dct[key]
    copy = dct.copy()
    dct.clear()
    dct.update(merge_dicts(copy, macro.copy()))


def merge_list_macro(root: dict, path: NodePath, macro: list) -> None:
    lst = open_node_dir(root, path)
    copy = lst.copy()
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


def insert_any_macro(root: dict, path: NodePath, macro: str) -> None:
    open_node_dir(root, path)[path[-1]] = macro
