import json

def load_inventory(path):
    with open(path) as f:
        return json.load(f)



def nodes_with_cc_off(nodes):
    result = []
    for node in nodes:
        if node["cc_mode"] == "off":
            result.append(node["name"])
    return result

nodes = load_inventory("inventory/nodes.json")
print(nodes_with_cc_off(nodes))
