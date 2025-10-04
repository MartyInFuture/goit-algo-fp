import uuid
from collections import deque
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color="#cfe9ff"):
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


def draw_tree(tree_root, title=""):
    if tree_root is None:
        print("Порожнє дерево")
        return
    G = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    add_edges(G, tree_root, pos)

    colors = [data["color"] for _, data in G.nodes(data=True)]
    labels = {nid: data["label"] for nid, data in G.nodes(data=True)}

    plt.clf()
    plt.title(title)
    nx.draw(G, pos=pos, labels=labels, arrows=False,
            node_size=2200, node_color=colors, linewidths=1, edgecolors="black")
    plt.pause(0.35)


def hex_color(rgb):
    r, g, b = rgb
    return f"#{int(r):02x}{int(g):02x}{int(b):02x}"


def gradient(n, start=(0x12, 0x96, 0xF0), end=(0xE6, 0xF2, 0xFF)):
    if n <= 1:
        return [hex_color(start)]
    colors = []
    for i in range(n):
        t = i / (n - 1)
        r = start[0] * (1 - t) + end[0] * t
        g = start[1] * (1 - t) + end[1] * t
        b = start[2] * (1 - t) + end[2] * t
        colors.append(hex_color((r, g, b)))
    return colors


def count_nodes(root):
    if not root:
        return 0
    c = 0
    q = deque([root])
    while q:
        n = q.popleft()
        c += 1
        if n.left: q.append(n.left)
        if n.right: q.append(n.right)
    return c


def dfs_visual(root: Node):
    if not root:
        return
    total = count_nodes(root)
    palette = gradient(total)
    step = 0

    stack = [root]
    visited = set()

    plt.figure(figsize=(9, 5))
    draw_tree(root, title="Старт DFS")

    while stack:
        node = stack.pop()
        if node.id in visited:
            continue
        visited.add(node.id)

        node.color = palette[step]
        step += 1

        draw_tree(root, title=f"DFS: відвідано {node.val}")

        if node.right and node.right.id not in visited:
            stack.append(node.right)
        if node.left and node.left.id not in visited:
            stack.append(node.left)

    plt.title("DFS завершено")


def bfs_visual(root: Node):
    if not root:
        return
    total = count_nodes(root)
    palette = gradient(total)
    step = 0

    q = deque([root])
    visited = set()

    plt.figure(figsize=(9, 5))
    draw_tree(root, title="Старт BFS")

    while q:
        node = q.popleft()
        if node.id in visited:
            continue
        visited.add(node.id)

        node.color = palette[step]
        step += 1

        draw_tree(root, title=f"BFS: відвідано {node.val}")

        if node.left and node.left.id not in visited:
            q.append(node.left)
        if node.right and node.right.id not in visited:
            q.append(node.right)

    plt.title("BFS завершено")


def make_example_tree():
    root = Node(0)
    root.left = Node(4)
    root.left.left = Node(5)
    root.left.right = Node(10)
    root.right = Node(1)
    root.right.left = Node(3)
    return root


if __name__ == "__main__":
    # DFS
    tree1 = make_example_tree()
    dfs_visual(tree1)
    plt.show()

    # BFS
    tree2 = make_example_tree()
    bfs_visual(tree2)
    plt.show()