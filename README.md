# Tek Kaynaklı En Kısa Yol Algoritmalarının Analizi

Algoritma Analizi dersi proje ödevi (Konu 3). Ağırlıklı yönlü çizgelerde üç tek kaynaklı en kısa yol algoritması kodlandı, test edildi ve süreleri ölçüldü:

- Dizi tabanlı Dijkstra: `O(V²)`
- İkili yığın (min-heap) tabanlı Dijkstra: `O((V + E) log V)`
- Bellman-Ford: `O(VE)`

Çizgeler komşuluk listesiyle tutulur. İkili yığın, hazır öncelik kuyruğu kullanılmadan dizi üzerinde sıfırdan yazılmıştır. Tüm kodlar Python ile yazılmıştır.

## Dosyalar

| Dosya | Ne yapar |
|---|---|
| `graph.py` | Komşuluk listesi tabanlı `Graph` sınıfı. `parent` dizisinden rotayı çıkaran `reconstruct_path`. Seyrek (`E ≈ 4V`) ve yoğun (`E ≈ V²/4`) rastgele çizge üreticileri. |
| `min_heap.py` | Hazır kütüphane kullanmadan yazılmış ikili min-yığın (`push`, `pop`). |
| `algorithms.py` | `dijkstra_array`, `dijkstra_heap`, `bellman_ford`. |
| `tests.py` | 50 rastgele çizgede üç algoritmanın mesafelerini karşılaştıran otomatik test. Negatif kenar ve negatif çevrim örneği. |
| `benchmark.py` | Her (algoritma, girdi türü, V) için 5 tekrarlı süre ölçümü, oran tablosu (CSV) ve süre–V grafikleri. |
| `campus_app.py` | BTÜ Mimar Sinan Kampüsü yol ağı (21 düğüm, 60 kenar) ve 4 başlangıç–varış sorgusu. |
| `sozde_kod.md` | Üç algoritmanın sözde kodu, zaman ve bellek karmaşıklığı, doğruluk gerekçeleri. |
| `rapor_taslagi.md` | Raporun konu başlıkları. |
| `results/` | `benchmark.py` çıktıları: `benchmark_results.csv`, `seyrek_sure_v.png`, `yogun_sure_v.png`. |

## Gereksinimler

- Python 3
- `matplotlib` (yalnızca `benchmark.py` grafik çizimi için): `pip install matplotlib`

## Çalıştırma

Komutları proje klasöründe çalıştır:

```powershell
python algorithms.py     # küçük bir çizgede üç algoritmayı dener
python tests.py          # 50 rastgele çizge testi + negatif kenar/çevrim örnekleri
python campus_app.py     # kampüs yol ağında en kısa yollar
python benchmark.py      # süre ölçümleri ve grafikler (uzun sürer)
```

`benchmark.py` yaklaşık 3–4 dakika sürer. Yoğun çizgede `V = 1000` için Bellman-Ford tek başına yaklaşık 30 saniyelik ölçümler yapar. Çıktılar `results/` klasörüne yazılır.

## Notlar

- Girdi çizgeleri negatif olmayan tamsayı ağırlıklıdır. Rastgele çizgelerde kaynak düğüm (`0`) tüm düğümlere ulaşabilir (`0 → 1 → … → n-1` zinciri her çizgeye eklenir). Öz-döngü ve tekrarlı kenar yoktur.
- Yığın tabanlı Dijkstra'da `decrease-key` yerine tembel silme kullanılır: mesafe kısalınca yığına yeni kayıt eklenir, eski kayıt çıkınca `visited` kontrolüyle atlanır. Bu yüzden en kötü durumda ek bellek `O(V + E)` olur.
- Süreler çalıştırılan bilgisayara göre değişir. Karşılaştırmada süre/kuramsal fonksiyon oranları esas alınmalıdır.
- Kampüs haritasındaki mesafeler gerçek ölçüm değil, yaklaşık değerlerdir.
