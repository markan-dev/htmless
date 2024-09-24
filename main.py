from pathlib import Path
from typing import Any

import yaml

from HTMLess import create_html

INPUT_PATH = Path('input.yaml')
OUTPUT_PATH = Path('output.html')
MACROS_KEY = 'MACROS'
ROOT_KEY = 'HTML'


def _get_dict(obj: Any) -> dict:
    return obj if isinstance(obj, dict) else {}


def _read_input(file_path: Path) -> dict:
    with file_path.open('r') as file:
        return _get_dict(yaml.safe_load(file))


def _save_output(output: str, file_path: Path) -> None:
    file_path.write_text(output)


def main() -> None:
    input_ = _read_input(INPUT_PATH)
    root = _get_dict(input_.get(ROOT_KEY))
    macros = _get_dict(input_.get(MACROS_KEY))
    html = create_html(root, macros)
    _save_output(html, OUTPUT_PATH)


if __name__ == '__main__':
    main()
