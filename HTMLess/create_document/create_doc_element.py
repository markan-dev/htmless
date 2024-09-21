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


def _get_attrs(attrs: Any) -> Attrs:
    if isinstance(attrs, str):
        attrs = {attrs: ''}
    if isinstance(attrs, dict):
        return {k: v for k, v in attrs.items() if isinstance(v, str)}
    return {}


def _has_special_key(content: dict) -> bool:
    return any(
        key in [TAG_KEY, CLASS_KEY, ATTRS_KEY, CONTENT_KEY] for key in content)


def _is_named_child(elem: Any) -> bool:
    return (
        isinstance(elem, dict)
        and len(elem) == 1
        and not _has_special_key(elem)
    )


def _get_content(content: Any) -> Content:
    if isinstance(content, dict) and not _has_special_key(content):
        content = list(content.values())
    if not isinstance(content, list):
        content = [content]
    for index, elem in enumerate(content):
        if _is_named_child(elem):
            content[index] = elem[list(elem.keys())[0]]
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
