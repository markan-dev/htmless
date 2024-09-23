from typing import Any

from ..config import CLASS_ATTR_KEY, CLASS_KEY, CLASS_SEP
from ..utils import (
    dict_to_list,
    first_key,
    get_one_key_dict_indexes,
    is_one_key_dict,
)


def merge_dicts(dct: dict, other: dict) -> dict:
    for key, value in dct.items():
        if key not in other:
            other[key] = value
        else:
            other[key] = _merge_any(value, other[key], key)
    return other


def _merge_str_with_any(s: str, obj: Any, key: str) -> Any:
    match obj:
        case str():
            return _merge_strings(s, obj, key)
        case list():
            return _merge_lists([s], obj)
        case dict():
            return _merge_lists([s], dict_to_list(obj))


def _merge_list_with_any(lst: list, obj: Any) -> Any:
    match obj:
        case str():
            return _merge_lists(lst, [obj])
        case list():
            return _merge_lists(lst, obj)
        case dict():
            return _merge_lists(lst, dict_to_list(obj))


def _merge_dict_with_any(dct: dict, obj: Any) -> Any:
    match obj:
        case str():
            return _merge_lists(dict_to_list(dct), [obj])
        case list():
            return _merge_lists(dict_to_list(dct), obj)
        case dict():
            return merge_dicts(dct, obj)


def _merge_any(obj: Any, other: Any, key: str) -> Any:
    match obj:
        case str():
            return _merge_str_with_any(obj, other, key)
        case list():
            return _merge_list_with_any(obj, other)
        case dict():
            return _merge_list_with_any(obj, other)


def _merge_lists(lst: list, other: list) -> list:
    one_key_dicts_indexes = get_one_key_dict_indexes(other)
    new_elements = []
    for elem in lst:
        if is_one_key_dict(elem) and first_key(elem) in one_key_dicts_indexes:
            index = one_key_dicts_indexes[first_key(elem)]
            other[index] = merge_dicts(elem, other[index])
        else:
            new_elements.append(elem)
    return other + new_elements


def _merge_strings(s: str, other: str, key: str) -> str:
    if key in (CLASS_KEY, CLASS_ATTR_KEY):
        return other + CLASS_SEP + s
    return other
