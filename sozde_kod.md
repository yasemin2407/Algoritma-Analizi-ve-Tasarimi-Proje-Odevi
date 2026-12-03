# Dizi Tabanlı Dijkstra
## Sözde Kod
```text
DIJKSTRA-ARRAY(graph, s)
    V = graph.n
    // 1. BAŞLANGIÇ HAZIRLIĞI: Burada başlangıçta her düğüm birbirine sonsuz uzaklıkta ve henüz hiçbir ziyaretin gerçekleşmediğini belirtiyoruz.
    for i = 0 to V - 1
        distance[i] = ∞
        visited[i] = 0
        parent[i] = yok          // bir düğüme en kısa yoldan gelirken bir önceki adımımızda hangi düğümde olduğumuzu tutar
    distance[s] = 0          // Burada başlangıç düğümünün sonsuz uzaklıkta olan mesafesini 0 yapıyoruz ve minimum mesafeyi bulurken daha rahat hareket ederiz.

    // 2. ANA DÖNGÜ VE EN YAKIN DÜĞÜMÜ SEÇME: V tane düğüm olduğu için V tur dönmesi gerekiyor.
    for tur = 0 to V - 1
        min_distance = ∞
        u = -1
        for i = 0 to V - 1
            // Burada düğümün hiç ziyaret yapıp yapmadığını kontrol ediyoruz ve minimum mesafeden daha küçük ise  minimum mesafeyi güncelliyoruz.
            if visited[i] == 0 and distance[i] < min_distance
                min_distance = distance[i]
                u = i

        //  u == -1 kalırsa döngüyü sonlandırıyoruz çünkü artık en yakın düğümü bulamayacağız.
        // Ziyaret edilmemiş düğümler arasında mesafesi ∞ değerinden küçük olan hiçbir düğüm kalmamış demektir. Bu durumda kalan düğümlerin mesafesi sonsuz kalır, yani kaynaktan ulaşılamaz.
        if u == -1
            break

        visited[u] = 1       // seçilen u düğümünü ziyaret edildi olarak işaretliyoruz ki sonraki turlarda tekrar seçilmesini engelliyoruz.
        // bir düğümden bir düğüme giderken işaretlenen noktaların o düğüme olan uzaklığını ifade etmek için kullanıyoruz. Dolayısıyla bir kere işaretlendiğinde bir daha işaretlenmesine ihtiyaç duymuyoruz.
        // u, kesinleşmemiş düğümler arasında kaynaktan en yakın olan düğümdür. u'ya başka bir yoldan gelmek için kesinleşmemiş başka bir düğümden geçmek gerekir; o düğümler zaten u'dan daha uzaktır ve kenar ağırlıkları negatif olmadığı için o yoldan gelmek daha kısa olamaz. Bu yüzden u'nun mesafesi artık değişmez.

        // 3. KOMŞULARI GÜNCELLEME: Seçtiğimiz u düğümünün ziyaret edilmemiş komşularını geziyoruz; eğer u üzerinden o komşuya gitmek mevcut mesafeden daha kısaysa mesafeyi güncelliyoruz.
        // Komşuluk listesinde u'dan çıkan kenarlar doğrudan tutulduğu için sadece onları geziyoruz; u'ya bağlı olmayan düğümleri kontrol etmek gereksiz olur. Böylece her düğüm bir kez kesinleştiğinden tüm turlarda toplam işlem sayısı V·V değil, kenar sayısı E kadar olur.
        for her (v, w) in graph.adj[u]
            if visited[v] == 0 and distance[u] + w < distance[v]
                distance[v] = distance[u] + w
                parent[v] = u       // v düğümüne u üzerinden gelmenin şu ana kadarki yoldan daha kısa olduğunu kanıtladığımız anda, v düğümüne u düğümü üzerinden gelindiğini ifade ediyoruz.

    return distance, parent
```

