import heapq
import uuid
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


def add_edges(graph, node, pos, x=0.0, y=0.0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val)
        if node.left:
            graph.add_edge(node.id, node.left.id)
            lx = x - 1 / 2 ** layer
            pos[node.left.id] = (lx, y - 1)
            add_edges(graph, node.left, pos, x=lx, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            rx = x + 1 / 2 ** layer
            pos[node.right.id] = (rx, y - 1)
            add_edges(graph, node.right, pos, x=rx, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root):
    if tree_root is None:
        print("Порожнє дерево")
        return
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(tree, tree_root, pos)

    colors = [data["color"] for _, data in tree.nodes(data=True)]
    labels = {nid: data["label"] for nid, data in tree.nodes(data=True)}

    plt.figure(figsize=(8, 5))
    nx.draw(tree, pos=pos, labels=labels, arrows=False,
            node_size=2500, node_color=colors)
    plt.show()


def visualize_binary_heap(values, heap_type: str = "min"):
    if not values:
        draw_tree(None)
        return None

    a = list(values)
    if heap_type == "min":
        heapq.heapify(a)
    elif heap_type == "max":
        a = [-x for x in a]
        heapq.heapify(a)
        a = [-x for x in a]
    else:
        raise ValueError('heap_type має бути "min" або "max"')

    nodes = [Node(v) for v in a]
    for i, node in enumerate(nodes):
        li = 2 * i + 1
        ri = 2 * i + 2
        if li < len(nodes):
            node.left = nodes[li]
        if ri < len(nodes):
            node.right = nodes[ri]

    root = nodes[0]
    draw_tree(root)
    return root


if __name__ == "__main__":
    visualize_binary_heap([10, 4, 5, 1, 3, 2, 7])
    visualize_binary_heap([10, 4, 5, 1, 3, 2, 7], heap_type="max")