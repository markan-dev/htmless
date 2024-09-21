from typing import Any, TypeAlias
from xml.etree import ElementTree as Doc

from HTMLess.config import (
    ATTRS_KEY,
    CLASS_KEY,
    CONTENT_KEY,
    DEFAULT_TAG,
    TAG_KEY
)

Element: TypeAlias = dict | str

Tag: TypeAlias = str
Class: TypeAlias = set[str]
Attrs: TypeAlias = dict[str, str]
Content: TypeAlias = list[Doc.Element]

CLASS_ATTR_KEY = 'class'
CLASS_SEP = ' '


def _get_tag(tag: Any) -> Tag:
    return tag if isinstance(tag, str) else DEFAULT_TAG


def _get_class(class_: Any) -> Class:
    if isinstance(class_, str):
        class_ = [class_]
    if isinstance(class_, list):
        return {cls for classes in class_ for cls in classes.split(CLASS_SEP)}
    return set()


def _get_attrs(attrs: Any) -> Attrs:
    if isinstance(attrs, str):
        attrs = {attrs: ''}
    if isinstance(attrs, dict):
        return {k: v for k, v in attrs.items() if isinstance(v, str)}
    return {}


def _get_content(content: Any) -> Content:
    if isinstance(content, dict):
        contains_special_key = any(
            key in [TAG_KEY, CLASS_KEY, ATTRS_KEY, CONTENT_KEY]
            for key in content
        )
        if not contains_special_key:
            content = list(content.values())
    if not isinstance(content, list):
        content = [content]
    return [
        create_doc_element(elem)
        for elem in content if isinstance(elem, Element)
    ]


def _merge_class(attrs: Attrs, class_: Class) -> None:
    attrs_class_ = _get_class(attrs.get(CLASS_ATTR_KEY))
    class_ = class_.union(attrs_class_)
    if class_:
        attrs[CLASS_ATTR_KEY] = CLASS_SEP.join(class_)


def _create_dict_doc_element(elem: dict) -> Doc.Element:
    tag = _get_tag(elem.get(TAG_KEY))
    class_ = _get_class(elem.get(CLASS_KEY))
    attrs = _get_attrs(elem.get(ATTRS_KEY))
    content = _get_content(elem.get(CONTENT_KEY))
    _merge_class(attrs, class_)
    tag = Doc.Element(tag, attrs)
    for child in content:
        tag.append(child)
    return tag


def _create_str_doc_element(elem: str) -> Doc.Element:
    text_elem = Doc.Element('span')
    text_elem.text = elem
    return text_elem


def create_doc_element(elem: Element) -> Doc.Element:
    if isinstance(elem, str):
        return _create_str_doc_element(elem)
    return _create_dict_doc_element(elem)
