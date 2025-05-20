from pathlib import Path
from typing import Any

import yaml
import sys

from HTMLess import create_html

MACROS_KEY = 'MACROS'
ROOT_KEY = 'HTML'


def _get_dict(obj: Any) -> dict:
    return obj if isinstance(obj, dict) else {}


def _read_input(file_path: Path) -> Any:
    with file_path.open('r') as file:
        return yaml.safe_load(file)


def _save_output(output: str, file_path: Path) -> None:
    file_path.write_text(output)


def main() -> None:
    if len(sys.argv) < 3:
        print("Usage: python example.py <input_file_path> <output_file_path>")
        return

    input_path = Path(sys.argv[1])
    output_path = Path(sys.argv[2])
    input_ = _get_dict(_read_input(input_path))
    root = _get_dict(input_.get(ROOT_KEY))
    macros = _get_dict(input_.get(MACROS_KEY))

    html = create_html(root, macros)
    _save_output(html, output_path)


if __name__ == '__main__':
    main()
