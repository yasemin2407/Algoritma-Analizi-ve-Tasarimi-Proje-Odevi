"""
Komşuluk listesi tabanlı Graph sınıfı, parent dizisinden rotayı çıkaran yardımcı fonksiyonlar
ve deneyler için tekrarsız kenarlarla seyrek (4V) ve yoğun (V²/4) rastgele çizge üreten fonksiyonları içermektedir.
"""
import random
class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]
    
    def add_edge(self, u, v, w):
        self.adj[u].append((v, w))
        
    def edge_count(self):
        return sum(len(a) for a in self.adj)

#  ana rotayı doğrudan liste olarak vermemiz gerekiyor
def reconstruct_path(parent, src, target):
    """parent dizisini kullanarak src -> target en kisa yolunu liste olarak dondurur."""
    # Yolu tutacak bos liste ve hedeften geriye yuruyecek degisken
    path = []
    curr = target

    # Baslangica ulasana (parent degeri None olana) kadar geriye dogru dugumleri topla
    while curr is not None:
        path.append(curr)
        curr = parent[curr]  # parent bir liste oldugu icin koseli parantez ile bir onceki dugumu aliriz

    # Dugumleri hedeften baslangica dogru ekledigimiz icin listeyi ters ceviriyoruz (src -> ... -> target)
    path.reverse()

    # Eger ters cevrilen yol gercekten src'den basliyorsa gecerli bir yol vardir; yoksa hedefe ulasilamamistir
    if path and path[0] == src:
        return path
    else:
        return []

def generate_sparse_graph(n, max_weight=100):
    """Seyrek (E ~= 4V), negatif olmayan tam sayi agirlikli rastgele yonlu cizge uretir."""
    return _generate_random_graph(n, 4 * n, max_weight)

def _generate_random_graph(n, target_edges, max_weight=100):
    """Belirtilen dugum (n) ve hedef kenar sayisina gore rastgele yonlu cizge uretir."""
    g = Graph(n)
    # Olasi maksimum kenar sayisi n*(n-1)'i asmamak icin sinir koyuyoruz
    target_edges = min(target_edges, n * (n - 1))
    # Ayni (u, v) kenarini iki kez eklememek icin kume (set) kullaniyoruz
    existing_edges = set()

    # Baslangic dugumu 0'dan tum dugumlere ulasilabilsin diye 0 -> 1 -> ... -> n-1 zinciri kuruyoruz
    for i in range(n - 1):
        w = random.randint(1, max_weight)
        g.add_edge(i, i + 1, w)
        existing_edges.add((i, i + 1))

    # Hedef kenar sayisina ulasana kadar rastgele kenarlar ekliyoruz
    while len(existing_edges) < target_edges:
        u = random.randrange(n)
        v = random.randrange(n)
        # Kendine kenar (u == v) olmasin ve ayni kenar daha once eklenmemis olsun
        if u != v and (u, v) not in existing_edges:
            w = random.randint(1, max_weight)
            g.add_edge(u, v, w)
            existing_edges.add((u, v))

    return g


def generate_dense_graph(n, max_weight=100):
    """Yogun (E ~= V^2 / 4), negatif olmayan tam sayi agirlikli rastgele yonlu cizge uretir."""
    return _generate_random_graph(n, (n * n) // 4, max_weight)


if __name__ == "__main__":
    g = Graph(4)
    g.add_edge(0, 1, 2)
    g.add_edge(0, 2, 5)
    g.add_edge(2, 1, -4)
    g.add_edge(1, 3, 1)
    print(g.adj)
    print("Kenar sayisi:", g.edge_count())

        