import yaml


def create_html(root_node: dict) -> str:
    return yaml.dump(root_node)
