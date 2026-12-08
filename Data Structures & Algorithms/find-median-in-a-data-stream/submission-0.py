import heapq
class MedianFinder:

    def __init__(self):
        self.max_heap = []
        self.min_heap = []

    def addNum(self, num: int) -> None:
        if self.min_heap and num >= self.min_heap[0]:
            heapq.heappush(self.min_heap, num)
        elif self.max_heap and num <= -self.max_heap[0]:
            heapq.heappush(self.max_heap, -num)
        else:
            heapq.heappush(self.min_heap, num)
        
        if len(self.min_heap) - len(self.max_heap) >= 2:
            min_heap_val = heapq.heappop(self.min_heap)
            heapq.heappush(self.max_heap, -min_heap_val)
        elif len(self.max_heap) - len(self.min_heap) >= 2:
            max_heap_val = -heapq.heappop(self.max_heap)
            heapq.heappush(self.min_heap, max_heap_val)

        

    def findMedian(self) -> float:
        if len(self.min_heap) > len(self.max_heap):
            return self.min_heap[0]
        elif len(self.max_heap) > len(self.min_heap):
            return -self.max_heap[0]
        else:
            return (self.min_heap[0] - self.max_heap[0]) / 2