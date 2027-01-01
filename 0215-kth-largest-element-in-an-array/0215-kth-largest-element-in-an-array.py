import heapq
class Solution:
    def findKthLargest(self, nums: list[int], k: int) -> int:
        heapq.heapify(nums)
        sorted = []
        while nums:
            sorted.append(heapq.heappop(nums))
        return sorted[-k]