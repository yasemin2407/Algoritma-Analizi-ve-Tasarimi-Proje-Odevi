"""Tek kaynakli en kisa yol algoritmalari: Dizi Dijkstra, Yigin Dijkstra ve Bellman-Ford."""

from min_heap import MinHeap


def dijkstra_array(graph, src):
    """Dizi tabanli Dijkstra algoritmasi - O(V^2)."""
    n = graph.n

    # 1. Baslangic hazirligi: tum mesafeler sonsuz, hicbir dugum kesinlesmedi - O(V)
    distance = [float('inf')] * n
    visited = [False] * n
    parent = [None] * n      # En kisa yolda her dugume hangi onceki dugumden gelindigini tutar
    distance[src] = 0        # Baslangic dugumunun kendisine uzakligi 0 yapilir

    # 2. Ana dongu: V dugum icin en fazla V tur doner
    for _ in range(n):
        min_distance = float('inf')
        u = -1

        # Ziyaret edilmemis dugumler arasindan en kucuk mesafeli u dugumunu bul - O(V)
        for i in range(n):
            if visited[i] == 0 and distance[i] < min_distance:
                min_distance = distance[i]
                u = i

        # Kalan dugumlerin hepsi sonsuz uzakliktaysa ulasilamiyor demektir, donguyu bitir
        if u == -1:
            break

        # Secilen u dugumunun mesafesi kesinlesir, tekrar secilmemesi icin isaretlenir
        visited[u] = True

        # 3. Komsulari guncelleme (gevsetme): sadece u'dan cikan kenarlari gez - toplamda O(E)
        for v, w in graph.adj[u]:
            # u uzerinden v'ye gitmek mevcut mesafeden daha kisaysa mesafe ve onceki dugumu guncelle
            if visited[v] == 0 and distance[u] + w < distance[v]:
                distance[v] = distance[u] + w
                parent[v] = u

    return distance, parent


def dijkstra_heap(graph, src):
    """Ikili yigin (MinHeap) tabanli Dijkstra algoritmasi - O((V + E) log V)."""
    n = graph.n

    # 1. Baslangic hazirligi: tum mesafeler sonsuz, hicbir dugum kesinlesmedi - O(V)
    distance = [float('inf')] * n
    visited = [False] * n
    parent = [None] * n
    distance[src] = 0

    # Baslangic dugumu 0 mesafeyle ikili yigina eklenir
    heap = MinHeap()
    heap.push(0, src)

    # 2. Ana dongu: yiginda eleman kaldigi surece en kucuk mesafeli dugumu cikar
    while not heap.is_empty():
        d, u = heap.pop()

        # Tembel silme kontrolu: u daha once daha kisa bir mesafeyle kesinlestiyse bu eski kaydi atla
        if visited[u]:
            continue

        # Secilen u dugumunun en kisa mesafesi kesinlesir
        visited[u] = True

        # 3. Komsulari guncelleme (gevsetme) ve yeni mesafeyi yigina ekleme - toplamda O(E log V)
        for v, w in graph.adj[u]:
            if not visited[v] and distance[u] + w < distance[v]:
                distance[v] = distance[u] + w
                parent[v] = u
                heap.push(distance[v], v)

    return distance, parent


def bellman_ford(graph, src):
    """Bellman-Ford algoritmasi - O(VE).
    Cikti olarak (distance, parent, has_negative_cycle) dondurur.
    """
    n = graph.n
    adj = graph.adj
    inf = float('inf')

    # 1. Baslangic hazirligi: baslangic 0, diger tum dugumler sonsuz - O(V)
    distance = [inf] * n
    parent = [None] * n
    distance[src] = 0

    # 2. Tum kenarlari V - 1 tur boyunca gevset - O(VE)
    for _ in range(n - 1):
        for u in range(n):
            du = distance[u]
            if du == inf:
                continue
            for v, w in adj[u]:
                if du + w < distance[v]:
                    distance[v] = du + w
                    parent[v] = u

    # 3. Negatif agirlikli cevrim kontrolu (V. tur) - O(V + E)
    # V - 1 turdan sonra hala kisalabilen bir kenar varsa negatif cevrim vardir
    has_negative_cycle = False
    for u in range(n):
        du = distance[u]
        if du == inf:
            continue
        for v, w in adj[u]:
            if du + w < distance[v]:
                has_negative_cycle = True
                break
        if has_negative_cycle:
            break

    return distance, parent, has_negative_cycle


if __name__ == "__main__":
    from graph import Graph

    g = Graph(4)
    g.add_edge(0, 1, 4)
    g.add_edge(0, 2, 1)
    g.add_edge(2, 1, 2)
    g.add_edge(1, 3, 1)
    g.add_edge(2, 3, 5)
    dist_arr, parent_arr = dijkstra_array(g, 0)
    dist_heap, parent_heap = dijkstra_heap(g, 0)
    dist_bf, parent_bf, neg_cycle = bellman_ford(g, 0)
    print("Dizi Dijkstra :", dist_arr, parent_arr)
    print("Yigin Dijkstra:", dist_heap, parent_heap)
    print("Bellman-Ford  :", dist_bf, parent_bf, "Negatif cevrim:", neg_cycle)
