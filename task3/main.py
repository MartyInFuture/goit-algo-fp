from heapq import heappush, heappop
from typing import Dict, List, Tuple, Hashable, Optional, DefaultDict
from collections import defaultdict

class Graph:
    def __init__(self):
        self.adj: DefaultDict[Hashable, List[Tuple[Hashable, float]]] = defaultdict(list)

    def add_edge(self, u, v, w: float, undirected: bool = False):
        self.adj[u].append((v, w))
        if undirected:
            self.adj[v].append((u, w))

    def nodes(self):
        s = set(self.adj.keys())
        for u in self.adj:
            for v, _ in self.adj[u]:
                s.add(v)
        return s


def dijkstra(g: Graph, start) -> Tuple[Dict[Hashable, float], Dict[Hashable, Optional[Hashable]]]:
    INF = float("inf")
    dist: Dict[Hashable, float] = {v: INF for v in g.nodes()}
    parent: Dict[Hashable, Optional[Hashable]] = {v: None for v in g.nodes()}

    dist[start] = 0.0

    heap: List[Tuple[float, Hashable]] = []
    heappush(heap, (0.0, start))

    while heap:
        d_u, u = heappop(heap)
        if d_u != dist[u]:  
            continue

        for v, w in g.adj.get(u, []):
            if d_u + w < dist[v]:
                dist[v] = d_u + w
                parent[v] = u
                heappush(heap, (dist[v], v))

    return dist, parent


def reconstruct_path(parent: Dict[Hashable, Optional[Hashable]], target) -> List[Hashable]:
    path = []
    cur = target
    while cur is not None:
        path.append(cur)
        cur = parent[cur]
    path.reverse()
    return path


if __name__ == "__main__":
    g = Graph()
    g.add_edge("A", "B", 4, undirected=True)
    g.add_edge("A", "C", 2, undirected=True)
    g.add_edge("B", "C", 5, undirected=True)
    g.add_edge("B", "D", 10, undirected=True)
    g.add_edge("C", "E", 3, undirected=True)
    g.add_edge("E", "D", 4, undirected=True)
    g.add_edge("D", "F", 11, undirected=True)

    start = "A"
    dist, parent = dijkstra(g, start)

    print(f"Найкоротші відстані від {start}:")
    for v in sorted(dist.keys()):
        print(f"  {v}: {dist[v]}")

    target = "F"
    path = reconstruct_path(parent, target)
    if dist.get(target, float('inf')) < float('inf'):
        print(f"Шлях {start} → {target}: {' -> '.join(path)} (вартість {dist[target]})")
    else:
        print(f"{target} недосяжна з {start}")