## Zaman Karmaşıklığı (V ve E cinsinden, nedenleriyle)
Algoritmanın çalışma süresini incelerken her bir aşamayı ayrı ayrı ele alabiliriz:
* **Başlangıç Hazırlığı:** distance, visited ve parent dizilerinin tüm elemanlarına ilk değerlerini atadığımız döngü V kez çalışır. Bu kısmın maliyeti **O(V)** zaman karmaşıklığına sahip olur.
* **En Yakın Düğümü Seçme:** Ana döngü V kez döner ve her turda henüz ziyaret edilmemiş düğümler arasından en küçük mesafeye sahip olanı bulmak için tüm diziyi baştan sona tararız. İç içe iki döngü çalıştığı için bu adım tek başına **O(V*V) = O(V^2)** zaman karmaşıklığına sahip olur.
* **Komşuları Güncelleme:** Her düğüm visited[u] = 1 ile en fazla bir kez kesinleştirildiği için her düğümün komşuluk listesi graph.adj[u] algoritma boyunca yalnızca bir defa gezilir. Tüm düğümlerin komşuluk listelerinin toplam uzunluğu kenar sayısı E'ye eşit olduğundan, bu güncelleme işlemlerinin toplam maliyeti **O(E)** olur.

Tüm adımları birleştirdiğimizde toplam zaman karmaşıklığı O(V + V^2 + E) = **O(V^2 + E)** şeklinde ifade edilir. Basit bir yönlü çizgede kenar sayısı E en fazla V(V-1) olabileceği için E = O(V^2) olur. Dolayısıyla E terimi V^2 terimini aşamaz ve algoritmanın genel zaman karmaşıklığı **O(V^2)** olarak sadeleşir. Seyrek çizgelerde E küçük olsa bile en yakın düğümü seçmek için yapılan dizi taraması her durumda V^2 işlem gerektirdiğinden süre yine V^2 ile orantılı kalır.
## Ek Bellek Karmaşıklığı
Girdi olarak verilen çizge yapısını graph hariç tuttuğumuzda, algoritmanın çalışması sırasında tuttuğumuz yardımcı veri yapıları şunlardır:
* distance: V boyutlu dizi
* visited: V boyutlu dizi
* parent: V boyutlu dizi

Bunların dışında döngülerde kullandığımız u, min_distance gibi değişkenler sabit O(1) yer kaplar. Kenar sayısına E bağlı ekstra bir veri yapısı oluşturulmadığı için algoritmanın ek bellek gereksinimi **O(V)**'dir. Girdi olan graph yapısının kendisi O(V + E) yer kaplar, ancak bu girdinin bir parçası olduğu için ek bellek hesabına dahil edilmez.

## Açgözlü Seçimin Doğruluğu (Neden negatif kenar olmamalı?)
Dijkstra algoritması her adımda ziyaret edilmemiş düğümler arasından başlangıca en yakın olan düğümü (u) seçer ve bu düğümün mesafesini kesinleşmiş kabul eder. Bu açgözlü yaklaşımın doğru çalışmasının temel nedeni, çizgedeki tüm kenar ağırlıklarının negatif olmamasıdır. 

Seçilen u düğümüne başlangıçtan ulaşmak için alternatif bir rota izlemek isteseydik, henüz ziyaret edilmemiş başka bir düğümden geçmemiz gerekirdi. Ancak diğer tüm ziyaret edilmemiş düğümlerin başlangıca olan mesafesi zaten distance[u] değerinden büyük veya ona eşittir. Üzerine eklenecek yeni kenar ağırlıkları da negatif olamayacağı için, başka bir düğüm üzerinden dolaşarak u'ya daha kısa bir yoldan ulaşmak matematiksel olarak imkânsızdır.

Negatif ağırlıklı bir kenar olsaydı bu garanti bozulurdu: kesinleştirdiğimiz bir u düğümünden sonra, henüz kesinleşmemiş bir düğümden u'ya giden negatif bir kenar toplam mesafeyi düşürebilir ve u için kesinleştirdiğimiz değer yanlış çıkardı. Örneğin 0→1 (2), 0→2 (5), 2→1 (-4) kenarlarında Dijkstra önce 1. düğümü 2 mesafesiyle kesinleştirir, oysa gerçek en kısa yol 0→2→1 üzerinden 5 + (-4) = 1'dir.

# Yığın Tabanlı Dijkstra

