from inventory import load_nodes, select_nodes
from check_gpu import load_gpus, check_temperature


def run(nodes):
    for node in nodes:
        cc = "on" if node["cc_mode"] else "off"
        print(f"== {node['name']} ({node['gpu']}, CC {cc}) ==")
        for gpu in load_gpus(node["smi_sample"]):
            status, message = check_temperature(gpu)
            print(f"  [{status}] {message}")


if __name__ == "__main__":
    nodes = load_nodes()

    print("All nodes:")
    run(nodes)

    print("\nCC-enabled nodes only:")
    run(select_nodes(nodes, cc_mode=True))
