# Deneysel sure olcumleri, oran tablolari ve grafik olusturma.

import csv
import math
import os
import time
import matplotlib.pyplot as plt
from graph import generate_sparse_graph, generate_dense_graph
from algorithms import dijkstra_array, dijkstra_heap, bellman_ford

def measure_algorithm(algorithm_function, graph, src=0, repeats=5):
    """Belirtilen algoritmayi en az 5 tekrar ile calistirip ortalama sureyi döndürür."""
    total_time = 0.0

    # Algoritmayi repeats (5) kez arka arkaya calistirip her seferinde gecen sureyi topluyoruz
    for repeat_index in range(repeats):
        start_time = time.perf_counter()       # Kronometreyi baslat
        algorithm_function(graph, src)         # Algoritmayi calistir
        end_time = time.perf_counter()         # Kronometreyi durdur
        total_time += (end_time - start_time)  # Bu turun suresini toplama ekle

    # Toplam sureyi tekrar sayisina bolerek ortalama sureyi buluyoruz
    average_time = total_time / repeats
    return average_time


def run_benchmarks():
    """Foydeki V degerleri ve girdi turleri icin olcumleri calistirip tablolari olusturur."""
    results = []

    # Girdi turleri, kullanilacak cizge uretici fonksiyon ve V boyutlari
    scenarios = [
        ("Seyrek", generate_sparse_graph, [100, 500, 1000, 2000, 5000, 10000], 5000),
        ("Yogun", generate_dense_graph, [100, 500, 1000, 2000], 1000),
    ]

    print(f"{'Girdi Turu':<10} | {'V':<6} | {'E':<8} | {'Algoritma':<16} | {'Sure (sn)':<12} | {'Sure / Kuramsal Oran'}")
    print("-" * 82)

    for graph_type, generator_function, vertex_sizes, bellman_ford_limit in scenarios:
        for vertex_count in vertex_sizes:
            # Ayni V boyutu icin tek bir rastgele cizge uretip uc algoritmayi ayni cizgede karsilastiriyoruz
            test_graph = generator_function(vertex_count)
            edge_count = test_graph.edge_count()

            # Calistirilacak algoritmalari ve kuramsal formullerini listeliyoruz
            algorithm_list = [
                ("Dizi Dijkstra", dijkstra_array, vertex_count ** 2),
                ("Yigin Dijkstra", dijkstra_heap, (vertex_count + edge_count) * math.log2(vertex_count)),
            ]

            # Bellman-Ford yalnizca foyde belirtilen ust sinir dahilindeyse listeye eklenir
            if vertex_count <= bellman_ford_limit:
                algorithm_list.append(("Bellman-Ford", bellman_ford, vertex_count * edge_count))

            # Listedeki her algoritmayi 5 tekrar ile olcup orani hesapliyoruz
            for algorithm_name, algorithm_function, theoretical_value in algorithm_list:
                average_time = measure_algorithm(algorithm_function, test_graph, src=0, repeats=5)
                time_to_theory_ratio = average_time / theoretical_value

                print(
                    f"{graph_type:<10} | {vertex_count:<6} | {edge_count:<8} | "
                    f"{algorithm_name:<16} | {average_time:<12.6f} | {time_to_theory_ratio:.3e}",
                    flush=True,
                )

                results.append({
                    "graph_type": graph_type,
                    "vertex_count": vertex_count,
                    "edge_count": edge_count,
                    "algorithm_name": algorithm_name,
                    "average_time": average_time,
                    "theoretical_value": theoretical_value,
                    "ratio": time_to_theory_ratio,
                })

    # Sonuclari raporda kolayca kullanabilmek icin results/benchmark_results.csv dosyasina kaydediyoruz
    os.makedirs("results", exist_ok=True)
    csv_path = os.path.join("results", "benchmark_results.csv")
    with open(csv_path, mode="w", newline="", encoding="utf-8") as csv_file:
        writer = csv.DictWriter(csv_file, fieldnames=results[0].keys())
        writer.writeheader()
        writer.writerows(results)

    print(f"\nOlcum tablosu kaydedildi: {csv_path}")
    return results

