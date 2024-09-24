from typing import Any

from ..config import CLASS_SEP, DEFAULT_TAG, TAG_KEY
from ..types import Attrs, Children, Class, Tag
from ..utils import (
    first_item,
    first_value,
    get_dict_of_values_type,
    has_special_key,
    is_one_key_dict,
    list_to_dict,
)


def get_tag(obj: Any) -> Tag:
    return obj if isinstance(obj, str) and obj else DEFAULT_TAG


def get_text(obj: Any) -> str:
    match obj:
        case str():
            return obj
        case list():
            return _get_list_text(obj)
    return ''


def get_class(obj: Any) -> Class:
    match obj:
        case str():
            return _get_str_class(obj)
        case list():
            return _get_list_class(obj)
    return set()


def get_attrs(obj: Any) -> Attrs:
    match obj:
        case str():
            return {obj: ''}
        case list():
            return _get_list_attrs(obj)
        case dict():
            return get_dict_of_values_type(obj, str)
    return {}


def get_children(obj: Any) -> Children:
    if isinstance(obj, list):
        return [
            _get_child_or_none(elem) for elem in obj
            if elem is not None
        ]
    return []


def _get_list_text(lst: list) -> str:
    return '\n'.join(
        line for line in lst
        if isinstance(line, str) and line
    )


def _get_list_class(lst: list) -> Class:
    return {
        cls for classes in lst
        if isinstance(classes, str)
        for cls in classes.split(CLASS_SEP)
        if cls
    }


def _get_str_class(s: str) -> Class:
    return {
        cls for cls in s.split(CLASS_SEP)
        if cls
    }


def _get_attr_or_none(obj: Any) -> tuple[str, str] | None:
    match obj:
        case str():
            if obj:
                return obj, ''
        case dict():
            if is_one_key_dict(obj):
                return first_item(obj)
    return None


def _get_list_attrs(lst: list) -> Attrs:
    return dict(filter(
        lambda elem: elem is not None,
        (_get_attr_or_none(elem) for elem in lst)
   ))


def _get_child_or_none(obj: Any) -> dict | None:
    if is_one_key_dict(obj) and not has_special_key(obj):
        obj = first_value(obj)
    match obj:
        case str():
            return {TAG_KEY: obj}
        case list():
            return list_to_dict(obj)
        case dict():
            return obj
    return None
