import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counter = Counter(nums)
        heap = []
        for key, val in counter.items():
            heapq.heappush(heap, (val, key))
        heap_sorted = []
        while heap:
            heap_sorted.append(heapq.heappop(heap))
        return [item[1] for item in heap_sorted[-k:]]