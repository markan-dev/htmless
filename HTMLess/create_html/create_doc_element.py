from typing import Any
from xml.etree import ElementTree as Doc

from ..config import (
    ATTRS_KEY,
    CHILDREN_KEY,
    CLASS_ATTR_KEY,
    CLASS_KEY,
    CLASS_SEP,
    DEFAULT_TAG,
    TAG_KEY,
    TEXT_KEY
)
from ..utils import (
    first_item,
    first_value,
    get_dict_of_values_type,
    has_special_key,
    is_one_key_dict,
    list_to_dict,
)


def _get_tag(obj: Any) -> str:
    return obj if isinstance(obj, str) and obj else DEFAULT_TAG


def _get_list_text(lst: list) -> str:
    return '\n'.join(
        line for line in lst
        if isinstance(line, str) and line
    )


def _get_text(obj: Any) -> str:
    match obj:
        case str():
            return obj
        case list():
            return _get_list_text(obj)
    return ''


def _get_list_class(lst: list) -> set[str]:
    return {
        cls for classes in lst
        if isinstance(classes, str)
        for cls in classes.split(CLASS_SEP)
        if cls
    }


def _get_str_class(s: str) -> set[str]:
    return {
        cls for cls in s.split(CLASS_SEP)
        if cls
    }


def _get_class(obj: Any) -> set[str]:
    match obj:
        case str():
            return _get_str_class(obj)
        case list():
            return _get_list_class(obj)
    return set()


def _get_attr_or_none(obj: Any) -> tuple[str, str] | None:
    match obj:
        case str():
            if obj:
                return obj, ''
        case dict():
            if is_one_key_dict(obj):
                return first_item(obj)
    return None


def _get_list_attrs(lst: list) -> dict[str, str]:
    return dict(filter(
        lambda elem: elem is not None,
        (_get_attr_or_none(elem) for elem in lst)
   ))


def _get_attrs(obj: Any) -> dict[str, str]:
    match obj:
        case str():
            return {obj: ''}
        case list():
            return _get_list_attrs(obj)
        case dict():
            return get_dict_of_values_type(obj, str)
    return {}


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


def _get_children(obj: Any) -> list[dict]:
    if isinstance(obj, list):
        return [
            _get_child_or_none(elem) for elem in obj
            if elem is not None
        ]
    return []


def _merge_class(attrs_class: str, class_: set[str]) -> str:
    attrs_class_ = _get_class(attrs_class)
    return CLASS_SEP.join(class_.union(attrs_class_))


def _create_tag(
        tag: str,
        attrs: dict[str, str],
        text: str,
        children: list[dict]) -> Doc.Element:
    tag = Doc.Element(tag, attrs)
    tag.text = text
    for child in children:
        tag.append(create_doc_element(child))
    return tag


def create_doc_element(properties: dict) -> Doc.Element:
    tag = _get_tag(properties.get(TAG_KEY))
    text = _get_text(properties.get(TEXT_KEY))
    class_ = _get_class(properties.get(CLASS_KEY))
    attrs = _get_attrs(properties.get(ATTRS_KEY))
    children = _get_children(properties.get(CHILDREN_KEY))
    if class_:
        attrs[CLASS_ATTR_KEY] = _merge_class(attrs.get(CLASS_ATTR_KEY), class_)
    return _create_tag(tag, attrs, text, children)
