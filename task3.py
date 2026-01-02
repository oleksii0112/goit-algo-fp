import matplotlib.pyplot as plt
import networkx as nx
import heapq

def dijkstra_heap(graph, start, end):
    distances = {vertex: float('infinity') for vertex in graph}
    distances[start] = 0
    previous = {vertex: None for vertex in graph}
    priority_queue = [(0, start)]

    while priority_queue:
        current_distance, current_vertex = heapq.heappop(priority_queue)
        if current_distance > distances[current_vertex]:
            continue
        if current_vertex == end:
            break
        for neighbor, weight in graph[current_vertex].items():
            distance = current_distance + weight
            if distance < distances[neighbor]:
                distances[neighbor] = distance
                previous[neighbor] = current_vertex
                heapq.heappush(priority_queue, (distance, neighbor))

    path = []
    current = end
    
    if distances[end] == float('infinity'):
        return None, float('infinity')
    while current is not None:
        path.append(current)
        current = previous[current]
    path = path[::-1]
    return path, distances[end]

def edges_to_labels(edge_list):
    return {(u, v): w for u, v, w in edge_list}

def create_graph():
    DG = nx.DiGraph()
    weighted_edges = [
        ("H", "1", 10), ("1", "H", 10), ("1", "2", 2),
        ("2", "1", 2), ("2", "3", 3), ("3", "2", 3),
        ("3", "4", 7), ("4", "3", 7), ("4", "5", 3), 
        ("5", "4", 3),
        ("2", "C", 4), ("C", "2", 4), ("5", "C", 3),
        ("C", "5", 100),
        ("3", "T", 5), ("T", "3", 5),
        ("3", "Vo", 6), ("Vo", "3", 6), ("Vo", "Vi", 1),
        ("Vi", "Vo", 1), ("Vi", "J", 2), ("J", "Vi", 2),  
        ("Vi", "V", 1), ("V", "Vi", 100), ("V", "Vo", 1), 
        ("Vo", "V", 100), 
        ("H", "L", 3), ("L", "H", 3), ("L", "K", 5), 
        ("K", "L", 5),      
    ]
    DG.add_weighted_edges_from(weighted_edges)
    return DG

def get_pos():
    pos = {'K': (-3, 17), 'L': (0, 14), 'H': (0, 6), '1': (0, -8), '2': (-1, -13), '3': (-2, -19),
           'T': (-5, -16), 'J': (-5, -34), 'Vi': (-4, -29), 'V': (-2, -30), 'Vo': (-3, -24),
           '4': (3, -24), '5': (4, -18), 'C': (2, -16)}
    return pos

def nx_to_dict(DG):
    return {node: {nbr: data["weight"] for nbr, data in DG[node].items()} for node in DG.nodes()}

def visualize_dijkstra_path(DG, path, pos):
    plt.figure(figsize=(12, 12))
    
    nx.draw(DG, pos, with_labels=True, node_color='lightcoral', node_size=1500, 
            font_weight='bold', arrowsize=15, font_size=10)

    symmetric_weights = [("H", "1", 10), ("1", "H", 10), ("1", "2", 2),
                         ("2", "1", 2), ("2", "3", 3), ("3", "2", 3),
                         ("3", "4", 7), ("4", "3", 7), ("4", "5", 3), 
                         ("5", "4", 3), ("2", "C", 4), ("C", "2", 4),
                         ("3", "Vo", 6), ("Vo", "3", 6), ("Vo", "Vi", 1),
                         ("Vi", "Vo", 1), ("Vi", "J", 2), ("J", "Vi", 2),
                         ("H", "L", 3), ("L", "H", 3), ("L", "K", 5), 
                         ("K", "L", 5), ("3", "T", 5), ("T", "3", 5)]

    asymmetric_weights_default = [("5", "C", 3),  ("Vi", "V", 1), ("V", "Vo", 1)]
    asymmetric_weights_penalty = [("C", "5", 100), ("V", "Vi", 100), ("Vo", "V", 100)]

    nx.draw_networkx_edge_labels(DG, pos, edge_labels=edges_to_labels(symmetric_weights), font_size=10)
    
    for (u, v), w in edges_to_labels(asymmetric_weights_default).items():
        x_mid, y_mid = (pos[u][0] + pos[v][0]) / 2, (pos[u][1] + pos[v][1]) / 2
        plt.text(x_mid, y_mid + 0.5, str(w), fontsize=10, color='blue', ha='center', 
                 bbox={"boxstyle": "round,pad=0.2", "fc": "lightblue", "alpha": 0.7})

    for (u, v), w in edges_to_labels(asymmetric_weights_penalty).items():
        x_mid, y_mid = (pos[u][0] + pos[v][0]) / 2, (pos[u][1] + pos[v][1]) / 2
        plt.text(x_mid, y_mid - 0.5, str(w), fontsize=10, color='white', ha='center',
                 bbox={"boxstyle": "round,pad=0.2", "fc": "red", "alpha": 0.9})
        
    if path:
        path_edges = list(zip(path[:-1], path[1:]))
        nx.draw_networkx_edges(DG, pos, edgelist=path_edges, edge_color='green', width=4, arrows=True)

    plt.title(f"Найкоротший шлях Дейкстри: {' -> '.join(path) if path else 'Не знайдено'}")
    plt.show()

if __name__ == '__main__':
    DG = create_graph()
    graph_dict = nx_to_dict(DG)
    
    print("""The map is:
    K - Kaufland
    L - Lidl
    H - home
    J - Jumbo
    V - Vivo
    T - Tomis mall""")
    s = input(f"What`s the start? ")
    e = input(f"What`s the end? ")
    START = s
    END = e
    
    print(f"Пошук шляху від '{START}' до '{END}'...")
    
    dijkstra_path, dijkstra_cost = dijkstra_heap(graph_dict, START, END)
    
    print("\n--- Шлях по Дейкстри через Binary Heap ---")
    if dijkstra_path:
        print(f"Шлях: {' -> '.join(dijkstra_path)}")
        print(f"Загальна вага (вартість): {dijkstra_cost}")
        
        pos = get_pos()
        visualize_dijkstra_path(DG, dijkstra_path, pos)
    else:
        print(f"Шлях від {START} до {END} не знайдено.")

