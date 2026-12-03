class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]
    
    def add_edge(self, u, v, w):
        self.adj[u].append((v, w))
        
    def edge_count(self):
        return sum(len(a) for a in self.adj)


def reconstruct_path(parent, src, target):
    """parent dizisini kullanarak src -> target en kisa yolunu liste olarak dondurur."""
    pass


def generate_sparse_graph(n, max_weight=100):
    """Seyrek (E ~= 4V), negatif olmayan tam sayi agirlikli rastgele yonlu cizge uretir."""
    pass


def generate_dense_graph(n, max_weight=100):
    """Yogun (E ~= V^2 / 4), negatif olmayan tam sayi agirlikli rastgele yonlu cizge uretir."""
    pass


if __name__ == "__main__":
    g = Graph(4)
    g.add_edge(0, 1, 2)
    g.add_edge(0, 2, 5)
    g.add_edge(2, 1, -4)
    g.add_edge(1, 3, 1)
    print(g.adj)
    print("Kenar sayisi:", g.edge_count())

        