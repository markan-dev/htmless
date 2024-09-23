from typing import Any
from xml.etree import ElementTree as Doc

from ..config import (
    ATTRS_KEY,
    CLASS_ATTR_KEY,
    CLASS_KEY,
    CLASS_SEP,
    CONTENT_KEY,
    DEFAULT_TAG,
    TAG_KEY,
    TEXT_KEY,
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
    return obj if isinstance(obj, str) and obj != '' else DEFAULT_TAG


def _get_text(obj: Any) -> str:
    return obj if isinstance(obj, str) else ''


def _get_class(obj: Any) -> set[str]:
    match obj:
        case str():
            return set(obj.split(CLASS_SEP))
        case list():
            return {
                cls for classes in obj
                if isinstance(classes, str)
                for cls in classes.split(CLASS_SEP)
            }
    return set()


def _get_attr_or_none(obj: Any) -> tuple[str, str] | None:
    match obj:
        case str():
            return obj, ''
        case dict():
            if is_one_key_dict(obj):
                return first_item(obj)
    return None


def _get_list_attrs(lst: list) -> dict[str, str]:
    return dict(filter(
        lambda e: e is not None,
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


def _get_content_list(obj: Any) -> list:
    match obj:
        case list():
            return obj
        case dict():
            if not has_special_key(obj):
                return list(obj.values())
    return [obj]


def _get_content(obj: Any) -> list[dict]:
    return list(filter(
        lambda elem: isinstance(elem, dict),
        (_get_child_or_none(elem) for elem in _get_content_list(obj))
    ))


def _merge_class(attrs_class: str, class_: set[str]) -> str:
    attrs_class_ = _get_class(attrs_class)
    return CLASS_SEP.join(class_.union(attrs_class_))


def _create_tag(
        tag: str,
        attrs: dict[str, str],
        text: str,
        content: list[dict]) -> Doc.Element:
    tag = Doc.Element(tag, attrs)
    tag.text = text
    for child in content:
        tag.append(create_doc_element(child))
    return tag


def create_doc_element(properties: dict) -> Doc.Element:
    tag = _get_tag(properties.get(TAG_KEY))
    text = _get_text(properties.get(TEXT_KEY))
    class_ = _get_class(properties.get(CLASS_KEY))
    attrs = _get_attrs(properties.get(ATTRS_KEY))
    content = _get_content(properties.get(CONTENT_KEY))
    if class_:
        attrs[CLASS_ATTR_KEY] = _merge_class(attrs.get(CLASS_ATTR_KEY), class_)
    return _create_tag(tag, attrs, text, content)
