"""Gercek hayat uygulamasi: En az 20 dugum ve 40 kenarli kampus / ilce yol agi."""

from graph import Graph, reconstruct_path
from algorithms import dijkstra_array, dijkstra_heap, bellman_ford


def build_road_network():
    """En az 20 dugum ve 40 kenar iceren BTU Mimar Sinan Kampusu yol agini kurar."""
    # Dugum numaralarini bina/nokta isimleriyle eslestiren sozluk (21 dugum: 0..20)
    node_names = {
        0: "Mimar Sinan Metro Cikisi",
        1: "Ana Giris Kapisi",
        2: "G Blok Onu",
        3: "Rektorluk",
        4: "Ogrenci Isleri",
        5: "MERLAB",
        6: "A Blok",
        7: "B Blok",
        8: "C Blok",
        9: "D Blok",
        10: "E Blok",
        11: "F Blok",
        12: "Merkez Kutuphane",
        13: "Ogrenci Merkezi ve Yemekhane",
        14: "Merkez Kantin",
        15: "Kiz Yurdu",
        16: "Acik Spor Sahalari",
        17: "Konferans Salonu",
        18: "Teknopark",
        19: "Dogu Cikis Kapisi",
        20: "Otopark",
    }

    node_count = len(node_names)
    campus_graph = Graph(node_count)

    # Kampusteki cift yonlu yuruyus yollari (metre cinsinden mesafe)
    # Her cift yonlu yol hem u -> v hem de v -> u olarak 2 yonlu kenar ekler
    two_way_roads = [
        (0, 1, 180),   # Metro Cikisi <-> Ana Giris Kapisi
        (1, 2, 110),   # Ana Giris Kapisi <-> G Blok Onu
        (1, 20, 140),  # Ana Giris Kapisi <-> Otopark
        (2, 3, 95),    # G Blok Onu <-> Rektorluk
        (2, 6, 130),   # G Blok Onu <-> A Blok
        (3, 4, 70),    # Rektorluk <-> Ogrenci Isleri
        (3, 17, 120),  # Rektorluk <-> Konferans Salonu
        (4, 12, 115),  # Ogrenci Isleri <-> Merkez Kutuphane
        (6, 5, 85),    # A Blok <-> MERLAB
        (6, 7, 90),    # A Blok <-> B Blok
        (5, 8, 95),    # MERLAB <-> C Blok
        (7, 8, 80),    # B Blok <-> C Blok
        (7, 14, 105),  # B Blok <-> Merkez Kantin
        (8, 9, 110),   # C Blok <-> D Blok
        (9, 10, 85),   # D Blok <-> E Blok
        (10, 11, 90),  # E Blok <-> F Blok
        (10, 12, 100), # E Blok <-> Merkez Kutuphane
        (12, 13, 125), # Merkez Kutuphane <-> Ogrenci Merkezi ve Yemekhane
        (14, 12, 95),  # Merkez Kantin <-> Merkez Kutuphane
        (14, 13, 110), # Merkez Kantin <-> Ogrenci Merkezi ve Yemekhane
        (13, 15, 160), # Ogrenci Merkezi ve Yemekhane <-> Kiz Yurdu
        (13, 16, 145), # Ogrenci Merkezi ve Yemekhane <-> Acik Spor Sahalari
        (15, 16, 130), # Kiz Yurdu <-> Acik Spor Sahalari
        (16, 19, 150), # Acik Spor Sahalari <-> Dogu Cikis Kapisi
        (17, 18, 175), # Konferans Salonu <-> Teknopark
        (18, 19, 140), # Teknopark <-> Dogu Cikis Kapisi
        (11, 18, 165), # F Blok <-> Teknopark
        (20, 6, 170),  # Otopark <-> A Blok
    ]

    for node_u, node_v, distance_meters in two_way_roads:
        campus_graph.add_edge(node_u, node_v, distance_meters)
        campus_graph.add_edge(node_v, node_u, distance_meters)

    # Kampus ici tek yonlu arac / ring yollari (yonlu cizge ozelligini gostermek icin)
    one_way_roads = [
        (20, 3, 150),  # Otopark -> Rektorluk (tek yon arac yolu)
        (3, 10, 190),  # Rektorluk -> E Blok (tek yon ring hatti)
        (10, 13, 140), # E Blok -> Ogrenci Merkezi ve Yemekhane (tek yon ring hatti)
        (19, 20, 320), # Dogu Cikis Kapisi -> Otopark (cevre baglanti yolu)
    ]

    for node_u, node_v, distance_meters in one_way_roads:
        campus_graph.add_edge(node_u, node_v, distance_meters)

    return campus_graph, node_names


def run_application():
    """En az 3 baslangic-varis cifti icin en kisa mesafe ve guzergahi bulup yazdirir."""
    campus_graph, node_names = build_road_network()

    print("=== BTU MIMAR SINAN KAMPUSU YOL AGI UYGULAMASI ===")
    print(f"Toplam Dugum Sayisi : {campus_graph.n}")
    print(f"Toplam Kenar Sayisi : {campus_graph.edge_count()}\n")

    # En kisa yolunu bulmak istedigimiz baslangic - varis ciftleri (4 farkli senaryo)
    route_queries = [
        (0, 7),   # Mimar Sinan Metro Cikisi -> B Blok
        (15, 6),  # Kiz Yurdu -> A Blok
        (7, 18),  # B Blok -> Teknopark
        (0, 19),  # Mimar Sinan Metro Cikisi -> Dogu Cikis Kapisi
    ]

    for query_index, (start_node, target_node) in enumerate(route_queries, start=1):
        # Uc algoritmayi da calistirip ayni en kisa mesafeyi bulduklarini dogruluyoruz
        distance_array, parent_array = dijkstra_array(campus_graph, start_node)
        distance_heap, parent_heap = dijkstra_heap(campus_graph, start_node)
        distance_bellman_ford, parent_bellman_ford, _ = bellman_ford(campus_graph, start_node)

        assert distance_array == distance_heap == distance_bellman_ford

        # parent_heap dizisinden izlenen dugum sirasini cikarip bina isimlerine ceviriyoruz
        shortest_path_nodes = reconstruct_path(parent_heap, start_node, target_node)
        route_names = " -> ".join(node_names[node_id] for node_id in shortest_path_nodes)
        total_distance = distance_heap[target_node]

        print(f"{query_index}) Baslangic : {node_names[start_node]}")
        print(f"   Varis     : {node_names[target_node]}")
        print(f"   Mesafe    : {total_distance} metre")
        print(f"   Guzergah  : {route_names}\n")


if __name__ == "__main__":
    run_application()
