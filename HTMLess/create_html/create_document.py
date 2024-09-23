from xml.etree import ElementTree as Doc

from .create_doc_element import create_doc_element
from ..config import DOCUMENT_PREFIX


def create_document(root: dict) -> str:
    doctype = DOCUMENT_PREFIX
    if root == {}:
        return ''
    html = create_doc_element(root)
    Doc.indent(Doc.ElementTree(html), space='\t', level=0)
    return doctype + Doc.tostring(html, encoding='unicode', method='html')
