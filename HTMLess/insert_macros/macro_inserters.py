from typing import Any

from .types import Key, Node, NodePath
from .utils import (
    get_named_child_indexes,
    get_named_child_name,
    has_special_key,
    is_named_child,
    open_node_dir,
)
from ..config import CLASS_ATTRS_KEY, CLASS_KEY, CLASS_SEP, CONTENT_KEY


def insert_value_macro(
        root_node: dict, path: NodePath, macro_node: Node) -> None:
    open_node_dir(root_node, path)[path[-1]] = macro_node


def merge_dict_macro(
        root_node: dict, path: NodePath, macro_node: dict) -> None:
    dct = open_node_dir(root_node, path)
    del dct[list(dct.keys())[path[-1]]]
    copy = dct.copy()
    dct.clear()
    dct.update(_merge_dicts(copy, macro_node))


def merge_list_macro(
        root_node: dict, path: NodePath, macro_node: Node) -> None:
    lst = open_node_dir(root_node, path)
    del lst[path[-1]]
    lst.insert(0, macro_node)


def _merge_str_with_class(root_value: str, class_: str) -> str:
    return class_ + CLASS_SEP + root_value


def _merge_strings(root_dict: dict, key: Key, value: Any) -> str:
    if key in [CLASS_KEY, CLASS_ATTRS_KEY]:
        return _merge_str_with_class(root_dict[key], value)
    return value


def _merge_str(root_dict: dict, key: Key, value: Any) -> Any:
    root_value = root_dict[key]
    if isinstance(value, str):
        return _merge_strings(root_dict, key, value)
    if isinstance(value, list):
        return value + [root_value]
    if isinstance(value, dict):
        return _merge_dicts({root_value: ''} if root_value != '' else {}, value)


def _merge_list_with_named_child_dict(lst: list, dct: dict) -> Any:
    child_indexes = get_named_child_indexes(lst)
    for child_name, elem in dct.items():
        if child_name in child_indexes:
            chlid_index = child_indexes[child_name]
            lst[chlid_index] = _merge_dict_with_any(
                lst[chlid_index], child_name, dct[child_name])
        else:
            lst.append(elem)
    return lst


def _merge_list_with_dict(lst: list, dct: dict) -> Any:
    if not has_special_key(dct):
        return _merge_list_with_named_child_dict(lst, dct)
    else:
        return lst + [dct]


def _merge_lists(dct: dict, key: Key, other: list) -> list:
    lst = dct[key]
    child_indexes = get_named_child_indexes(lst)
    if key == CONTENT_KEY:
        for index, elem in enumerate(other):
            if is_named_child(elem):
                child_name = get_named_child_name(elem)
                if child_name in child_indexes:
                    child_index = child_indexes[child_name]
                    lst[child_index] = _merge_dict_with_any(
                        lst[child_index], child_name, other[index][child_name])
                    continue
            lst.append(elem)
    else:
        lst.extend(other)
    return lst


def _merge_list(dct: dict, key: Key, value: list) -> Any:
    lst = dct[key]
    if isinstance(value, str):
        return [value] + lst
    if isinstance(value, list):
        return _merge_lists(dct, key, value)
    if isinstance(value, dict):
        return _merge_list_with_dict(lst, value)


def _merge_dicts(dct: dict, other: dict) -> Any:
    for key, value in dct.items():
        if key != '':
            if key not in dct or key == '':
                other[key] = value
            else:
                other[key] = _merge_dict_with_any(other, key, value)
    return other


def _merge_dict(dct: dict, value: Any) -> Any:
    if isinstance(value, str):
        return _merge_dicts({value: ''}, dct)
    if isinstance(value, list):
        return value + [dct]
    if isinstance(value, dict):
        return _merge_dicts(value, dct)


def _merge_dict_with_any(dct: dict, key: Key, value: Any) -> Any:
    root_value = dct[key]
    if isinstance(root_value, str):
        return _merge_str(dct, key, value)
    if isinstance(root_value, list):
        return _merge_list(dct, key, value)
    if isinstance(root_value, dict):
        return _merge_dict(root_value, value)
