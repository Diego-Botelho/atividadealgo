import heapq
from math import inf

def dijkstra(graph, start):
    distances = {node: inf for node in graph}
    previous = {node: None for node in graph}
    distances[start] = 0
    pq = [(0, start)]

    while pq:
        current_dist, current = heapq.heappop(pq)
        if current_dist > distances[current]:
            continue
        for neighbor, weight in graph[current].items():
            new_dist = current_dist + weight
            if new_dist < distances[neighbor]:
                distances[neighbor] = new_dist
                previous[neighbor] = current
                heapq.heappush(pq, (new_dist, neighbor))
    return distances, previous

def reconstruct_path(previous, target):
    path = []
    current = target
    while current is not None:
        path.append(current)
        current = previous[current]
    return path[::-1]

# Grafo de exemplo (cidades)
graph = {
    'A': {'B': 4, 'C': 2},
    'B': {'A': 4, 'C': 1, 'D': 5},
    'C': {'A': 2, 'B': 1, 'D': 8, 'E': 10},
    'D': {'B': 5, 'C': 8, 'E': 2, 'F': 6},
    'E': {'C': 10, 'D': 2, 'F': 3},
    'F': {'D': 6, 'E': 3}
}

print("Vértices disponíveis:", ", ".join(sorted(graph.keys())))
print()

# Usuário escolhe origem e destino
start = input("Digite o vértice de ORIGEM (ex: A): ").strip().upper()
target = input("Digite o vértice de DESTINO (ex: F): ").strip().upper()

if start not in graph or target not in graph:
    print("Vértice inválido!")
else:
    distances, previous = dijkstra(graph, start)
    
    if distances[target] == inf:
        print(f"Não existe caminho de {start} para {target}.")
    else:
        path = reconstruct_path(previous, target)
        print(f"\nCaminho mais curto: {' → '.join(path)}")
        print(f"Distância total: {distances[target]}")
        
        # Mostra todas as distâncias a partir da origem
        print(f"\nTodas as distâncias a partir de {start}:")
        for node in sorted(distances.keys()):
            dist = distances[node]
            print(f"  {node}: {dist if dist != inf else '∞'}")