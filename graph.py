class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]
    
    def add_edge(self, u, v, w):
        self.adj[u].append((v, w))
        
    def edge_count(self):
        return sum(len(a) for a in self.adj)
    
if __name__ == "__main__":
    g = Graph(4)
    g.add_edge(0, 1, 2)
    g.add_edge(0, 2, 5)
    g.add_edge(2, 1, -4)
    g.add_edge(1, 3, 1)
    print(g.adj)
    print("Kenar sayisi:", g.edge_count())

        