from pathlib import Path

import yaml

from HTMLess import Node, create_html

INPUT_PATH = Path('input.yaml')
OUTPUT_PATH = Path('output.html')
MACROS_KEY = 'MACROS'
HTML_KEY = 'HTML'


def _read_input(file_path: Path) -> dict:
    with file_path.open('r') as file:
        return yaml.safe_load(file) or {}


def _save_output(output: str, file_path: Path) -> None:
    file_path.write_text(output)


def main() -> None:
    input_ = _read_input(INPUT_PATH)
    node = input_.get(HTML_KEY)
    macros = input_.get(MACROS_KEY)
    if not isinstance(macros, Node):
        macros = None
    if isinstance(node, Node):
        html = create_html(node, macros)
        _save_output(html, OUTPUT_PATH)


if __name__ == '__main__':
    main()
