import yaml


def load_nodes(path="nodes.yaml"):
    with open(path) as f:
        data = yaml.safe_load(f)
    return data["nodes"]


def select_nodes(nodes, **filters):
    return [n for n in nodes if all(n.get(k) == v for k, v in filters.items())]
