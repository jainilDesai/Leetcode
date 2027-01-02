class MedianFinder:

    def __init__(self):
        self.small = [] # Max heap -> small values
        self.large = [] # Min heap -> bigger values

    def addNum(self, num: int) -> None:
        #1 push to small and then move largest of small to large
        heapq.heappush(self.small, -num)
        heapq.heappush(self.large, -heapq.heappop(self.small))

        # Balance two heaps -> Move element from large to small if len(large) > len(small)
        if len(self.large) > len(self.small):
            heapq.heappush(self.small, -heapq.heappop(self.large))

    def findMedian(self) -> float:
        # if small heap is bigger then return first element from it
        if len(self.small) > len(self.large):
            return float(-self.small[0])
        # if both heaps are equal then return their average
        return float(-self.small[0] + self.large[0]) / 2
        


# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()