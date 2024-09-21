from typing import TypeAlias
from xml.etree import ElementTree as Doc


DocElement: TypeAlias = dict | str | None

Tag: TypeAlias = str
Class: TypeAlias = list[str]
Attrs: TypeAlias = dict[str, str]
Content: TypeAlias = list[DocElement]


def _get_tag(elem: DocElement) -> Tag:
    return 'html'


def _get_class(elem: DocElement) -> Class:
    return []


def _get_attrs(elem: DocElement) -> Attrs:
    return {}


def _get_content(elem: DocElement) -> Content:
    return []


def _merge_class(attrs: dict, cls: Class) -> Attrs:
    pass


def _create_tag(tag: Tag, attrs: Attrs, content: Content) -> Doc.Element:
    tag = Doc.Element(tag, attrs)
    for elem in content:
        tag.append(create_element(elem))
    return tag


def create_element(elem: DocElement) -> Doc.Element:
    tag = _get_tag(elem)
    attrs = _get_attrs(elem)
    cls = _get_class(elem)
    content = _get_content(elem)
    _merge_class(attrs, cls)
    return _create_tag(tag, attrs, content)
