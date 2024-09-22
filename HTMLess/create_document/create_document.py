from xml.etree import ElementTree as Doc

from .create_doc_element import create_doc_element
from ..config import DOCUMENT_PREFIX


def create_document(root_node: dict) -> str:
    doctype = DOCUMENT_PREFIX
    html = create_doc_element(root_node)
    Doc.indent(Doc.ElementTree(html), space='\t', level=0)
    return doctype + Doc.tostring(html, encoding='unicode', method='html')
