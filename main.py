from __future__ import annotations

from dataclasses import dataclass
from heapq import heappop, heappush
from typing import Dict, Iterable, List, Optional, Sequence, Set, Tuple


@dataclass(frozen=True)
class Edge:
    u: str
    v: str
    weight: float


class UnionFind:
    def __init__(self, items: Iterable[str]):
        self.parent: Dict[str, str] = {item: item for item in items}
        self.rank: Dict[str, int] = {item: 0 for item in items}

    def find(self, item: str) -> str:
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]

    def union(self, a: str, b: str) -> bool:
        root_a = self.find(a)
        root_b = self.find(b)

        if root_a == root_b:
            return False

        if self.rank[root_a] < self.rank[root_b]:
            self.parent[root_a] = root_b
        elif self.rank[root_a] > self.rank[root_b]:
            self.parent[root_b] = root_a
        else:
            self.parent[root_b] = root_a
            self.rank[root_a] += 1
        return True


class Graph:
    def __init__(self) -> None:
        self.vertices: Set[str] = set()
        self.edges: List[Edge] = []

    def add_vertex(self, vertex: str) -> None:
        self.vertices.add(vertex)

    def add_edge(self, u: str, v: str, weight: float) -> None:
        self.add_vertex(u)
        self.add_vertex(v)
        self.edges.append(Edge(u, v, weight))

    def adjacency_list(self) -> Dict[str, List[Tuple[float, str, str]]]:
        adjacency: Dict[str, List[Tuple[float, str, str]]] = {vertex: [] for vertex in self.vertices}
        for edge in self.edges:
            adjacency[edge.u].append((edge.weight, edge.u, edge.v))
            adjacency[edge.v].append((edge.weight, edge.v, edge.u))
        return adjacency

    def kruskal_mst(self) -> Tuple[List[Edge], float]:
        if not self.vertices:
            return [], 0.0

        uf = UnionFind(self.vertices)
        selected: List[Edge] = []
        total_cost = 0.0

        for edge in sorted(self.edges, key=lambda e: e.weight):
            if uf.union(edge.u, edge.v):
                selected.append(edge)
                total_cost += edge.weight
                if len(selected) == len(self.vertices) - 1:
                    break

        if len(selected) != len(self.vertices) - 1:
            raise ValueError("The graph is disconnected; an MST cannot be formed.")

        return selected, total_cost

    def prim_mst(self, start: Optional[str] = None) -> Tuple[List[Edge], float]:
        if not self.vertices:
            return [], 0.0

        adjacency = self.adjacency_list()
        start_vertex = start if start in self.vertices else next(iter(self.vertices))
        visited: Set[str] = {start_vertex}
        heap: List[Tuple[float, str, str]] = []
        selected: List[Edge] = []
        total_cost = 0.0

        for weight, frm, to in adjacency[start_vertex]:
            heappush(heap, (weight, frm, to))

        while heap and len(visited) < len(self.vertices):
            weight, frm, to = heappop(heap)
            if to in visited:
                continue

            visited.add(to)
            selected.append(Edge(frm, to, weight))
            total_cost += weight

            for next_weight, next_from, next_to in adjacency[to]:
                if next_to not in visited:
                    heappush(heap, (next_weight, next_from, next_to))

        if len(visited) != len(self.vertices):
            raise ValueError("The graph is disconnected; an MST cannot be formed.")

        return selected, total_cost


def format_edges(edges: Sequence[Edge]) -> str:
    if not edges:
        return "No edges selected."
    return "\n".join(f"{edge.u} -- {edge.v}  (cost: {edge.weight})" for edge in edges)


def read_vertices() -> List[str]:
    raw = input("Enter computer names separated by commas (example: A,B,C,D): ").strip()
    vertices = [vertex.strip() for vertex in raw.split(",") if vertex.strip()]
    if not vertices:
        raise ValueError("At least one computer is required.")
    return vertices


def read_edges(vertices: Set[str]) -> List[Edge]:
    print("Enter connections as: source destination cost")
    print("Example: A B 7")
    print("Press Enter on an empty line when finished.\n")

    edges: List[Edge] = []
    while True:
        raw = input("Edge: ").strip()
        if not raw:
            break

        parts = raw.split()
        if len(parts) != 3:
            print("Invalid format. Use: source destination cost")
            continue

        u, v, weight_text = parts
        if u not in vertices or v not in vertices:
            print("Both computers must be listed in the vertex set.")
            continue

        try:
            weight = float(weight_text)
        except ValueError:
            print("Cost must be a number.")
            continue

        edges.append(Edge(u, v, weight))

    if not edges:
        raise ValueError("At least one edge is required.")

    return edges


def build_custom_graph() -> Graph:
    vertices = read_vertices()
    graph = Graph()
    for vertex in vertices:
        graph.add_vertex(vertex)

    for edge in read_edges(set(vertices)):
        graph.add_edge(edge.u, edge.v, edge.weight)

    return graph


def sample_graph() -> Graph:
    graph = Graph()
    graph.add_edge("A", "B", 4)
    graph.add_edge("A", "C", 2)
    graph.add_edge("B", "C", 1)
    graph.add_edge("B", "D", 5)
    graph.add_edge("C", "D", 8)
    graph.add_edge("C", "E", 10)
    graph.add_edge("D", "E", 2)
    return graph


def choose_algorithm() -> str:
    print("Choose MST algorithm:")
    print("1) Kruskal")
    print("2) Prim")
    choice = input("Selection: ").strip()
    if choice == "2":
        return "prim"
    return "kruskal"


def choose_graph() -> Graph:
    print("Choose graph input mode:")
    print("1) Sample office network")
    print("2) Custom network")
    choice = input("Selection: ").strip()
    if choice == "2":
        return build_custom_graph()
    return sample_graph()


def main() -> None:
    print("Minimum Spanning Tree Builder")
    graph = choose_graph()
    algorithm = choose_algorithm()

    if algorithm == "prim":
        start = input("Start computer for Prim's algorithm (press Enter for default): ").strip() or None
        selected_edges, total_cost = graph.prim_mst(start)
    else:
        selected_edges, total_cost = graph.kruskal_mst()

    print("\nSelected connections:")
    print(format_edges(selected_edges))
    print(f"\nTotal cost: {total_cost}")


if __name__ == "__main__":
    main()