## Sözde Kod
Önce hazır öncelik kuyruğu kullanmadan dizi üzerinde kurduğumuz `MinHeap` veri yapısının temel işlemlerini, ardından bu yapıyı kullanan `DIJKSTRA-HEAP` algoritmasını tanımlıyoruz:

```text
MIN-HEAP-PUSH(heap, mesafe, dugum)
    // Yeni (mesafe, dugum) çiftini dizinin en sonuna ekle ve ebeveyninden küçük olduğu sürece yukarı taşı (sift-up)
    heap.data sonuna (mesafe, dugum) ekle
    i = heap.boyut - 1
    while i > 0
        ebeveyn = (i - 1) // 2
        if heap.data[i].mesafe < heap.data[ebeveyn].mesafe
            heap.data[i] ile heap.data[ebeveyn] yer değiştir
            i = ebeveyn
        else
            break

MIN-HEAP-POP(heap)
    // Kökteki (0. indeks) en küçük mesafeli elemanı al; son elemanı köke koyup aşağı doğru batır (sift-down)
    en_kucuk = heap.data[0]
    son_eleman = heap.data dizisinin son elemanını çıkar
    if heap boş değilse
        heap.data[0] = son_eleman
        i = 0
        while True
            sol = 2 * i + 1
            sag = 2 * i + 2
            kucuk = i
            if sol < heap.boyut and heap.data[sol].mesafe < heap.data[kucuk].mesafe
                kucuk = sol
            if sag < heap.boyut and heap.data[sag].mesafe < heap.data[kucuk].mesafe
                kucuk = sag
            if kucuk == i
                break
            heap.data[i] ile heap.data[kucuk] yer değiştir
            i = kucuk
    return en_kucuk
```

```text
DIJKSTRA-HEAP(graph, s)
    V = graph.n
    // 1. BAŞLANGIÇ HAZIRLIĞI: Tüm mesafeler sonsuz, hiçbir düğüm kesinleşmedi ve yığına sadece başlangıç düğümü ekleniyor.
    for i = 0 to V - 1
        distance[i] = ∞
        visited[i] = 0
        parent[i] = yok
    distance[s] = 0

    heap = yeni boş MinHeap()
    MIN-HEAP-PUSH(heap, 0, s)    // Başlangıç düğümü 0 mesafeyle yığına atılır

    // 2. ANA DÖNGÜ VE YIĞINDAN EN YAKIN DÜĞÜMÜ ÇEKME:
    while heap boş değilken
        (d, u) = MIN-HEAP-POP(heap)

        // Tembel silme (eski kayıt) kontrolü: u düğümü daha önce daha kısa bir mesafeyle çıkıp kesinleştiyse bu eski kaydı atla.
        if visited[u] == 1
            continue

        visited[u] = 1       // u düğümünün en kısa mesafesi kesinleşti.

        // 3. KOMŞULARI GÜNCELLEME: u'nun kesinleşmemiş komşularında daha kısa yol bulunursa mesafeyi güncelle ve yığına ekle.
        for her (v, w) in graph.adj[u]
            if visited[v] == 0 and distance[u] + w < distance[v]
                distance[v] = distance[u] + w
                parent[v] = u
                MIN-HEAP-PUSH(heap, distance[v], v)

    return distance, parent
```

## Zaman Karmaşıklığı (V ve E cinsinden, nedenleriyle)
Algoritmanın adımlarını ayrı ayrı incelediğimizde:
* **Başlangıç Hazırlığı:** `distance`, `visited` ve `parent` dizilerinin ilk değerlerinin atanması **O(V)**, başlangıç düğümünün boş yığına eklenmesi **O(1)** sürer.
* **Yığının Boyutu ve Tek İşlem Maliyeti:** Tembel ekleme yönteminde her başarılı kenar gevşetmesinde yığına yeni bir kayıt eklenebilir; dolayısıyla yığındaki eleman sayısı en fazla `E + 1` olur. Basit yönlü çizgelerde `E ≤ V(V - 1) < V^2` olduğundan yığın yüksekliği `O(log E) = O(log(V^2)) = O(2 log V) =` **O(log V)** mertebesindedir.
* **En Küçüğü Çıkarma (`MIN-HEAP-POP`):** Yığına başlangıçta 1 eleman ve gevşetmeler boyunca en fazla `E` eleman eklendiği için `while` döngüsü en fazla `1 + E` (genel durumda `V + E` sınırında) çıkarma yapar. Her çıkarma `O(log V)` sürdüğünden toplam çıkarma maliyeti **O((V + E) log V)** olur.
* **Komşuları Güncelleme ve Yığına Ekleme (`MIN-HEAP-PUSH`):** `visited[u] == 1` kontrolü sayesinde her düğümün komşuluk listesi yalnızca bir kez gezilir; toplamda en fazla `E` kenar kontrol edilir ve en fazla `E` kez `MIN-HEAP-PUSH` çağrılır. Bunun toplam maliyeti **O(E log V)** olur.

