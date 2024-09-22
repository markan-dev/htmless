from pathlib import Path

import yaml

from HTMLess import create_document, insert_macros

INPUT_PATH = Path('input.yaml')
PREPARED_INPUT_PATH = Path('prepared_input.yaml')
OUTPUT_PATH = Path('output.html')
MACROS_KEY = 'MACROS'
HTML_KEY = 'HTML'

def _read_input(file_path: Path) -> dict:
    with file_path.open('r') as file:
        return yaml.safe_load(file) or {}


def _save_output(output: str, file_path: Path) -> None:
    file_path.write_text(output)


def _save_root_node(root_node: dict, file_path: Path) -> None:
    with file_path.open('w') as file:
        yaml.safe_dump(root_node, file, sort_keys=False, encoding='unicode')


def main() -> None:
    input_dict = _read_input(INPUT_PATH)
    root_node = input_dict.get(HTML_KEY)
    macros_node = input_dict.get(MACROS_KEY)
    html = ''
    if isinstance(root_node, dict):
        if isinstance(macros_node, dict):
            insert_macros(root_node, macros_node)
        _save_root_node(root_node, PREPARED_INPUT_PATH)
        html = create_document(root_node)
    _save_output(html, OUTPUT_PATH)


if __name__ == '__main__':
    main()
