"""Hazir oncelik kuyrugu (heapq vb.) kullanmadan ikili yigin (Min-Heap) veri yapisi."""


class MinHeap:
    def __init__(self):
        # Yigin elemanlarini (mesafe, dugum) ikilileri olarak tutan dizi
        self.data = []

    def is_empty(self):
        return len(self.data) == 0

    def push(self, dist, node):
        # Yeni elemani dizinin sonuna ekle ve yukari dogru tasi - O(log V)
        self.data.append((dist, node))
        self._sift_up(len(self.data) - 1)

    def pop(self):
        # Kokteki (0. indeks) en kucuk mesafeli elemani cikar - O(log V)
        if self.is_empty():
            raise IndexError("Bos yigindan eleman cikarilamaz.")

        min_item = self.data[0]
        last_item = self.data.pop()

        # Yiginda hala eleman kaldiysa son elemani koke koyup asagi batir
        if self.data:
            self.data[0] = last_item
            self._sift_down(0)

        return min_item

    def _sift_up(self, idx):
        # Eleman ebeveyninden kucuk oldugu surece yukari tasi
        data = self.data
        while idx > 0:
            parent_idx = (idx - 1) // 2
            if data[idx][0] < data[parent_idx][0]:
                data[idx], data[parent_idx] = data[parent_idx], data[idx]
                idx = parent_idx
            else:
                break

    def _sift_down(self, idx):
        # Eleman cocuklarindan buyuk oldugu surece daha kucuk cocukla yer degistirerek asagi indir
        data = self.data
        size = len(data)
        while True:
            left = 2 * idx + 1
            right = 2 * idx + 2
            smallest = idx

            if left < size and data[left][0] < data[smallest][0]:
                smallest = left
            if right < size and data[right][0] < data[smallest][0]:
                smallest = right

            if smallest == idx:
                break

            data[idx], data[smallest] = data[smallest], data[idx]
            idx = smallest
