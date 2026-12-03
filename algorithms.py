"""Tek kaynakli en kisa yol algoritmalari: Dizi Dijkstra, Yigin Dijkstra ve Bellman-Ford."""

from min_heap import MinHeap


def dijkstra_array(graph, src):
    n = graph.n
    distance = [float('inf')] * n
    visited = [False] * n
    parent = [None] * n
    distance[src] = 0          
    for _ in range(n):
        min_distance = float('inf')
        u = -1
        for i in range(n):
            if visited[i] == 0 and distance[i] < min_distance:
                min_distance = distance[i]
                u = i
        if u == -1:
            break

        visited[u] = True       
        for v, w in graph.adj[u]:
            if visited[v] == 0 and distance[u] + w < distance[v]:
                distance[v] = distance[u] + w
                parent[v] = u       
    return distance, parent


def dijkstra_heap(graph, src):
    """Ikili yigin (MinHeap) tabanli Dijkstra algoritmasi - O((V + E) log V).
    Cikti olarak (dist, parent) dondurur.
    """
    pass


def bellman_ford(graph, src):
    """Bellman-Ford algoritmasi - O(VE).
    Cikti olarak (dist, parent, has_negative_cycle) dondurur.
    """
    pass


if __name__ == "__main__":
    from graph import Graph

    g = Graph(4)
    g.add_edge(0, 1, 4)
    g.add_edge(0, 2, 1)
    g.add_edge(2, 1, 2)
    g.add_edge(1, 3, 1)
    g.add_edge(2, 3, 5)
    dist, parent = dijkstra_array(g, 0)
    print(dist, parent)
