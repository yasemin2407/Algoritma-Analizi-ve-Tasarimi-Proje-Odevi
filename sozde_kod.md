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
(aynı alt başlıklar)

# Bellman-Ford
(aynı alt başlıklar + negatif çevrim tespiti)
