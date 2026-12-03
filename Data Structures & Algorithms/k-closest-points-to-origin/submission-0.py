import heapq
class Solution:
    def kClosest(self, points: List[List[int]], k: int) -> List[List[int]]:
        h = []
        for idx, (x, y) in enumerate(points):
            d = x**2 + y**2
            heapq.heappush(h, [d, idx])
        res = []
        for i in range(k):
            _, idx = heapq.heappop(h)
            res.append(points[idx])
        return res

