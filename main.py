from pathlib import Path

import yaml

from HTMLess import create_html
from HTMLess import insert_macros

INPUT_PATH = Path('input.yaml')
OUTPUT_PATH = Path('output.html')
MACROS_KEY = 'MACROS'
HTML_KEY = 'HTML'


def _read_input(file_path: Path) -> dict:
    with file_path.open('r') as file:
        return yaml.safe_load(file) or {}


def _save_output(output: str, file_path: Path) -> None:
    file_path.parent.mkdir(parents=True, exist_ok=True)
    file_path.write_text(output)


def main() -> None:
    tree = _read_input(INPUT_PATH)
    root_node = tree.get(HTML_KEY)
    macros_node = tree.get(MACROS_KEY)
    html = ''
    if isinstance(root_node, dict):
        if isinstance(macros_node, dict):
            insert_macros(root_node, macros_node)
        html = create_html(root_node)
    _save_output(html, OUTPUT_PATH)


if __name__ == '__main__':
    main()
