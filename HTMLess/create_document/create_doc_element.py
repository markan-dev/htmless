from typing import Any, TypeAlias
from xml.etree import ElementTree as Doc

from HTMLess.config import (
    ATTRS_KEY,
    CLASS_ATTRS_KEY, CLASS_KEY,
    CLASS_SEP,
    CONTENT_KEY,
    DEFAULT_TAG,
    TAG_KEY, TEXT_KEY
)
from HTMLess.insert_macros.utils import (
    get_named_child,
    has_special_key,
    is_named_child,
)

Element: TypeAlias = dict

Tag: TypeAlias = str
Text: TypeAlias = str
Class: TypeAlias = set[str]
Attrs: TypeAlias = dict[str, str]
Content: TypeAlias = list[Doc.Element]


def _get_tag(tag: Any) -> Tag:
    return tag if isinstance(tag, Tag) else DEFAULT_TAG


def _get_text(text: Any) -> Text:
    return text if isinstance(text, Text) else ''


def _get_class(class_: Any) -> Class:
    if isinstance(class_, str):
        class_ = [class_]
    if isinstance(class_, list):
        return {cls for classes in class_ for cls in classes.split(CLASS_SEP)}
    return set()


def _get_list_attrs(lst: list) -> Attrs:
    attrs = {}
    for attr in lst:
        if isinstance(attr, str):
            attrs[attr] = ''
        if isinstance(attr, dict) and len(attr) == 1:
            key = list(attr.keys())[0]
            attrs[key] = attr[key]
    return attrs


def _get_attrs(attrs: Any) -> Attrs:
    if isinstance(attrs, str):
        return {attrs: ''}
    if isinstance(attrs, list):
        return _get_list_attrs(attrs)
    if isinstance(attrs, dict):
        return {k: v for k, v in attrs.items() if isinstance(v, str)}
    return {}


def _get_content(content: Any) -> Content:
    if isinstance(content, dict) and not has_special_key(content):
        content = list(content.values())
    if not isinstance(content, list):
        content = [content]
    for index, elem in enumerate(content):
        if is_named_child(elem):
            content[index] = get_named_child(elem)
    return [
        create_doc_element(elem)
        for elem in content if isinstance(elem, Element)
    ]


def _merge_class(attrs: Attrs, class_: Class) -> None:
    attrs_class_ = _get_class(attrs.get(CLASS_ATTRS_KEY))
    class_ = class_.union(attrs_class_)
    if class_:
        attrs[CLASS_ATTRS_KEY] = CLASS_SEP.join(class_)


def create_doc_element(elem: Element) -> Doc.Element:
    tag = _get_tag(elem.get(TAG_KEY))
    text = _get_text(elem.get(TEXT_KEY))
    class_ = _get_class(elem.get(CLASS_KEY))
    attrs = _get_attrs(elem.get(ATTRS_KEY))
    content = _get_content(elem.get(CONTENT_KEY))
    _merge_class(attrs, class_)
    tag = Doc.Element(tag, attrs)
    tag.text = text
    for child in content:
        tag.append(child)
    return tag
