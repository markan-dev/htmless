from ..config import MACRO_PARAM_PREFIX
from ..types import Node
from ..utils import entries


def remove_macro_properties(node: Node) -> None:
    copy = node.copy()
    for key, value in entries(copy):
        if isinstance(key, str) and key.startswith(MACRO_PARAM_PREFIX):
            del node[key]
        elif isinstance(value, str):
            if value.startswith(MACRO_PARAM_PREFIX):
                del node[key]
        else:
            remove_macro_properties(value)