def plot_results(results):
    """Seyrek ve yogun cizgeler icin Sure - V grafiklerini cizdirip results/ klasorune kaydeder."""
    # Grafiklerin kaydedilecegi results klasorunu (yoksa) olusturuyoruz
    os.makedirs("results", exist_ok=True)

    # Hem Seyrek hem Yogun girdi turu icin ayri birer resim dosyasi (.png) uretiyoruz
    for graph_type, filename in [("Seyrek", "seyrek_sure_v.png"), ("Yogun", "yogun_sure_v.png")]:
        # Tek bir resim kagidini (figure) yan yana 2 grafik kutusuna (left_plot ve right_plot) boluyoruz
        figure, (left_plot, right_plot) = plt.subplots(1, 2, figsize=(13, 5))

        # --- SOL GRAFIK: Uc algoritmanin tamami ---
        for algorithm_name in ["Dizi Dijkstra", "Yigin Dijkstra", "Bellman-Ford"]:
            # Tum sonuclar icinden sadece ilgili girdi turune ve algoritmaya ait satirlari filtreliyoruz
            filtered_rows = [
                row for row in results
                if row["graph_type"] == graph_type and row["algorithm_name"] == algorithm_name
            ]
            # Yatay eksen (x) icin dugum sayilarini, dikey eksen (y) icin ortalama sureleri aliyoruz
            x_vertices = [row["vertex_count"] for row in filtered_rows]
            y_times = [row["average_time"] for row in filtered_rows]
            # Sol grafige cizgiyi ve nokta isaretlerini (marker="o") ciziyoruz
            left_plot.plot(x_vertices, y_times, marker="o", linewidth=2, label=algorithm_name)

        # Sol grafigin baslik, eksen isimleri, izgara (grid) ve renk aciklama kutusu (legend) ayarlari
        left_plot.set_title(f"{graph_type} Çizgeler: Üç Algoritma Karşılaştırması")
        left_plot.set_xlabel("Düğüm Sayısı (V)")
        left_plot.set_ylabel("Ortalama Süre (saniye)")
        left_plot.grid(True, linestyle="--", alpha=0.5)
        left_plot.legend()

        # --- SAG GRAFIK: Sadece Dizi ve Yigin Dijkstra yakin gorunumu ---
        # Bellman-Ford cok buyuk surelere ciktigi icin iki Dijkstra arasindaki farki sagda yakindan gosteriyoruz
        for algorithm_name in ["Dizi Dijkstra", "Yigin Dijkstra"]:
            filtered_rows = [
                row for row in results
                if row["graph_type"] == graph_type and row["algorithm_name"] == algorithm_name
            ]
            x_vertices = [row["vertex_count"] for row in filtered_rows]
            y_times = [row["average_time"] for row in filtered_rows]
            right_plot.plot(x_vertices, y_times, marker="o", linewidth=2, label=algorithm_name)

        right_plot.set_title(f"{graph_type} Çizgeler: Dizi vs Yığın Dijkstra (Yakın Görünüm)")
        right_plot.set_xlabel("Düğüm Sayısı (V)")
        right_plot.set_ylabel("Ortalama Süre (saniye)")
        right_plot.grid(True, linestyle="--", alpha=0.5)
        right_plot.legend()

        # Yazilarin ust uste binmemesi icin bosluklari otomatik duzenleyip resmi dosyaya kaydedilmesi
        plt.tight_layout()
        save_path = os.path.join("results", filename)
        plt.savefig(save_path, dpi=150)
        plt.close(figure)
        print(f"Grafik kaydedildi: {save_path}")


if __name__ == "__main__":
    # Once tum sure olcumlerini calistirip sonuclari alınması ve CSV olarak kaydedilmesi
    benchmark_results = run_benchmarks()
    # Ardindan elde edilen sonuclarla Seyrek ve Yogun grafiklerini cizdirilmesi
    plot_results(benchmark_results)
