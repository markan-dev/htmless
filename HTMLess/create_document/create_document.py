from xml.etree import ElementTree as Doc

from .create_doc_element import create_doc_element


def create_document(root_node: dict) -> str:
    doctype = '<!DOCTYPE html>\n'
    html = create_doc_element(root_node)
    Doc.indent(Doc.ElementTree(html), space='\t', level=0)
    return doctype + Doc.tostring(html, encoding='unicode', method='html')