Tüm aşamaları topladığımızda genel zaman karmaşıklığı `O(V + (V + E) log V)` yani **O((V + E) log V)** olarak elde edilir.

## Ek Bellek Karmaşıklığı
Girdi çizgesi (`graph`) hariç tutulduğunda algoritmanın kullandığı yardımcı yapılar:
* `distance`, `visited`, `parent`: Üçü de `V` boyutlu dizidir → **O(V)**.
* `heap` (`MinHeap` dizisi): Tembel ekleme yaklaşımında mesafesi her iyileşen komşu için yığına yeni bir `(mesafe, düğüm)` ikilisi eklendiğinden yığın en kötü durumda `E` adet kayıt barındırabilir → **O(E)**. *(Not: Konum dizili `decrease-key` yaklaşımı kullanılsaydı her düğüm yığında tek kopya bulunacağından ek bellek `O(V)` olurdu.)*

Dolayısıyla bu gerçeklemenin en kötü durum ek bellek karmaşıklığı **O(V + E)**'dir (seyrek çizgelerde `E ≈ 4V` olduğu için `O(V)` ile aynı mertebede davranır).

## Açgözlü Seçimin Doğruluğu (Neden negatif kenar olmamalı?)
Yığın tabanlı Dijkstra, dizi tabanlı Dijkstra ile **birebir aynı açgözlü seçim ilkesini** uygular; değişen tek şey en küçük mesafeli kesinleşmemiş düğümü `O(V)` dizi taraması yerine `O(log V)` sürede `MinHeap` kökünden almaktır. Kenar ağırlıkları negatif olmadığı sürece yığının tepesinden ilk kez çıkan `u` düğümüne daha uzaktaki kesinleşmemiş düğümler üzerinden dolaşarak daha kısa bir yoldan ulaşmak imkânsızdır.

Yığında aynı düğümün eski (daha büyük mesafeli) kopyalarının kalması da doğruluğu bozmaz: `MinHeap` her zaman en küçük mesafeli kaydı önce çıkardığı için düğüm ilk çıktığında gerçek en kısa mesafesiyle kesinleşir (`visited[u] = 1`), sonradan çıkan eski kopyalar ise `if visited[u] == 1: continue` satırıyla işlem yapılmadan atlanır. Negatif ağırlıklı kenar bulunduğunda ise tıpkı dizi tabanlı sürümde olduğu gibi erken kesinleştirme hatası oluşur.

# Bellman-Ford

## Sözde Kod
```text
BELLMAN-FORD(graph, s)
    V = graph.n
    // 1. BAŞLANGIÇ HAZIRLIĞI: Başlangıç düğümü 0, diğer tüm düğümler sonsuz uzaklıkta başlatılır.
    for i = 0 to V - 1
        distance[i] = ∞
        parent[i] = yok
    distance[s] = 0

    // 2. KENARLARI V - 1 KEZ GEVŞETME: Çevrimsiz en kısa yol en fazla V - 1 kenar içerebileceği için tüm kenarlar V - 1 tur gezilir.
    for tur = 1 to V - 1
        for u = 0 to V - 1
            if distance[u] == ∞
                continue
            for her (v, w) in graph.adj[u]
                if distance[u] + w < distance[v]
                    distance[v] = distance[u] + w
                    parent[v] = u

    // 3. NEGATİF AĞIRLIKLI ÇEVRİM KONTROLÜ: V. turda hâlâ kısalabilen bir mesafe varsa çizgede negatif ağırlıklı çevrim vardır.
    has_negative_cycle = False
    for u = 0 to V - 1
        if distance[u] == ∞
            continue
        for her (v, w) in graph.adj[u]
            if distance[u] + w < distance[v]
                has_negative_cycle = True
                break
        if has_negative_cycle == True
            break

    return distance, parent, has_negative_cycle
```

