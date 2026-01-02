import uuid
import heapq
import networkx as nx
import matplotlib.pyplot as plt


class Node:
    def __init__(self, key, color = "skyblue"):
        self.left = None
        self.right = None
        self.val = key
        self.color = color # Додатковий аргумент для зберігання кольору вузла
        self.id = str(uuid.uuid4()) # Унікальний ідентифікатор для кожного вузла


def add_edges(graph, node, pos, x=0, y=0, layer=1):
    if node is not None:
        graph.add_node(node.id, color=node.color, label=node.val) # Використання id та збереження значення вузла
        if node.left:
            graph.add_edge(node.id, node.left.id)
            l = x - 1 / 2 ** layer
            pos[node.left.id] = (l, y - 1)
            l = add_edges(graph, node.left, pos, x=l, y=y - 1, layer=layer + 1)
        if node.right:
            graph.add_edge(node.id, node.right.id)
            r = x + 1 / 2 ** layer
            pos[node.right.id] = (r, y - 1)
            r = add_edges(graph, node.right, pos, x=r, y=y - 1, layer=layer + 1)
    return graph


def draw_tree(tree_root, title=""):
    tree = nx.DiGraph()
    pos = {tree_root.id: (0, 0)}
    tree = add_edges(tree, tree_root, pos)

    colors = [node[1]['color'] for node in tree.nodes(data=True)]
    labels = {node[0]: node[1]['label'] for node in tree.nodes(data=True)} # Використовуйте значення вузла для міток

    plt.figure(figsize=(8, 5))
    plt.title(title)
    nx.draw(tree, pos=pos, labels=labels, arrows=False, node_size=2500, node_color=colors)
    plt.show()

def build_heap_tree(heap, index=0):
    node = None
    if index < len(heap):
        node = Node(heap[index])
        left_index = 2 * index + 1
        right_index = 2 * index + 2
        node.left = build_heap_tree(heap, left_index)
        node.right = build_heap_tree(heap, right_index)
    return node

def generate_color(step, total_steps):
    base_color = [135, 206, 250]
    progress = step / max(1, total_steps - 1)
    darken_factor = 0.3 + (0.7 * progress)
    new_color = [
        int(base_color[0] * darken_factor),
        int(base_color[1] * darken_factor),
        int(base_color[2] * darken_factor)
    ]
    return f'#{new_color[0]:02x}{new_color[1]:02x}{new_color[2]:02x}'

def dfs_visualize(root, total_steps):
    visited = set()
    stack = [root]
    colors = {}
    step = 0
    while stack:
        node = stack.pop()
        if node.id not in visited:
            visited.add(node.id)
            node.color = generate_color(step, total_steps)
            colors[node.id] = node.color
            step += 1
            if node.right:
                stack.append(node.right)
            if node.left:
                stack.append(node.left)
    return colors


def bfs_visualize(root, total_steps=1):
    visited, queue = set(), [root]
    colors = {}
    step = 0
    while queue:
            node = queue.pop(0)
            node.color = generate_color(step, total_steps)
            colors[node.id] = node.color
            step += 1
            if node.left and node.left.id not in visited:
                visited.add(node.left.id)
                queue.append(node.left)
            if node.right and node.right.id not in visited:
                visited.add(node.right.id)
                queue.append(node.right)
    return colors

def count_nodes(node):
    if node is None:
        return 0
    return 1 + count_nodes(node.left) + count_nodes(node.right)

if __name__ == '__main__':

    heap_list_2 = [1,-3, 0, 555, 15.3, 15.3, 3, 5, 7, 9, 2]
    heapq.heapify(heap_list_2)

    total_nodes = len(heap_list_2)
    print(heap_list_2)

    root_dfs = build_heap_tree(heap_list_2)
    dfs_visualize(root_dfs, total_nodes)
    draw_tree(root_dfs, "DFS: ")

    root_bfs = build_heap_tree(heap_list_2)
    bfs_visualize(root_bfs, total_nodes)
    draw_tree(root_bfs, "BFS: ")
