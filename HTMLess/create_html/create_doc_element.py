from xml.etree import ElementTree as Doc

from .property_getters import (
    get_attrs,
    get_children,
    get_class,
    get_tag,
    get_text,
)
from ..config import (
    ATTRS_KEY,
    CHILDREN_KEY,
    CLASS_ATTR_KEY,
    CLASS_KEY,
    CLASS_SEP,
    TAG_KEY,
    TEXT_KEY
)
from ..types import Attrs, Children, Tag


def _merge_class(attrs_class: str | None, class_: set[str]) -> str:
    attrs_class_ = get_class(attrs_class)
    return CLASS_SEP.join(sorted(class_.union(attrs_class_)))


def _create_tag(
        tag: Tag,
        attrs: Attrs,
        text: str,
        children: Children) -> Doc.Element:
    doc_tag = Doc.Element(tag, attrs)
    doc_tag.text = text
    for child in children:
        doc_tag.append(create_doc_element(child))
    return doc_tag


def create_doc_element(properties: dict) -> Doc.Element:
    tag = get_tag(properties.get(TAG_KEY))
    text = get_text(properties.get(TEXT_KEY))
    class_ = get_class(properties.get(CLASS_KEY))
    attrs = get_attrs(properties.get(ATTRS_KEY))
    children = get_children(properties.get(CHILDREN_KEY))
    if class_:
        attrs[CLASS_ATTR_KEY] = _merge_class(attrs.get(CLASS_ATTR_KEY), class_)
    return _create_tag(tag, attrs, text, children)
