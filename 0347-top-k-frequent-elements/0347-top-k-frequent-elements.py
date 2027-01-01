import heapq
from collections import Counter
class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:
        counter = {}
        buckets = [[] for i in range(len(nums) + 1)]
        for n in nums:
            counter[n] = 1 + counter.get(n, 0)
        for key, val in counter.items():
            buckets[val].append(key)
        
        res = []
        for bucket in range(len(buckets) - 1, 0, -1):
            for n in buckets[bucket]:
                res.append(n)
                if len(res) == k:
                    return res