## Zaman Karmaşıklığı (V ve E cinsinden, nedenleriyle)
Algoritmanın çalışma süresini aşamalarına ayırdığımızda:
* **Başlangıç Hazırlığı:** `distance` ve `parent` dizilerinin `V` elemanına ilk değer atanması **O(V)** sürer.
* **Kenarları `V - 1` Tur Gevşetme:** Bir tur içinde `u = 0`'dan `V - 1`'e tüm düğümlerin komşuluk listeleri gezilir. Tüm düğümlerin komşuluk listelerinin toplam uzunluğu kenar sayısı `E` olduğu için tek bir turun maliyeti `O(V + E)`'dir. Bu işlem `V - 1` tur tekrarlandığında toplam maliyet `O(V(V + E))` olur. Bağlı veya kenar sayısı `E ≥ V` olan çizgelerde (örneğin deneylerimizdeki `E ≈ 4V` ve `E ≈ V^2/4` çizgelerde) `VE` terimi baskındır ve bu aşama **O(VE)** sürer. *(Not: Bir turda hiçbir kenar güncellenmediğinde döngüden erken çıkma iyileştirmesi eklenirse ortalama süre kısalabilir, ancak en kötü durum karmaşıklığı yine `O(VE)` kalır.)*
* **Negatif Çevrim Kontrolü (`V.` Tur):** Tüm kenarların son kez kontrol edilmesi tek bir tur olduğundan **O(V + E)** sürer.

Tüm adımlar birleştirildiğinde Bellman-Ford algoritmasının zaman karmaşıklığı **O(VE)** olarak elde edilir.

## Ek Bellek Karmaşıklığı
Girdi çizgesi (`graph`) dışında algoritma yalnızca iki yardımcı dizi tutar:
* `distance`: `V` boyutlu dizi
* `parent`: `V` boyutlu dizi

`visited` dizisine veya öncelik kuyruğuna ihtiyaç duyulmaz; döngü değişkenleri ve `has_negative_cycle` bayrağı sabit `O(1)` yer kaplar. Dolayısıyla ek bellek gereksinimi **O(V)**'dir.

## Doğruluk Gerekçesi ve Negatif Çevrim Tespiti
* **Negatif Kenarlarda Neden Doğru Çalışır?** `V` düğümlü bir çizgede çevrim içermeyen (basit) herhangi bir en kısa yol en fazla `V - 1` kenardan oluşabilir. Bellman-Ford, Dijkstra gibi düğümleri tek seferde kesinleştirmek yerine her turda çizgedeki tüm kenarları gevşetir. `k.` turun sonunda kaynaktan en fazla `k` kenar kullanılarak ulaşılabilecek tüm en kısa yollar doğru değerine ulaşır. Dolayısıyla negatif ağırlıklı kenarlar bulunsa bile (negatif çevrim olmadığı sürece) `V - 1` tur sonunda tüm düğümlerin gerçek en kısa mesafesi garanti altına alınır.
* **Negatif Çevrimi Nasıl Tespit Eder?** Çizgede kaynaktan ulaşılabilen negatif ağırlıklı bir çevrim yoksa `V - 1` turun ardından hiçbir en kısa yol daha fazla kısalmaz. Eğer `V.` turda hâlâ `distance[u] + w < distance[v]` eşitsizliğini sağlayan bir kenar bulunursa, en kısa yolun `V` kenar kullanarak küçülmeye devam ettiği anlaşılır. `V` düğümlü bir çizgede `V` kenarlı her yol güvercin yuvası ilkesi gereği en az bir düğümü tekrar ziyaret etmek zorundadır; bu da toplam ağırlığı negatif olan bir çevrimin varlığını kanıtlar.
