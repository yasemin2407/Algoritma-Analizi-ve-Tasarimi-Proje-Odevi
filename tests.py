"""Rastgele cizgelerde dogrulama testleri ve negatif kenar / negatif cevrim ornegi."""

from graph import Graph, generate_sparse_graph, generate_dense_graph
from algorithms import dijkstra_array, dijkstra_heap, bellman_ford


def test_random_graphs(num_tests=50):
    # 50 farkli rastgele cizge uzerinde uc algoritmayi karsilastiriyoruz
    for test_index in range(num_tests):
        # Cift turlarda seyrek, tek turlarda yogun cizge uretelim (50 dugumlu)
        if test_index % 2 == 0:
            random_graph = generate_sparse_graph(50)
        else:
            random_graph = generate_dense_graph(50)

        # Baslangic dugumu 0 icin uc algoritmayi da calistirip mesafe listelerini aliyoruz
        distance_array, parent_array = dijkstra_array(random_graph, 0)
        distance_heap, parent_heap = dijkstra_heap(random_graph, 0)
        distance_bellman_ford, parent_bellman_ford, has_negative_cycle = bellman_ford(random_graph, 0)

        # Uc algoritmanin buldugu mesafeler birebir ayni degilse hata verdiriyoruz
        assert distance_array == distance_heap == distance_bellman_ford, (
            f"{test_index}. testte algoritmalarin sonuclari uyusmadi!"
        )

    print(f"Basarili: {num_tests} rastgele cizgenin tamaminda uc algoritma birebir ayni sonuclari buldu!")


def demo_negative_weights():
    """En fazla 5 dugumlu negatif kenarli cizgede Dijkstra ve Bellman-Ford farkini gosterir."""
    # --- SENARYO 1: Negatif kenar var ama negatif cevrim yok ---
    # 0 -> 1 dogrudan 2 maliyetli gorunse de, 0 -> 2 -> 1 yolu 5 + (-4) = 1 maliyetle daha kisadir.
    # Dijkstra 1 dugumunu basta 2 maliyetle kesinlestirdigi icin sonradan gelen -4 kenarini kacirir.
    print("\n--- 1) Negatif Agirlikli Kenar Ornegi (4 Dugumlu) ---")
    negative_edge_graph = Graph(4)
    negative_edge_graph.add_edge(0, 1, 2)   # 0'dan 1'e dogrudan yol (maliyet 2)
    negative_edge_graph.add_edge(0, 2, 5)   # 0'dan 2'ye yol (maliyet 5)
    negative_edge_graph.add_edge(2, 1, -4)  # 2'den 1'e negatif agirlikli kenar (-4)
    negative_edge_graph.add_edge(1, 3, 1)   # 1'den 3'e yol (maliyet 1)

    # Ayni negatif kenarli cizge uzerinde uc algoritmayi da 0 baslangic dugumuyle calistiriyoruz
    distance_array, parent_array = dijkstra_array(negative_edge_graph, 0)
    distance_heap, parent_heap = dijkstra_heap(negative_edge_graph, 0)
    distance_bellman_ford, parent_bellman_ford, has_negative_cycle = bellman_ford(negative_edge_graph, 0)

    # Sonuclari ekrana yazdirip Dijkstra'nin yanildigini, Bellman-Ford'un dogru buldugunu gosteriyoruz
    print("Gercek en kisa mesafeler : [0, 1, 5, 2]  (0 -> 2 -> 1 -> 3 yolu)")
    print("Dizi Dijkstra sonucu     :", distance_array, " -> YANLIS (1 dugumu erken kesinlestirildi)")
    print("Yigin Dijkstra sonucu    :", distance_heap, " -> YANLIS")
    print("Bellman-Ford sonucu      :", distance_bellman_ford, " -> DOGRU | Negatif cevrim:", has_negative_cycle)

    # Negatif agirlikli (dongu) tespiti
    # 0 -> 1 -> 2 -> 0 dongusunun toplam agirligi 1 + (-3) + 1 = -1 oldugu icin her turda mesafe azalir.
    # Bellman-Ford V-1 (yani 2) turdan sonra 3. turda hala kisalma oldugunu gorup negatif cevrimi yakalar.
    print("\n--- 2) Negatif Agirlikli Cevrim Ornegi (3 Dugumlu) ---")
    negative_cycle_graph = Graph(3)
    negative_cycle_graph.add_edge(0, 1, 1)
    negative_cycle_graph.add_edge(1, 2, -3)
    negative_cycle_graph.add_edge(2, 0, 1)  # Toplam cevrim agirligi: 1 + (-3) + 1 = -1

    distance_cycle, parent_cycle, cycle_detected = bellman_ford(negative_cycle_graph, 0)
    print("Bellman-Ford negatif cevrim tespit etti mi?:", cycle_detected)


if __name__ == "__main__":
    # Once 50 rastgele (negatif kenarsiz) cizgede uc algoritmanin esitligini dogrula
    test_random_graphs(50)
    # Ardindan negatif kenar ve negatif cevrim orneklerini calistir
    demo_negative_weights()