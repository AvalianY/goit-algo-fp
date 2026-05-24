import uuid
from collections import deque

import matplotlib.pyplot as plt
import networkx as nx


class Node:
    def __init__(self, key, color="#1296F0"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color
        self.id = str(uuid.uuid4())


# Побудова дерева з купи
def build_heap_tree(heap, index=0):
    if index >= len(heap):
        return None

    node = Node(heap[index])

    node.left = build_heap_tree(heap, 2 * index + 1)
    node.right = build_heap_tree(heap, 2 * index + 2)

    return node


# Додавання вузлів у граф
def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(
            node.id,
            color=node.color,
            label=node.val
        )

        if node.left:
            graph.add_edge(node.id, node.left.id)

            left_x = x - 1 / 2 ** layer

            pos[node.left.id] = (left_x, y - 1)

            add_edges(
                graph,
                node.left,
                pos,
                x=left_x,
                y=y - 1,
                layer=layer + 1
            )

        if node.right:
            graph.add_edge(node.id, node.right.id)

            right_x = x + 1 / 2 ** layer

            pos[node.right.id] = (right_x, y - 1)

            add_edges(
                graph,
                node.right,
                pos,
                x=right_x,
                y=y - 1,
                layer=layer + 1
            )

    return graph


# Генерація кольору
def generate_color(step, total_steps):
    intensity = int(255 * (step / total_steps))

    return f"#{intensity:02x}{150:02x}{240:02x}"


# DFS — обхід у глибину
def dfs_traversal(root):
    stack = [root]

    visited_order = []

    while stack:
        node = stack.pop()

        visited_order.append(node)

        if node.right:
            stack.append(node.right)

        if node.left:
            stack.append(node.left)

    return visited_order


# BFS — обхід у ширину
def bfs_traversal(root):
    queue = deque([root])

    visited_order = []

    while queue:
        node = queue.popleft()

        visited_order.append(node)

        if node.left:
            queue.append(node.left)

        if node.right:
            queue.append(node.right)

    return visited_order


# Візуалізація обходу
def visualize_traversal(root, traversal_type="DFS"):
    if traversal_type == "DFS":
        visited_nodes = dfs_traversal(root)
    else:
        visited_nodes = bfs_traversal(root)

    total_steps = len(visited_nodes)

    for index, node in enumerate(visited_nodes):
        node.color = generate_color(index, total_steps)

    tree = nx.DiGraph()

    pos = {root.id: (0, 0)}

    add_edges(tree, root, pos)

    colors = [
        node_data["color"]
        for _, node_data in tree.nodes(data=True)
    ]

    labels = {
        node_id: node_data["label"]
        for node_id, node_data in tree.nodes(data=True)
    }

    plt.figure(figsize=(10, 6))

    nx.draw(
        tree,
        pos=pos,
        labels=labels,
        arrows=False,
        node_size=2500,
        node_color=colors
    )

    plt.title(f"{traversal_type} Traversal")

    plt.show()



# Test
heap = [0, 4, 1, 5, 10, 3]

root = build_heap_tree(heap)

# DFS
visualize_traversal(root, "DFS")

# BFS
visualize_traversal(root, "BFS")