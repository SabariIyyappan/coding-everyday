import heapq

class MedianFinder:

    def __init__(self):
        self.minHeap = []
        self.maxHeap = []
        self.n = 0

    def addNum(self, num: int) -> None:
        self.n += 1

        # adding to the maxHeap
        heapq.heappush(self.maxHeap, -num)

        if self.minHeap and -self.maxHeap[0] > self.minHeap[0]:
            value = -heapq.heappop(self.maxHeap)
            heapq.heappush(self.minHeap, value)
            value = -heapq.heappop(self.minHeap)
            heapq.heappush(self.maxHeap, value)
        
        #rebalance the sizes
        if len(self.maxHeap) > len(self.minHeap) + 1:
            value = -heapq.heappop(self.maxHeap)
            heapq.heappush(self.minHeap, value)
            


    def findMedian(self) -> float:
        if (self.n%2) == 0:
            return ((-self.maxHeap[0] + self.minHeap[0])/ 2)
        else:
            return -self.maxHeap[0]
        

# Your MedianFinder object will be instantiated and called as such:
# obj = MedianFinder()
# obj.addNum(num)
# param_2 = obj.findMedian()